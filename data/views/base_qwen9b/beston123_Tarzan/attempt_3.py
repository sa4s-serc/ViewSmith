from diagrams import Diagram, Cluster
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.messagequeue import Kafka, RocketMQ
from diagrams.onprem.network import Zookeeper
from diagrams.programming.framework import Netty
from diagrams.k8s.controlplane import API
from diagrams.programming.language import Java
from diagrams.aws.compute import EC2
from diagrams.generic import Server
from diagrams.onprem.ci import Docker

# Define the diagram layout
with Diagram("Tarzan: Reliable Event System Architecture", show_nested=False, direction="TB", config={"show_attr": True}):

    # 1. Client Layer
    client_layer = Cluster("Client Layer", direction="LR")
    with client_layer:
        tarzan_client = Java("Tarzan Client")
        business_app = Server("Business Application")
        consumer_app = Server("Consumer Application")

    # 2. External Systems Layer
    external_layer = Cluster("External Systems", direction="LR")
    with external_layer:
        external_mq = Cluster("External Message Brokers", direction="LR")
        with external_mq:
            rocketmq = RocketMQ("RocketMQ")
            kafka = Kafka("Kafka")
        discovery = Zookeeper("ZooKeeper")
        
    # 3. Tarzan Core Infrastructure
    core_layer = Cluster("Tarzan Core (RPC)", direction="LR")
    with core_layer:
        tarzan_server = EC2("Tarzan Server")
        rpc_layer = Netty("Netty RPC")
        load_balancer = Server("Load Balancer")
        check_service = Java("TransactionCheckService")
        id_worker = Java("IdWorker (Snowflake)")

    # 4. Persistence Layer
    persistence_layer = Cluster("Persistence Layer", direction="LR")
    with persistence_layer:
        db_cluster = Cluster("MySQL Cluster (Sharded)", direction="LR")
        with db_cluster:
            mysql_main = MySQL("MySQL (Sharded Tables)")
            mysql_logs = MySQL("MySQL (Logs/State)")
        redis_cache = Redis("Redis (Locks & Agg)")

    # 5. MQ Adapter Strategy
    strategy_layer = Cluster("MQ Adapter Strategy", direction="LR")
    with strategy_layer:
        mq_handler = Java("MQMessageHandler")
        mq_factory = Java("MQHandlerFactory")

    # Connections: Client -> Tarzan
    business_app >> tarzan_client
    consumer_app >> tarzan_client

    # Connections: Tarzan -> Discovery
    tarzan_server >> discovery
    tarzan_client >> discovery

    # Connections: Tarzan Core
    tarzan_server >> rpc_layer
    load_balancer >> tarzan_server
    check_service >> tarzan_server
    id_worker >> tarzan_server

    # Connections: Persistence
    tarzan_store = Server("Tarzan Store Service")
    tarzan_server >> tarzan_store
    tarzan_store >> mysql_main
    tarzan_store >> mysql_logs
    tarzan_store >> redis_cache

    # Connections: Transaction Flow (Reliable Event Pattern)
    # Phase 1: Prepare
    tarzan_server >> mq_handler
    mq_handler >> rocketmq
    mq_handler >> kafka
    
    # Phase 2: Commit/Rollback
    tarzan_client >> tarzan_server
    tarzan_server >> mq_handler
    mq_handler >> rocketmq
    mq_handler >> kafka
    
    # Phase 3: Check & Reconcile
    check_service >> tarzan_store
    check_service >> mysql_main
    check_service >> rocketmq
    check_service >> kafka
    check_service >> redis_cache

    # Consumer Feedback Loop
    consumer_app >> tarzan_client
    tarzan_client >> tarzan_server
    tarzan_server >> mysql_logs