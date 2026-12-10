from diagrams import Cluster, ClusterNode, Cloud, Database, Server, Shape, Node, Container, Edge, Style
from diagrams.generic import Generic
from diagrams.programming import Go
from diagrams.onprem import OnPrem
from diagrams.aws import S3
from diagrams.onprem.database import Redis, MySQL, PostgreSQL, Cassandra, MongoDB
from diagrams.onprem.network import Libp2p, IPFS, OrbitDB, DHT, PubSub
from diagrams.onprem.inmemory import Memory, Memcached
from diagrams.onprem.iac import Docker
from diagrams.onprem.monitoring import Prometheus, Jaeger
from diagrams.onprem.storage import LevelDB, BadgerDB, SQLite, BoltDB, OSS
from diagrams.onprem.database import CRDT
from diagrams.programming.language import Go

# Define custom styles for IceFireDB components
style_icefire = Style(color="#2ecc71", fill="#2ecc71", border="#27ae60")
style_driver = Style(color="#e67e22", fill="#e67e22", border="#d35400")
style_proxy = Style(color="#3498db", fill="#3498db", border="#2980b9")
style_networking = Style(color="#9b59b6", fill="#9b59b6", border="#8e44ad")
style_storage = Style(color="#16a085", fill="#16a085", border="#118a6e")

# Define Core Engine Components
core_engine = Cluster("IceFireDB Core Engine", style_icefire)
db_core = Shape("Core Engine", "Core Engine", core_engine)
db_core.add_node("db.go", "Protocol Abstraction", style_driver)
db_core.add_node("iterator.go", "Cursor Scanning", style_driver)
db_core.add_node("snapshot.go", "MVCC/Snaps", style_driver)
db_core.add_node("write_batch.go", "Write Aggregation", style_driver)

# Define Driver Abstraction Layer
driver_layer = Cluster("Driver Abstraction Layer (Strategy)", style_driver)
driver_layer.add_node("driver.IDB", "Unified Driver Interface", style_driver)

# Define Protocol Proxies
proxy_redis = Node("IceFireDB-Redis-Proxy", "RESP Protocol Emulator", style_proxy)
proxy_sql = Node("IceFireDB-SQLProxy", "MySQL Protocol Emulator", style_proxy)
proxy_pubsub = Node("IceFireDB-PubSub", "P2P Channel Engine", style_proxy)

# Define Storage Backends
local_storage = Cluster("Local Storage Backends", style_storage)
local_storage.add_node("BadgerDB", "LSM-Tree (High Throughput)", style_storage)
local_storage.add_node("SQLite", "Embedded Store", style_storage)
local_storage.add_node("LevelDB", "LSM Variant", style_storage)
local_storage.add_node("BoltDB", "Key-Value Store", style_storage)

distributed_storage = Cluster("Distributed Storage", style_storage)
distributed_storage.add_node("IPFS", "Content Addressable", style_storage)
distributed_storage.add_node("OrbitDB", "DHT Storage", style_storage)
distributed_storage.add_node("OSS", "Cloud Object Storage (S3 compatible)", style_storage)

hybrid_storage = Cluster("Hybrid Persistence", style_storage)
hybrid_storage.add_node("CRDT", "Conflict Resolution", style_storage)
hybrid_storage.add_node("Ristretto", "In-Memory Hot Data", style_storage)

# Define Networking Stack
networking_stack = Cluster("Networking Stack (Libp2p)", style_networking)
networking_stack.add_node("Libp2p", "Core Transport (TCP/WebSocket)", style_networking)
networking_stack.add_node("Kademlia", "DHT Service Discovery", style_networking)
networking_stack.add_node("QUIC", "Connection Multiplexing", style_networking)
networking_stack.add_node("Noise/TLS", "Security Handshake", style_networking)

# Define Observability
observability = Cluster("Observability", style_icefire)
observability.add_node("Prometheus", "Metrics Collection", style_icefire)
observability.add_node("Jaeger", "Distributed Tracing", style_icefire)

# Define Configuration & Deployment
deployment = Cluster("Deployment & Config", style_icefire)
deployment.add_node("Docker", "Microservices Orchestrator", style_icefire)
deployment.add_node("Config.yaml", "Externalized Configuration", style_icefire)

# Define External Clients
external_clients = Cluster("External Clients", style_icefire)
external_clients.add_node("Redis Client", "Standard Redis Client", style_icefire)
external_clients.add_node("SQL Client", "SQL Tool/Report", style_icefire)

# Assemble the diagram
db_architecture = Cloud("IceFireDB Architecture")

# Add Nodes
db_architecture += db_core
db_architecture += driver_layer
db_architecture += proxy_redis
db_architecture += proxy_sql
db_architecture += proxy_pubsub
db_architecture += local_storage
db_architecture += distributed_storage
db_architecture += hybrid_storage
db_architecture += networking_stack
db_architecture += observability
db_architecture += deployment
db_architecture += external_clients

# Add Edges (Connectors)

# Core Engine to Drivers
db_core.add_edge(Shape("Client Commands", "Protocol Requests", ProxyLayer), driver_layer)
driver_layer.add_edge(Shape("Driver Interface", "Unified Contract", StorageLayer), local_storage)
driver_layer.add_edge(Shape("Driver Interface", "Unified Contract", StorageLayer), distributed_storage)
driver_layer.add_edge(Shape("Driver Interface", "Unified Contract", StorageLayer), hybrid_storage)

# Proxies to Core
proxy_redis.add_edge(Shape("Protocol Translation", "RESP to Internal", CommandRouter), db_core)
proxy_sql.add_edge(Shape("Protocol Translation", "SQL to KV", CommandRouter), db_core)
proxy_pubsub.add_edge(Shape("Protocol Translation", "Pub/Sub to Internal", CommandRouter), db_core)

# Storage Connections
local_storage.add_edge(Shape("Data Sync", "Local Persistence", SyncEngine), hybrid_storage)
distributed_storage.add_edge(Shape("Data Sync", "Global Replication", SyncEngine), hybrid_storage)

# Networking to Core
networking_stack.add_edge(Shape("Data Transmission", "P2P Mesh", SyncEngine), db_core)
networking_stack.add_edge(Shape("Data Transmission", "DHT Discovery", DHT), distributed_storage)

# Observability to Core
observability.add_edge(Shape("Metrics Collection", "Performance Monitoring", MetricsCollector), db_core)
observability.add_edge(Shape("Tracing", "Distributed Tracing", Tracer), db_core)

# Deployment to Core
deployment.add_edge(Shape("Containerization", "Dockerized Services", Orchestrator), db_core)
deployment.add_edge(Shape("Configuration", "Config File", ConfigManager), db_core)

# External Clients to Proxies
external_clients.add_edge(Shape("Connection", "Client to Proxy", NetworkConnection), proxy_redis)
external_clients.add_edge(Shape("Connection", "Client to Proxy", NetworkConnection), proxy_sql)

# Finalize the diagram
db_architecture.draw(filename="IceFireDB_Architecture")