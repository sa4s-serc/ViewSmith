from diagrams import Diagram, Cluster, Node
from diagrams.aws.computing import EC2
from diagrams.aws.network import ApplicationLoadBalancer
from diagrams.aws.database import ElastiCache
from diagrams.onprem.database import MySQL
from diagrams.onprem.messagebus import Kafka
from diagrams.onprem.security import Firewall
from diagrams.programming.language import Java
from diagrams.programming.framework import SpringCloud

with Diagram("E-Commerce Microservices Architecture", show=False, direction="TB", rankdir="TB"):
    
    # --- Infrastructure Cluster ---
    with Cluster("Infrastructure & Middleware"):
        load_balancer = ApplicationLoadBalancer("API Gateway\n(Zuul/ELB)", group="Gateway")
        eureka_server = SpringCloud("Eureka Server", group="Discovery")
        config_server = SpringCloud("Config Server", group="Discovery")
        zipkin_server = SpringCloud("Zipkin Server", group="Observability")
        redis_cache = ElastiCache("Redis\n(Sharded Cluster)", group="Cache")
        
        # Docker orchestration implied by the services running below
        with Cluster("Docker Containers"):
            pass

    # --- Microservices Cluster ---
    with Cluster("Microservices (Spring Boot/Java)"):
        auth_service = SpringCloud("Authentication Service", group="Services")
        member_service = SpringCloud("Member Service", group="Services")
        product_service = SpringCloud("Product Service", group="Services")
        order_service = SpringCloud("Order Service", group="Services")
        
        # Databases
        member_db = MySQL("Member DB\n(H2/MySQL)", group="Data")
        product_db = MySQL("Product DB\n(H2/MySQL)", group="Data")
        order_db = MySQL("Order DB\n(H2/MySQL)", group="Data")

    # --- External Clients ---
    with Cluster("Clients"):
        mobile_app = Node("Mobile App", shape="diamond")
        web_app = Node("Web Browser", shape="diamond")
        
        # External Integrations
        payment_gateway = Node("Payment Gateway", shape="diamond")
        third_party_api = Node("3rd Party APIs", shape="diamond")

    # --- Connections ---
    
    # 1. Client Access Layer
    mobile_app >> load_balancer
    web_app >> load_balancer
    load_balancer >> Firewall("Security\n(JWT Filter)", label="HTTPS")
    Firewall >> load_balancer
    
    # 2. Service Discovery & Config
    auth_service >> eureka_server
    member_service >> eureka_server
    product_service >> eureka_server
    order_service >> eureka_server
    load_balancer >> eureka_server
    
    auth_service >> config_server
    member_service >> config_server
    product_service >> config_server
    order_service >> config_server
    
    # 3. Observability
    auth_service >> zipkin_server
    member_service >> zipkin_server
    product_service >> zipkin_server
    order_service >> zipkin_server
    load_balancer >> zipkin_server

    # 4. Internal Service Communication (Sync via Feign)
    load_balancer >> auth_service
    auth_service >> member_service  # To validate user existence
    
    # Gateway routes to services
    load_balancer >> member_service
    load_balancer >> product_service
    load_balancer >> order_service

    # 5. Cache-Aside Pattern (Reads)
    member_service >> redis_cache
    product_service >> redis_cache
    order_service >> redis_cache
    
    # 6. Data Persistence (Writes/Reads)
    member_service >> member_db
    product_service >> product_db
    order_service >> order_db
    
    # Specific Feign Calls
    order_service >> product_service  # Check Stock before Order
    member_service >> member_db
    
    # 7. Future/Async (Kafka)
    order_service -.- Kafka("Event Bus\n(Kafka)", label="Async Events")
    product_service -.- Kafka("Event Bus\n(Kafka)")

    # 8. External Integrations
    order_service -.- payment_gateway
    member_service -.- third_party_api

    # 9. Notes on Patterns
    patterns_note = Node("Design Patterns:\n- Cache-Aside\n- DTO Anti-Corruption\n- Builder Pattern\n- Audit Trail", shape="note")
    patterns_note.left == Cluster("Microservices (Spring Boot/Java)")