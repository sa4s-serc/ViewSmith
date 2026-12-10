from diagrams import Diagram, Cluster
from diagrams.onprem.cloud import Docker
from diagrams.onprem.database import MySQL, Redis
from diagrams.onprem.messagebus import Kafka
from diagrams.onprem.server import Nginx, Tomcat
from diagrams.aws.compute import EC2
from diagrams.programming.language import Java
from diagrams.programming.framework import SpringBoot
from diagrams.onprem.monitoring import Zipkin
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import LoadBalancer
from diagrams import Box, Node, Edge

with Diagram("E-Commerce Microservices Architecture", show=False, direction="TB"):
    
    # External Users
    client_user = Node("Client", shape="oval")
    mobile_client = Node("Mobile App", shape="oval")
    web_client = Node("Web Browser", shape="oval")

    # API Gateway Layer
    api_gateway = Node("API Gateway\n(Zuul)", shape="hexagon", color="lightblue")
    
    # Service Discovery & Observability
    eureka = Node("Eureka Server\n(Service Discovery)", shape="cylinder", color="lightyellow")
    zipkin = Node("Zipkin\n(Distributed Tracing)", shape="cylinder", color="lightyellow")
    config_server = Node("Config Server", shape="cylinder", color="lightyellow")

    # Infrastructure Cluster (Docker)
    with Cluster("Docker Cluster"):
        # Databases
        member_db = MySQL("Member DB", color="lightgreen")
        order_db = MySQL("Order DB", color="lightgreen")
        product_db = MySQL("Product DB", color="lightgreen")
        cache = Redis("Redis\n(Cache)", color="lightcyan")

        # Microservices
        auth_svc = Node("Auth Service", shape="cylinder", color="lavender")
        member_svc = Node("Member Service", shape="cylinder", color="lavender")
        product_svc = Node("Product Service", shape="cylinder", color="lavender")
        order_svc = Node("Order Service", shape="cylinder", color="lavender")

        # Internal Communication
        kafka = Node("Kafka\n(Event Bus)", shape="cylinder", color="lightpink")

    # Connectivity Layer
    load_balancer = LoadBalancer("Load Balancer", shape="cylinder", color="lightgray")
    firewall = Firewall("Firewall/Security", shape="hexagon", color="grey")

    # Connections: Clients to Gateway
    client_user >> load_balancer
    mobile_client >> load_balancer
    web_client >> load_balancer
    load_balancer >> firewall
    firewall >> api_gateway

    # Gateway to Internal Services
    api_gateway >> auth_svc
    api_gateway >> member_svc
    api_gateway >> product_svc
    api_gateway >> order_svc

    # Service Discovery
    auth_svc <== eureka
    member_svc <== eureka
    product_svc <== eureka
    order_svc <== eureka
    api_gateway <== eureka

    # Observability
    auth_svc >> zipkin
    member_svc >> zipkin
    product_svc >> zipkin
    order_svc >> zipkin
    api_gateway >> zipkin

    # Database Interactions
    auth_svc >> member_db
    member_svc >> member_db
    member_svc >> cache
    product_svc >> product_db
    product_svc >> cache
    order_svc >> order_db
    order_svc >> cache
    order_svc -.- product_svc  # Feign Client for Stock Check

    # Caching Strategy (Cache-Aside visualized)
    cache <== member_svc
    cache <== product_svc
    cache <== order_svc

    # Future Event Driven
    order_svc -.- kafka
    product_svc -.- kafka

    # Notes for patterns
    note = Node("Notes:\n- Cache-Aside Pattern\n- DTO Anti-Corruption\n- JWT Auth", shape="note", fillcolor="white", strokecolor="black")
    product_svc == note
    order_svc == note