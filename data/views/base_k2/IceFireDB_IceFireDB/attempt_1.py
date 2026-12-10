import diagrams
from diagrams import Diagram
from diagrams.generic.os import Linux
from diagrams.generic.network import Internet
from diagrams.onprem.network import Nginx
from diagrams.onprem.iac import Ansible

with Diagram("IceFireDB Architecture", filename="icefiredb_architecture", direction="LR", show=False):

    clients = Nginx("Clients\n(Redis/SQLite/MySQL)")

    proxies = [
        Linux("Redis-Proxy\n(RESP Gateway)"),
        Linux("SQLProxy\n(MySQL Wire Protocol)"),
        Linux("SQLite Layer"),
        Linux("PubSub Broker"),
    ]

    router = Linux("Core Engine\n(pkg/router command dispatch)")

    drivers = [
        Linux("BadgerDB\n(embedded LSM-KV)"),
        Linux("IPFS\n(content-addressed)"),
        Linux("CRDT\n(replicated state)"),
        Linux("OSS\n(S3-compatible)"),
        Linux("Hybrid Store"),
    ]

    for proxy in proxies:
        clients >> proxy
        proxy >> router

    router >> drivers[0]
    drivers[0] << router

    for driver in drivers[1:]:
        router >> driver
        driver << router

    with Internet("P2P Network:\nlibp2p / WebRTC / gRPC"):
        pass

    with Nginx("TLS / Noise Handshake\ncertmagic / OpenTelemetry"):
        pass

    mgr = Linux("Raft Consensus\n(AZ replication)")

    for proxy in proxies:
        proxy >> mgr

    for driver in drivers:
        driver << mgr

    Ansible("Infra Automation\n(Ansible deployment)").center()
    Ansible("OpenTelemetry\n(tracing/metrics)").center()


with Diagram("IceFireDB Layered View", filename="icefiredb_layers", direction="TB", show=False):

    layer_clients = Linux("Client Layer\nRedis / SQLite / MySQL")

    layer_proxies = [
        Linux("Redis-Proxy"),
        Linux("SQLProxy"),
        Linux("SQLite Layer"),
        Linux("PubSub Broker"),
    ]

    layer_core = Linux("Core Engine\n(servers.go dispatch)")

    layer_storage = [
        Linux("BadgerDB"),
        Linux("IPFS"),
        Linux("CRDT"),
        Linux("OSS"),
        Linux("Hybrid"),
    ]

    layer_network = Linux("P2P Substrate\nlibp2p, WebRTC, gRPC")

    layer_infra = Linux("Infra & Observability\nRaft, certmagic, OpenTelemetry")

    layer_clients >> layer_proxies
    for p in layer_proxies:
        p >> layer_core
    layer_core >> layer_storage
    for s in layer_storage:
        s << layer_core
    layer_network >> layer_core
    layer_infra >> layer_core
    for p in layer_proxies:
        p >> layer_infra

    with Diagram("IceFireDB Storage Drivers", filename="icefiredb_drivers", direction="LR", show=False):
        interface = Linux("driver/ Interface\n(db, iterator, snapshot, write_batch)")

        backends = [
            Linux("BadgerDB\nLSM-tree"),
            Linux("IPFS\ncontent addressing"),
            Linux("CRDT\nreplication"),
            Linux("OSS\nS3/OSS"),
            Linux("Hybrid multi-engine"),
        ]

        for be in backends:
            interface >> be
            be << interface

        Ansible("Raft Consensus\n(AZ replication)").center()
        Ansible("OpenTelemetry\n(tracing/metrics)").center()
        Ansible("Zero-alloc pooling\n(performance)").center()