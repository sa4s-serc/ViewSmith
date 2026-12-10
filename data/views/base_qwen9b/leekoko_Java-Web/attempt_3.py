from diagrams import Diagram, Cluster, Node
from diagrams.onprem.network import Nginx, LoadBalancer
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.queue import Kafka
from diagrams.onprem.security import Firewall
from diagrams.programming.framework import Spring
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic import Server, Database, Cache, MessageBroker
from diagrams.k8s.controlplane import KubeProxy
from diagrams.ibm.applications import Microservice

with Diagram("Enterprise Java & Apache Dubbo Distributed Architecture", show=False, direction="TB", ratio="compress", rankdir="TB"):

    # --- Client Layer ---
    with Cluster("Client Layer"):
        WebBrowser = Node("Web Browser (JSP/Servlet)", shape="box", fillcolor="lightblue", style="filled")
        MobileApp = Node("Mobile App", shape="box", fillcolor="lightblue", style="filled")
        RESTClient = Node("REST Client", shape="box", fillcolor="lightblue", style="filled")
        RpcClient = Node("Direct RPC Call", shape="box", fillcolor="lightblue", style="filled")

    # --- Edge & Traffic Management ---
    with Cluster("Edge & Traffic Management"):
        LB = Node("Nginx / HAProxy", shape="box", fillcolor="lightgreen", style="filled")
        WAF = Node("WAF / Security Filter", shape="box", fillcolor="yellow", style="filled")
        KubeProxy = Node("KubeProxy (Service Mesh)", shape="box", fillcolor="lightgreen", style="filled")

    # --- Application Tier: Monolithic/Servers ---
    with Cluster("Application Tier (Monolithic & Servers)") as AppCluster:
        with Cluster("Web Container Cluster (Tomcat 8.0.30)") as TomcatCluster:
            TomcatNode1 = Node("Tomcat Node 1", shape="cylinder", fillcolor="white", style="filled")
            TomcatNode2 = Node("Tomcat Node 2", shape="cylinder", fillcolor="white", style="filled")
            TomcatNode3 = Node("Tomcat Node 3", shape="cylinder", fillcolor="white", style="filled")
            
            ShiroInstance = Node("Apache Shiro (RBAC)", shape="database", fillcolor="lightyellow", style="filled")
            TribesInstance = Node("Apache Tribes (Session Rep)", shape="database", fillcolor="lightyellow", style="filled")
            
            DubboProvider1 = Node("Dubbo Service Provider", shape="database", fillcolor="lightyellow", style="filled")
            DubboProvider2 = Node("Dubbo Service Provider", shape="database", fillcolor="lightyellow", style="filled")
            
            DubboConsumer1 = Node("Dubbo Service Consumer", shape="database", fillcolor="lightyellow", style="filled")
            DubboConsumer2 = Node("Dubbo Service Consumer", shape="database", fillcolor="lightyellow", style="filled")
            
            SpringWeb = Node("Spring MVC (Front Controller)", shape="cloud", fillcolor="lightyellow", style="filled")
            SpringSec = Node("Spring Security", shape="cloud", fillcolor="lightyellow", style="filled")

        with Cluster("Microservices Cluster") as MicroCluster:
            MicroService1 = Microservice("User-Service (Spring Boot)", fillcolor="lightyellow", style="filled")
            MicroService2 = Microservice("Order-Service (Spring Boot)", fillcolor="lightyellow", style="filled")
            MicroService3 = Microservice("Inventory-Service (Spring Boot)", fillcolor="lightyellow", style="filled")
        
        # Internal Connections within Monolithic
        TomcatNode1 >> DubboProvider1
        TomcatNode2 >> DubboProvider2
        DubboConsumer1 >> DubboProvider1
        DubboConsumer2 >> DubboProvider2
        
        TomcatNode1 <--> ShiroInstance
        TomcatNode1 <--> TribesInstance
        TomcatNode1 <--> SpringWeb
        TomcatNode1 <--> SpringSec
        TomcatNode2 <--> DubboProvider1 # Consumer logic within cluster

    # --- Middleware & Data Tier ---
    with Cluster("Middleware & Data Tier"):
        with Cluster("Service Discovery & Registry") as DiscoveryCluster:
            ZK = Node("ZooKeeper Cluster", shape="cylinder", fillcolor="lightgreen", style="filled")
        
        with Cluster("Message Broker") as MQCluster:
            KAFKA = Node("Apache Kafka Cluster", shape="cylinder", fillcolor="lightgreen", style="filled")
        
        with Cluster("Caching Layer") as CacheCluster:
            RedisCluster = Node("Redis Cluster (Sharded)", shape="cylinder", fillcolor="lightgreen", style="filled")
        
        with Cluster("Database Layer") as DBCluster:
            MainDB = Node("MySQL (Primary Cluster)", shape="cylinder", fillcolor="lightgreen", style="filled")
            ReadReplica = Node("MySQL (Read Replica)", shape="cylinder", fillcolor="lightgreen", style="filled")
            DruidPool = Node("Druid Connection Pool", shape="cylinder", fillcolor="lightgreen", style="filled")

    # --- Infrastructure & Observability ---
    with Cluster("Infrastructure & Observability"):
        AirflowInstance = Node("Airflow (Orchestration)", shape="box", fillcolor="lightblue", style="filled")
        PrometheusInstance = Node("Prometheus (Metrics)", shape="box", fillcolor="lightblue", style="filled")
        Storage = Node("Distributed Storage (HDFS/S3)", shape="database", fillcolor="lightblue", style="filled")

    # --- Connections ---
    
    # Client to Edge
    WebBrowser >> WAF
    MobileApp >> WAF
    RESTClient >> WAF
    RpcClient >> WAF
    
    # Edge to App
    WAF >> LB
    KubeProxy >> LB
    
    # Load Balancer to Tomcat Cluster
    LB >> TomcatNode1
    LB >> TomcatNode2
    LB >> TomcatNode3
    
    # Tomcat to Microservices
    TomcatNode1 >> MicroService1
    TomcatNode2 >> MicroService2
    TomcatNode3 >> MicroService3
    
    # Microservices to Middleware
    MicroService1 >> ZK
    MicroService1 >> KAFKA
    MicroService2 >> ZK
    MicroService3 >> RedisCluster
    
    # Tomcat to Middleware
    TomcatNode1 >> ZK
    TomcatNode1 >> KAFKA
    TomcatNode1 >> RedisCluster
    
    # Data Layer Connections
    TomcatNode1 >> DruidPool
    DruidPool >> MainDB
    DruidPool >> ReadReplica
    MicroService1 >> RedisCluster
    MicroService2 >> RedisCluster
    
    # Observability
    TomcatNode1 >> PrometheusInstance
    DubboProvider1 >> PrometheusInstance
    MicroService1 >> PrometheusInstance
    AirflowInstance >> KAFKA
    AirflowInstance >> MainDB