from diagrams import Diagram, Cluster
from diagrams.onprem.database import MySQL, Redis
from diagrams.onprem.messagequeue import Kafka, RocketMQ
from diagrams.onprem.network import Zookeeper, Nginx
from diagrams.programming.framework import Netty
from diagrams.k8s.controlplane import API
from diagrams.programming.language import Java
from diagrams.programming.language import Go
from diagrams.programming.language import Python
from diagrams.aws.compute import EC2
from diagrams.generic import Server

# Define the diagram layout
with Diagram("Tarzan: Reliable Event System Architecture", show_nested=False, direction="TB", config={"show_attr": True}):

    # 1. External Systems Layer
    external_layer = Cluster("External Systems", direction="LR")
    with external_layer:
        tarzan_client = Java("Tarzan Client")
        business_app = Server("Business Application")
        consumer_app = Go("Consumer Application")
        external_mq = Cluster("External Message Brokers", direction="LR")
        with external_mq:
            rocketmq = RocketMQ("RocketMQ")
            kafka = Kafka("Kafka")

    # 2. Tarzan Core Infrastructure
    core_layer = Cluster("Tarzan Core Infrastructure", direction="LR")
    with core_layer:
        tarzan_server = EC2("Tarzan Server (RPC)")
        tarzan_store = Server("Tarzan Store (Sharded DBs)")
        tarzan_registry = API("Tarzan Registry (ZK)")
        rpc_layer = Netty("Netty RPC Layer")
        cluster_lb = Nginx("Cluster Load Balancer")
        id_worker = Java("IdWorker (Snowflake)")
        check_service = Java("TransactionCheckService")

    # 3. Persistence Layer (Detailed)
    persistence_layer = Cluster("Persistence Layer", direction="LR")
    with persistence_layer:
        mysql_cluster = MySQL("MySQL Cluster (Sharded)")
        redis_cache = Redis("Redis (Locks & Agg)")
        db_detail = Cluster("Database Tables", direction="LR")
        with db_detail:
            prepare_state = MySQL("tz_message_rocketmq (PREPARE)")
            commit_state = MySQL("tz_message_rocketmq (COMMIT)")
            consume_log = MySQL("tz_message_consume")
            resend_queue = MySQL("tz_to_send_message")

    # 4. Architectural Logic & Flow
    logic_layer = Cluster("Architecture & Logic", direction="LR")
    with logic_layer:
        mq_adapter = Java("MQMessageHandler")
        load_balancer = Nginx("Load Balancer Strategy")

    # Connections: Client -> Tarzan
    business_app >> tarzan_client
    consumer_app >> tarzan_server
    
    # Connections: Tarzan Core
    tarzan_server >> rpc_layer
    tarzan_server >> tarzan_registry
    tarzan_store >> tarzan_server
    id_worker >> tarzan_server
    check_service >> tarzan_server

    # Connections: Persistence
    tarzan_store >> mysql_cluster
    tarzan_store >> redis_cache
    tarzan_registry >> zookeeper

    # Connections: Transaction Flow (Reliable Event Pattern)
    tarzan_server >> prepare_state
    tarzan_server >> commit_state
    check_service >> prepare_state
    check_service >> rocketmq
    check_service >> kafka
    tarzan_server >> consume_log
    tarzan_server >> resend_queue
    check_service >> resend_queue
    mq_adapter >> rocketmq
    mq_adapter >> kafka
    tarzan_server >> mq_adapter

    # Load Balancing & Discovery
    cluster_lb >> tarzan_server
    cluster_lb >> tarzan_registry