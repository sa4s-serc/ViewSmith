from diagrams.cloud import Cloud
from diagrams.cloud import AWS
from diagrams.cloud import Azure
from diagrams.cloud import GCP
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import Apache
from diagrams.onprem.network import Istio
from diagrams.onprem.network import Consul
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.queue import Kafka
from diagrams.onprem.tracing import Zipkin
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.security import AWSWAF
from diagrams.programming.framework import Spring
from diagrams.programming.language import Java
from diagrams.programming.language import Python
from diagrams.custom import Custom
from diagrams.aws.general import Client

# Define Components
api_gateway = Custom("API Gateway", "api-gateway", shape="box", fill="#5D4037", border="#000000")
member_service = Custom("Member Service", "member-service", shape="box", fill="#FFCC80", border="#000000")
product_service = Custom("Product Service", "product-service", shape="box", fill="#81C784", border="#000000")
order_service = Custom("Order Service", "order-service", shape="box", fill="#E1BEE7", border="#000000")
auth_service = Custom("Auth Service", "authentication-service", shape="box", fill="#FFAB91", border="#000000")
eureka_server = Custom("Eureka Server", "eureka-server", shape="box", fill="#9E9E9E", border="#000000")
redis_cache = Custom("Redis Cache (Distributed)", "redis-cache", shape="box", fill="#4CAF50", border="#000000")
mysql_db = Custom("MySQL Database", "mysql-db", shape="box", fill="#2196F3", border="#000000")
zipkin = Custom("Zipkin (Tracing)", "zipkin", shape="box", fill="#607D8B", border="#000000")
nginx = Custom("Nginx (Load Balancer)", "nginx", shape="box", fill="#FF9800", border="#000000")
kafka_queue = Custom("Kafka (Future/Stock)", "kafka-queue", shape="box", fill="#FF5722", border="#000000")
jwt_util = Custom("JwtTokenUtil", "JwtTokenUtil", shape="box", fill="#795548", border="#000000")
security_context = Custom("Spring Security Context", "SecurityContextHolder", shape="box", fill="#F44336", border="#000000")
edge_cache = Custom("Edge Cache (Gateway)", "edge-cache", shape="box", fill="#FFEB3B", border="#000000")

# Define Relationships
# Internet to Nginx
Internet = Custom("Internet", "internet", shape="box", fill="#CCCCCC", border="#000000")
Internet >> Nginx("Request")

# Nginx to API Gateway
Nginx >> api_gateway("Route Traffic")

# API Gateway to Services (Feign Clients)
api_gateway >> member_service("REST / Feign")
api_gateway >> product_service("REST / Feign")
api_gateway >> order_service("REST / Feign")
api_gateway >> auth_service("REST / Feign")

# API Gateway Security Logic
api_gateway >> jwt_util("Parse Bearer Token")
jwt_util >> security_context("Inject User Context")
security_context >> member_service("Validate Role")
security_context >> order_service("Validate Role")

# Service to Data Layer (Cache-Aside Pattern)
member_service >> redis_cache("Cache-Aside Read")
member_service >> mysql_db("Fallback / Write")
product_service >> redis_cache("Cache-Aside Read")
product_service >> mysql_db("Fallback / Write")
order_service >> redis_cache("Cache-Aside Read (Stock)")
order_service >> product_service("Check Stock")
order_service >> mysql_db("Fallback / Write")

# Service to Registry (Eureka)
member_service >> eureka_server("Register")
product_service >> eureka_server("Register")
order_service >> eureka_server("Register")
auth_service >> eureka_server("Register")
api_gateway >> eureka_server("Register")
eureka_server >> member_service("Discover")
eureka_server >> product_service("Discover")
eureka_server >> order_service("Discover")
eureka_server >> auth_service("Discover")
eureka_server >> api_gateway("Discover")

# Caching Strategy Details
# Edge Cache
api_gateway >> edge_cache("Store Member DTO")
edge_cache >> api_gateway("Retrieve Member DTO")

# Redis Cache Invalidation
member_service >> redis_cache("Evict on Modify")
product_service >> redis_cache("Evict on Modify")
order_service >> redis_cache("Evict on Cancel")

# Observability (Zipkin)
member_service >> zipkin("Trace")
product_service >> zipkin("Trace")
order_service >> zipkin("Trace")
auth_service >> zipkin("Trace")
api_gateway >> zipkin("Trace")
zipkin >> grafana("Visualize")
zipkin >> prometheus("Metrics")

# Future/Optional Components
order_service >> kafka_queue("Async Stock Update (Future)")
product_service >> kafka_queue("Async Stock Update (Future)")
kafka_queue >> order_service("Consume Events")

# Infrastructure
aws_cloud = Cloud("AWS")
azure_cloud = Cloud("Azure")
gcp_cloud = Cloud("GCP")
aws_cloud >> redis_cache("Hosts Redis")
aws_cloud >> mysql_db("Hosts MySQL")
aws_cloud >> zipkin("Hosts Zipkin")
aws_cloud >> kafka_queue("Hosts Kafka")
aws_cloud >> grafana("Hosts Monitoring")
aws_cloud >> prometheus("Hosts Monitoring")

# Draw Diagram
Internet("Internet") >> Nginx("Load Balancer")
Nginx >> api_gateway("API Gateway")

