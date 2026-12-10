from diagrams import Cloud, Server, Database, Node, Edge, Style
from diagrams.generic import Generic
from diagrams.programming import Go
from diagrams.onprem import OnPrem
from diagrams.onprem.database import Redis, MySQL
from diagrams.onprem.network import Libp2p
from diagrams.onprem.storage import LevelDB, BadgerDB, OSS, IPFS
from diagrams.onprem.monitoring import Prometheus, Jaeger
from diagrams.onprem.database import Cassandra
from diagrams.generic import Function

# Define custom styles for IceFireDB components
style_icefire = Style(color="#2ecc71", fill="#2ecc71", border="#27ae60")
style_driver = Style(color="#e67e22", fill="#e67e22", border="#d35400")
style_proxy = Style(color="#3498db", fill="#3498db", border="#2980b9")
style_networking = Style(color="#9b59b6", fill="#9b59b6", border="#8e44ad")
style_storage = Style(color="#16a085", fill="#16a085", border="#118a6e")
style_crypto = Style(color="#f1c40f", fill="#f1c40f", border="#f39c12")
style_p2p = Style(color="#e74c3c", fill="#e74c3c", border="#c0392b")

# Define Core Engine Components
core_engine = Cluster("IceFireDB Core Engine")
db_core = Node("Core Engine", "db.go (State)", style_icefire)
core_engine.add_node("iterator.go", "Cursor Scanning", style_driver)
core_engine.add_node("snapshot.go", "MVCC/Snaps", style_driver)
core_engine.add_node("write_batch.go", "Write Aggregation", style_driver)

# Define Driver Abstraction Layer
driver_layer = Cluster("Driver Abstraction Layer (Strategy)")
driver_interface = Node("driver.IDB", "Unified Driver Interface", style_driver)

# Define Protocol Proxies
proxy_redis = Node("IceFireDB-Redis-Proxy", "RESP Protocol Emulator", style_proxy)
proxy_sql = Node("IceFireDB-SQLProxy", "MySQL Protocol Emulator", style_proxy)
proxy_pubsub = Node("IceFireDB-PubSub", "P2P Channel Engine", style_proxy)

# Define Storage Backends
local_storage = Cluster("Local Storage Backends")
local_storage.add_node(BadgerDB, "LSM-Tree (High Throughput)", style_storage)
local_storage.add_node(LevelDB, "LSM Variant", style_storage)
local_storage.add_node(OSS, "Object Storage (S3 compatible)", style_storage)

distributed_storage = Cluster("Distributed Storage")
distributed_storage.add_node(Libp2p, "P2P Mesh Transport", style_p2p)
distributed_storage.add_node("Kademlia", "DHT Discovery", style_networking)
distributed_storage.add_node(IPFS, "Content Addressable (IPFS/OrbitDB)", style_storage)

hybrid_storage = Cluster("Hybrid Persistence")
hybrid_storage.add_node("CRDT", "Conflict Resolution", style_crypto)
hybrid_storage.add_node("Ristretto", "In-Memory Hot Data", style_storage)

# Define Networking Stack
networking_stack = Cluster("Networking Stack (Libp2p)")
networking_stack.add_node("QUIC", "Connection Multiplexing", style_networking)
networking_stack.add_node("Noise/TLS", "Security Handshake", style_networking)

# Define Observability
observability = Cluster("Observability")
observability.add_node(Prometheus, "Metrics Collection", style_icefire)
observability.add_node(Jaeger, "Distributed Tracing", style_icefire)

# Define Configuration & Deployment
deployment = Cluster("Deployment & Config")
deployment.add_node(OnPrem, "Dockerized Microservices", style_icefire)
deployment.add_node(Generic("config.yaml"), "Externalized Configuration", style_icefire)

# Define External Clients
external_clients = Cluster("External Clients")
external_clients.add_node(Redis, "Standard Redis Client", style_icefire)
external_clients.add_node(MySQL, "SQL Client/Tools", style_icefire)
external_clients.add_node(Cassandra, "NoSQL Client Tools", style_icefire)

# Assemble the diagram
db_architecture = Cloud("IceFireDB Architecture")

# Add Nodes
db_architecture += core_engine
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
proxy_redis.add_edge(driver_interface)
proxy_sql.add_edge(driver_interface)
proxy_pubsub.add_edge(driver_interface)

# Drivers to Storage
driver_interface.add_edge(local_storage)
driver_interface.add_edge(distributed_storage)
driver_interface.add_edge(hybrid_storage)

# Storage to Hybrid
local_storage.add_edge(hybrid_storage)
distributed_storage.add_edge(hybrid_storage)

# Networking to Core & Distributed
networking_stack.add_edge(core_engine)
networking_stack.add_edge(distributed_storage)

# Observability to Core
observability.add_edge(core_engine)

# Deployment to Core
deployment.add_edge(core_engine)

# External Clients to Proxies
external_clients.add_edge(proxy_redis)
external_clients.add_edge(proxy_sql)
external_clients.add_edge(proxy_pubsub)

# Finalize the diagram
db_architecture.draw(filename="IceFireDB_Architecture")