from diagrams import Cluster, Cloud, Shape, Node
from diagrams.aws.general import Internet
from diagrams.onprem.network import Nginx, Apache
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.queue import Kafka
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.tracing import Zipkin
from diagrams.onprem.monitoring import Jaeger
from diagrams.onprem.database import Elasticsearch
from diagrams.onprem.network import Consul
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.network import Apache
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import Nginx

# Define Components
api_gateway = Node("API Gateway", "api-gateway")
member_service = Node("Member Service", "member-service")
product_service = Node("Product Service", "product-service")
order_service = Node("Order Service", "order-service")
auth_service = Node("Auth Service", "authentication-service")
eureka_server = Node("Eureka Server", "eureka-server")
config_server = Node("Config Server", "config-server")
zipkin = Node("Zipkin", "zipkin")
jaeger = Node("Jaeger", "jaeger")
prometheus = Node("Prometheus", "prometheus")
grafana = Node("Grafana", "grafana")
redis_cache = Node("Redis Cache", "redis-cache")
mysql_db = Node("MySQL Database", "mysql-db")
kafka_queue = Node("Kafka Queue", "kafka-queue")
rabbitmq_queue = Node("RabbitMQ Queue", "rabbitmq-queue")
elastic_search = Node("Elasticsearch", "elastic-search")

# Define Relationships
api_gateway >> member_service
api_gateway >> product_service
api_gateway >> order_service
api_gateway >> auth_service

member_service >> redis_cache
member_service >> mysql_db

product_service >> redis_cache
product_service >> mysql_db
product_service >> kafka_queue

order_service >> redis_cache
order_service >> product_service
order_service >> mysql_db
order_service >> kafka_queue

auth_service >> redis_cache
auth_service >> mysql_db

internet >> api_gateway

redis_cache >> member_service
redis_cache >> order_service
redis_cache >> product_service

mysql_db >> member_service
mysql_db >> product_service
mysql_db >> order_service
mysql_db >> auth_service

kafka_queue >> order_service
kafka_queue >> product_service

rabbitmq_queue >> auth_service

elastic_search >> product_service

# Draw Diagram
Internet("Internet") >> api_gateway
api_gateway >> member_service
api_gateway >> product_service
api_gateway >> order_service
api_gateway >> auth_service
api_gateway >> eureka_server

member_service >> redis_cache
member_service >> mysql_db
member_service >> eureka_server

product_service >> redis_cache
product_service >> mysql_db
product_service >> kafka_queue
product_service >> eureka_server
product_service >> elastic_search

order_service >> redis_cache
order_service >> product_service
order_service >> mysql_db
order_service >> kafka_queue
order_service >> eureka_server

auth_service >> redis_cache
auth_service >> mysql_db
auth_service >> eureka_server

eureka_server >> member_service
eureka_server >> product_service
eureka_server >> order_service
eureka_server >> api_gateway
eureka_server >> auth_service

zipkin >> api_gateway
zipkin >> member_service
zipkin >> product_service
zipkin >> order_service
zipkin >> auth_service

jaeger >> api_gateway
jaeger >> member_service
jaeger >> product_service
jaeger >> order_service
jaeger >> auth_service

prometheus >> api_gateway
prometheus >> member_service
prometheus >> product_service
prometheus >> order_service
prometheus >> auth_service

grafana >> zipkin
grafana >> jaeger
grafana >> prometheus

redis_cache >> member_service
redis_cache >> order_service
redis_cache >> product_service

mysql_db >> member_service
mysql_db >> product_service
mysql_db >> order_service
mysql_db >> auth_service

kafka_queue >> order_service
kafka_queue >> product_service

rabbitmq_queue >> auth_service

elastic_search >> product_service