api_gateway >> jwt_util("Security Filter")
jwt_util >> security_context("Context Injection")
security_context >> member_service("Validation")
security_context >> order_service("Validation")

api_gateway >> member_service("REST Client")
api_gateway >> product_service("REST Client")
api_gateway >> order_service("REST Client")
api_gateway >> auth_service("REST Client")

member_service >> eureka_server("Service Discovery")
product_service >> eureka_server("Service Discovery")
order_service >> eureka_server("Service Discovery")
auth_service >> eureka_server("Service Discovery")

member_service >> redis_cache("Cache-Aside")
product_service >> redis_cache("Cache-Aside")
order_service >> redis_cache("Stock Cache-Aside")

member_service >> mysql_db("Persistence")
product_service >> mysql_db("Persistence")
order_service >> mysql_db("Persistence")

member_service >> zipkin("Tracing")
product_service >> zipkin("Tracing")
order_service >> zipkin("Tracing")
auth_service >> zipkin("Tracing")
api_gateway >> zipkin("Tracing")

zipkin >> grafana("Dashboard")
zipkin >> prometheus("Metrics")

api_gateway >> edge_cache("Edge Caching")
edge_cache >> api_gateway("Cached Lookup")

member_service >> redis_cache("Cache Invalidation")
product_service >> redis_cache("Cache Invalidation")
order_service >> redis_cache("Cache Invalidation")

aws_cloud >> redis_cache("Infrastructure")
aws_cloud >> mysql_db("Infrastructure")
aws_cloud >> zipkin("Infrastructure")
aws_cloud >> grafana("Infrastructure")
aws_cloud >> prometheus("Infrastructure")
aws_cloud >> kafka_queue("Infrastructure")

# Draw Diagram
Internet("Internet") >> Nginx("Load Balancer")
Nginx >> api_gateway("API Gateway")

api_gateway >> jwt_util("Security Filter")
jwt_util >> security_context("Context Injection")
security_context >> member_service("Validation")
security_context >> order_service("Validation")

api_gateway >> member_service("REST Client")
api_gateway >> product_service("REST Client")
api_gateway >> order_service("REST Client")
api_gateway >> auth_service("REST Client")

member_service >> eureka_server("Service Discovery")
product_service >> eureka_server("Service Discovery")
order_service >> eureka_server("Service Discovery")
auth_service >> eureka_server("Service Discovery")

member_service >> redis_cache("Cache-Aside")
product_service >> redis_cache("Cache-Aside")
order_service >> redis_cache("Stock Cache-Aside")

member_service >> mysql_db("Persistence")
product_service >> mysql_db("Persistence")
order_service >> mysql_db("Persistence")

member_service >> zipkin("Tracing")
product_service >> zipkin("Tracing")
order_service >> zipkin("Tracing")
auth_service >> zipkin("Tracing")
api_gateway >> zipkin("Tracing")

zipkin >> grafana("Dashboard")
zipkin >> prometheus("Metrics")

api_gateway >> edge_cache("Edge Caching")
edge_cache >> api_gateway("Cached Lookup")

member_service >> redis_cache("Cache Invalidation")
product_service >> redis_cache("Cache Invalidation")
order_service >> redis_cache("Cache Invalidation")

aws_cloud >> redis_cache("Infrastructure")
aws_cloud >> mysql_db("Infrastructure")
aws_cloud >> zipkin("Infrastructure")
aws_cloud >> grafana("Infrastructure")
aws_cloud >> prometheus("Infrastructure")
aws_cloud >> kafka_queue("Infrastructure")

# Draw Diagram
Internet("Internet") >> Nginx("Load Balancer")
Nginx >> api_gateway("API Gateway")

api_gateway >> jwt_util("Security Filter")
jwt_util >> security_context("Context Injection")
security_context >> member_service("Validation")
security_context >> order_service("Validation")

api_gateway >> member_service("REST Client")
api_gateway >> product_service("REST Client")
api_gateway >> order_service("REST Client")
api_gateway >> auth_service("REST Client")

member_service >> eureka_server("Service Discovery")
product_service >> eureka_server("Service Discovery")
order_service >> eureka_server("Service Discovery")
auth_service >> eureka_server("Service Discovery")

member_service >> redis_cache("Cache-Aside")
product_service >> redis_cache("Cache-Aside")
order_service >> redis_cache("Stock Cache-Aside")

member_service >> mysql_db("Persistence")
product_service >> mysql_db("Persistence")
order_service >> mysql_db("Persistence")

member_service >> zipkin("Tracing")
product_service >> zipkin("Tracing")
order_service >> zipkin("Tracing")
auth_service >> zipkin("Tracing")
api_gateway >> zipkin("Tracing")

zipkin >> grafana("Dashboard")
zipkin >> prometheus("Metrics")

api_gateway >> edge_cache("Edge Caching")
edge_cache >> api_gateway("Cached Lookup")

member_service >> redis_cache("Cache Invalidation")
product_service >> redis_cache("Cache Invalidation")
order_service >> redis_cache("Cache Invalidation")

aws_cloud >> redis_cache("Infrastructure")
aws_cloud >> mysql_db("Infrastructure")
aws_cloud >> zipkin("Infrastructure")
aws_cloud >> grafana("Infrastructure")
aws_cloud >> prometheus("Infrastructure")
aws_cloud >> kafka_queue("Infrastructure")