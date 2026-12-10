import diagrams
from diagrams import Diagram
from diagrams.custom import Custom
from diagrams.onprem.database import Redis
from diagrams.onprem.network import Nginx
from diagrams.generic.network import Internet


class StorageBackend(Custom):
    def __init__(self, storage_type, **kwargs):
        super().__init__("", **kwargs)
        self.storage_type = storage_type


class ProxyComponent(Custom):
    def __init__(self, name, **kwargs):
        super().__init__(name, **kwargs)
        self.name = name


with Diagram("IceFireDB - Consolidated Architecture", filename="icefiredb_architecture", direction="LR", show=False):

    clients = Nginx("Clients\nRedis / SQLite / MySQL")

    redis_proxy = ProxyComponent("Redis-Proxy (RESP Gateway)")
    sql_proxy = ProxyComponent("SQLProxy (MySQL Wire Protocol)")
    sqlite_layer = ProxyComponent("SQLite Layer")
    pubsub = ProxyComponent("PubSub Broker (libp2p PubSub)")

    router = ProxyComponent("Core Engine (pkg/router dispatch)")

    storage_interface = Custom("", storage_type="driver/ Interface")
    storage_backends = [
        StorageBackend("BadgerDB (embedded LSM-KV)"),
        StorageBackend("IPFS (content-addressed)"),
        StorageBackend("CRDT (replicated state)"),
        StorageBackend("OSS (S3-compatible)"),
        StorageBackend("Hybrid multi-engine"),
    ]

    raft = Custom("", storage_type="Raft Consensus (AZ replication)")
    telemetry = Custom("", storage_type="OpenTelemetry (tracing/metrics)")

    clients >> redis_proxy
    clients >> sql_proxy
    clients >> sqlite_layer
    clients >> pubsub

    redis_proxy >> router
    sql_proxy >> router
    sqlite_layer >> router
    pubsub >> router
    router >> storage_interface

    storage_interface >> storage_backends[0]
    storage_interface << storage_backends[0]
    for backend in storage_backends[1:]:
        storage_interface >> backend
        backend << storage_interface

    router >> raft
    raft >> storage_interface

    with Internet("P2P Network Substrate\nlibp2p / WebRTC / gRPC / Noise Handshake"):
        pass

    telemetry >> router
    telemetry >> raft

with Diagram("IceFireDB - Layered View", filename="icefiredb_layers", direction="TB", show=False):

    layer_clients = Nginx("Client Layer\nRedis / SQLite / MySQL")

    layer_proxies = [
        ProxyComponent("Redis-Proxy"),
        ProxyComponent("SQLProxy"),
        ProxyComponent("SQLite Layer"),
        ProxyComponent("PubSub Broker"),
    ]

    layer_core = ProxyComponent("Core Engine\n(servers.go command dispatch)")

    layer_storage = [
        StorageBackend("BadgerDB"),
        StorageBackend("IPFS"),
        StorageBackend("CRDT"),
        StorageBackend("OSS"),
        StorageBackend("Hybrid"),
    ]

    layer_network = Custom("", storage_type="P2P Substrate\nlibp2p, WebRTC, gRPC")
    layer_infra = Custom("", storage_type="Infra & Observability\nRaft, certmagic, OpenTelemetry")

    layer_clients >> layer_proxies
    for proxy in layer_proxies:
        proxy >> layer_core
    layer_core >> layer_storage
    for storage in layer_storage:
        storage << layer_core

    layer_network >> layer_core
    layer_infra >> layer_core

with Diagram("IceFireDB - Storage Driver Registry", filename="icefiredb_drivers", direction="LR", show=False):

    driver_interface = Custom("", storage_type="driver/ Interface\n(db.go, iterator.go, snapshot.go, write_batch.go)")

    backends = [
        StorageBackend("BadgerDB\n(embedded LSM-KV)"),
        StorageBackend("IPFS\n(content-addressed)"),
        StorageBackend("CRDT\n(replicated state)"),
        StorageBackend("OSS\n(S3/OSS)"),
        StorageBackend("Hybrid\n(multi-engine)"),
    ]

    for backend in backends:
        driver_interface >> backend
        backend << driver_interface

    raft = Custom("", storage_type="Raft Consensus\n(AZ replication)")
    telemetry = Custom("", storage_type="OpenTelemetry\n(tracing/metrics)")

    driver_interface >> raft
    driver_interface >> telemetry

    with Internet("P2P Network\nlibp2p / WebRTC / gRPC"):
        pass