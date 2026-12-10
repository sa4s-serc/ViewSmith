from diagrams import Diagram, Cluster
from diagrams.onprem.security import LoadBalancer, Firewall
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.web import Tomcat
from diagrams.k8s.controlplane import KubeProxy
from diagrams.programming.framework import Spring
from diagrams.programming.language import Java
from diagrams.onprem.queue import Kafka
from diagrams.onprem.network import Zookeeper, Nginx
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.workflow import Airflow

with Diagram("Enterprise Java & Microservices Architecture", show=False, direction="TB", rankdir="TB"):
    
    # Client Layer
    with Cluster("Client Layer"):
        Client1 = "Web Browser"
        Client2 = "Mobile App"
        Client3 = "REST Client"
        Client4 = "Direct RPC Call"

    # Edge & Load Balancing
    with Cluster("Edge & Traffic Management"):
        LB = LoadBalancer("Nginx / HAProxy")
        WAF = Firewall("WAF / Security Filter")
        KubeProxyInst = KubeProxy("KubeProxy (Service Mesh)")

    # Application Layer (Monolithic & Microservices)
    with Cluster("Application Tier"):
        with Cluster("Web Container Cluster (Tomcat 8.0.30)")
            TomcatNode1 = Tomcat("Tomcat Node 1")
            TomcatNode2 = Tomcat("Tomcat Node 2")
            TomcatNode3 = Tomcat("Tomcat Node 3")
            
            # Internal Shiro Security
            ShiroInstance = "Apache Shiro (SAML/JDBC Realm)"
            TribesInstance = "Apache Tribes (Session Replication)"
            
            # Internal Dubbo
            DubboProvider1 = "Dubbo Service Provider"
            DubboProvider2 = "Dubbo Service Provider"
            DubboConsumer1 = "Dubbo Service Consumer"
            DubboConsumer2 = "Dubbo Service Consumer"
            
            # Internal Spring Modules
            SpringWeb = Spring("Spring MVC (Front Controller)")
            SpringSec = Spring("Spring Security")
        end
        
        with Cluster("Microservices Cluster")
            MicroService1 = "User-Service (Spring Boot)"
            MicroService2 = "Order-Service (Spring Boot)"
            MicroService3 = "Inventory-Service (Spring Boot)"
        end
    end

    # Middleware & Data Layer
    with Cluster("Middleware & Data Tier"):
        with Cluster("Service Discovery & Registry")
            ZK = Zookeeper("ZooKeeper Cluster")
        end
        
        with Cluster("Message Broker")
            KAFKA = Kafka("Apache Kafka Cluster")
        end
        
        with Cluster("Caching Layer")
            RedisCluster = Redis("Redis Cluster (Sharded)")
        end
        
        with Cluster("Database Layer")
            MainDB = MySQL("MySQL (Primary Cluster)")
            ReadReplica = MySQL("MySQL (Read Replica)")
            DruidPool = "Druid Connection Pool"
        end
    end

    # Infrastructure & Observability
    with Cluster("Infrastructure & Observability"):
        AirflowInstance = Airflow("Airflow (Orchestration)")
        PrometheusInstance = Prometheus("Prometheus (Prometheus + Grafana)")
        Storage = "Distributed Storage (HDFS/S3)"
    end

    # Connect Client to Edge
    Client1 >> WAF
    Client2 >> WAF
    Client3 >> WAF
    Client4 >> WAF
    
    # Edge to App
    WAF >> LB
    KubeProxyInst >> LB
    
    # Load Balancer to Tomcat Cluster
    LB << TomcatNode1
    LB << TomcatNode2
    LB << TomcatNode3
    
    # Tomcat Internal Interactions
    TomcatNode1 <--> ShiroInstance
    TomcatNode1 <--> TribesInstance
    TomcatNode1 >> DubboProvider1
    TomcatNode2 >> DubboProvider2
    DubboConsumer1 >> DubboProvider1
    DubboConsumer2 >> DubboProvider2
    
    # Tomcat to Microservices
    TomcatNode1 >> MicroService1
    TomcatNode2 >> MicroService2
    TomcatNode3 >> MicroService3
    
    # Microservices to Middleware
    MicroService1 >> ZK
    MicroService1 >> KAFKA
    MicroService2 >> ZK
    MicroService3 >> RedisCluster
    
    # Tomcat/Microservices to Data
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