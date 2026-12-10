from diagrams.onprem.network import Nginx
from diagrams.onprem.network import Haproxy
from diagrams.onprem.network import Istio
from diagrams.onprem.network import Consul
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.queue import Kafka
from diagrams.onprem.tracing import Zipkin
from diagrams.onprem.tracing import Jaeger
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.security import WAF
from diagrams.programming.framework import Spring
from diagrams.programming.framework import SpringCloud
from diagrams.programming.framework import Feign
from diagrams.programming.language import Java
from diagrams.programming.language import Python
from diagrams.custom import Custom
from diagrams.aws.general import Client

# Define Cloud Boundary
# Using a custom box to represent the cloud infrastructure containing all services
cloud_infra = Custom("Cloud Infrastructure", "cloud", shape="box", fill="#E0E0E0", border="#000000")

# Define Components
# Infrastructure Layer
nginx = Haproxy("Nginx/HAProxy", "nginx", shape="box", fill="#FF9800", border="#000000")
waf = WAF("WAF", "waf", shape="box", fill="#FF5722", border="#000000")
consul = Consul("Consul (Service Discovery)", "consul", shape="box", fill="#607D8B", border="#000000")
redis_cache = Redis("Redis Cluster", "redis", shape="box", fill="#4CAF50", border="#000000")
mysql_db = MySQL("MySQL Database", "mysql", shape="box", fill="#2196F3", border="#000000")
prometheus = Prometheus("Prometheus", "prometheus", shape="box", fill="#00B0FF", border="#000000")
grafana = Grafana("Grafana", "grafana", shape="box", fill="#FF9800", border="#000000")
zipkin = Zipkin("Zipkin (Tracing)", "zipkin", shape="box", fill="#9E9E9E", border="#000000")

# Microservices (Spring Boot)
api_gateway = Custom("API Gateway", "api-gateway", shape="box", fill="#795548", border="#000000")
member_service = Custom("Member Service", "member-service", shape="box", fill="#FFCC80", border="#000000")
product_service = Custom("Product Service", "product-service", shape="box", fill="#81C784", border="#000000")
order_service = Custom("Order Service", "order-service", shape="box", fill="#E1BEE7", border="#000000")
auth_service = Custom("Auth Service", "auth-service", shape="box", fill="#FFAB91", border="#000000")

# Observability & Future
jaeger = Jaeger("Jaeger (Distributed Tracing)", "jaeger", shape="box", fill="#673AB7", border="#000000")
kafka_queue = Custom("Kafka (Message Queue - Future)", "kafka", shape="box", fill="#FF5722", border="#000000")
jwt_util = Custom("JwtTokenUtil", "jwt-util", shape="box", fill="#795548", border="#000000")
security_context = Custom("Spring Security Context", "security-context", shape="box", fill="#F44336", border="#000000")
edge_cache = Custom("Edge Cache (Gateway)", "edge-cache", shape="box", fill="#FFEB3B", border="#000000")

# Define Relationships

# External Client Access
Client("External Client") >> waf("HTTPS Request")
waf >> nginx("Load Balance")

# API Gateway Layer
# Authentication & Security Logic
nginx >> api_gateway("Route to Gateway")
api_gateway >> jwt_util("Extract Bearer Token")
jwt_util >> security_context("Inject User Context")
security_context >> api_gateway("Validate Role (RBAC)")

# Gateway Routing (Feign Clients)
api_gateway >> member_service("REST / Feign Client")
api_gateway >> product_service("REST / Feign Client")
api_gateway >> order_service("REST / Feign Client")
api_gateway >> auth_service("REST / Feign Client")

# Gateway Caching (Edge Cache)
# Edge caching for member details before proxying to member service
api_gateway >> edge_cache("Cache Member DTOs")
edge_cache >> api_gateway("Retrieve Cached Data")

# Service Layer Logic & Communication
# Member Service
member_service >> redis_cache("Cache-Aside Read (Member)")
member_service >> mysql_db("Persist Member Data")
member_service >> auth_service("Validate Auth Credentials")

# Product Service
product_service >> redis_cache("Cache-Aside Read (Stock)")
product_service >> mysql_db("Persist Product Data")
# Order service checks stock via Product Service or Cache
order_service >> product_service("Check Stock Availability")

# Order Service
order_service >> redis_cache("Pre-deduct Stock (Atomic)" , label="Optimistic Lock")
order_service >> mysql_db("Persist Order & Items")
order_service >> order_service("Order State Transition")

# Auth Service
auth_service >> redis_cache("Store Refresh Token")
auth_service >> mysql_db("Create/Update Member")

# Service Discovery & Observability
# Services Register with Consul
member_service >> consul("Register Instance")
product_service >> consul("Register Instance")
order_service >> consul("Register Instance")
api_gateway >> consul("Register Instance")
auth_service >> consul("Register Instance")

# Consul Discovery
consul >> api_gateway("Discover Services")
consul >> order_service("Discover Services")
consul >> product_service("Discover Services")
consul >> member_service("Discover Services")
consul >> auth_service("Discover Services")

# Tracing (Zipkin & Jaeger)
api_gateway >> zipkin("Send Trace Span")
member_service >> zipkin("Send Trace Span")
product_service >> zipkin("Send Trace Span")
order_service >> zipkin("Send Trace Span")
auth_service >> zipkin("Send Trace Span")

zipkin >> jaeger("Forward Traces")
jaeger >> grafana("Visualize Traces")

# Monitoring
member_service >> prometheus("Expose Metrics")
product_service >> prometheus("Expose Metrics")
order_service >> prometheus("Expose Metrics")
api_gateway >> prometheus("Expose Metrics")

# Infrastructure Hosts
cloud_infra >> redis_cache("Hosts Redis")
cloud_infra >> mysql_db("Hosts MySQL")
cloud_infra >> consul("Hosts Consul")
cloud_infra >> prometheus("Hosts Prometheus")
cloud_infra >> grafana("Hosts Grafana")
cloud_infra >> jaeger("Hosts Jaeger")
cloud_infra >> kafka_queue("Hosts Kafka (Future)")
cloud_infra >> (api_gateway, member_service, product_service, order_service, auth_service)("Hosts Microservices")

# Future Kafka Integration (Stock Invalidation)
# As per metadata: "Kafka Integration: stock invalidation"
product_service >> kafka_queue("Publish Stock Change Event")
order_service >> kafka_queue("Consume Stock Events")

# Draw Diagram
Client("Client") >> WAF("WAF")
WAF >> Nginx("Load Balancer")
Nginx >> API_GATEWAY("API Gateway")

API_GATEWAY >> JWT_UTIL("Token Validation")
JWT_UTIL >> SECURITY_CONTEXT("Context Injection")
SECURITY_CONTEXT >> API_GATEWAY("Role Check")

API_GATEWAY >> MEMBER_SERVICE("Feign Client")
API_GATEWAY >> PRODUCT_SERVICE("Feign Client")
API_GATEWAY >> ORDER_SERVICE("Feign Client")
API_GATEWAY >> AUTH_SERVICE("Feign Client")

API_GATEWAY >> EDGE_CACHE("Cache Member DTO")
EDGE_CACHE >> API_GATEWAY("Cached Lookup")

MEMBER_SERVICE >> REDIS_CACHE("Cache-Aside")
MEMBER_SERVICE >> MYSQL_DB("Persistence")
MEMBER_SERVICE >> AUTH_SERVICE("Auth Check")

PRODUCT_SERVICE >> REDIS_CACHE("Cache-Aside")
PRODUCT_SERVICE >> MYSQL_DB("Persistence")

ORDER_SERVICE >> REDIS_CACHE("Stock Deduction")
ORDER_SERVICE >> PRODUCT_SERVICE("Check Stock")
ORDER_SERVICE >> MYSQL_DB("Persist Order")

AUTH_SERVICE >> REDIS_CACHE("Store Refresh Token")
AUTH_SERVICE >> MYSQL_DB("Create Account")

MEMBER_SERVICE >> CONSUL("Register")
PRODUCT_SERVICE >> CONSUL("Register")
ORDER_SERVICE >> CONSUL("Register")
AUTH_SERVICE >> CONSUL("Register")
API_GATEWAY >> CONSUL("Register")

CONSUL >> API_GATEWAY("Discover")
CONSUL >> ORDER_SERVICE("Discover")
CONSUL >> PRODUCT_SERVICE("Discover")
CONSUL >> MEMBER_SERVICE("Discover")
CONSUL >> AUTH_SERVICE("Discover")

MEMBER_SERVICE >> ZIPKIN("Trace")
PRODUCT_SERVICE >> ZIPKIN("Trace")
ORDER_SERVICE >> ZIPKIN("Trace")
AUTH_SERVICE >> ZIPKIN("Trace")
API_GATEWAY >> ZIPKIN("Trace")

ZIPKIN >> JAEGER("Forward")
JAEGER >> GRAFANA("Visualize")

MEMBER_SERVICE >> PROMETHEUS("Metrics")
PRODUCT_SERVICE >> PROMETHEUS("Metrics")
ORDER_SERVICE >> PROMETHEUS("Metrics")
API_GATEWAY >> PROMETHEUS("Metrics")

CONSUL >> CLOUD_INFRA("Hosted")
MYSQL_DB >> CLOUD_INFRA("Hosted")
REDIS_CACHE >> CLOUD_INFRA("Hosted")
PROMETHEUS >> CLOUD_INFRA("Hosted")
GRAFANA >> CLOUD_INFRA("Hosted")
JAEGER >> CLOUD_INFRA("Hosted")
KAFKA_QUEUE >> CLOUD_INFRA("Hosted")

PRODUCT_SERVICE >> KAFKA_QUEUE("Publish Stock Event")
ORDER_SERVICE >> KAFKA_QUEUE("Consume Events")