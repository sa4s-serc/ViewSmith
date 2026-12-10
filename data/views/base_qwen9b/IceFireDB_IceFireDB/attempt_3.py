from diagrams import Diagram, Cluster
from diagrams.programming.language import Go
from diagrams.onprem.database import BadgerDB, SQLite
from diagrams.onprem.storage import S3
from diagrams.onprem.iot import P2p
from diagrams.onprem.database import CockroachDB
from diagrams.generic.network import LoadBalancer
from diagrams.generic.compute import Server
from diagrams.generic.network import Firewall
from diagrams.generic.network import Cloud
from diagrams.generic.network import Internet
from diagrams.programming.framework import FastAPI
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.ci import GitlabCI
from diagrams.generic.os import Linux
from diagrams.generic.network import Router
from diagrams.generic.network import Gateway
from diagrams.generic.network import Proxy
from diagrams.generic.network import Mesh
from diagrams.generic.network import Queue
from diagrams.generic.network import PubSub

with Diagram("IceFireDB: Polyglot Distributed Database Architecture", show=False):
    with Cluster("Client Layer"):
        RedisClient = Server(title="Redis Client", direction="left")
        SQLClient = Server(title="SQL Client", direction="left")
        WebApp = Server(title="Web Application", direction="left")

    with Cluster("Protocol Proxies (Adapter Pattern)") as ProxyLayer:
        RedisProxy = Proxy(title="Redis Proxy\n(Protocol Adapter)")
        SQLProxy = Proxy(title="SQL Proxy\n(MySQL/PG Adapter)")
        PubSubModule = PubSub(title="PubSub Module\n(Event Broker)")
        
        RedisProxy << RedisClient
        SQLProxy << SQLClient
        PubSubModule << WebApp

    with Cluster("Core Engine Logic") as CoreLayer:
        CoreAPI = FastAPI(title="Core API\n(FastAPI)")
        ConsensusEngine = CockroachDB(title="Consensus Engine\n(Raft Hybrid)")
        DriverManager = Server(title="Driver Manager\n(Strategy Pattern)")
        
        CoreAPI >> ConsensusEngine
        ConsensusEngine >> DriverManager

    with Cluster("Storage Drivers (Strategy Pattern)") as StorageLayer:
        BadgerDBNode = BadgerDB(title="BadgerDB\n(LSM-Tree)")
        SQLiteNode = SQLite(title="SQLite/Async\n(ACID)")
        OSSNode = S3(title="OSS/S3\n(Cloud Archival)")
        IPFSNode = P2p(title="IPFS/OrbitDB\n(Decentralized)")
        CRDTNode = CockroachDB(title="CRDT Engine\n(Eventual Consistency)")
        
        DriverManager >> BadgerDBNode
        DriverManager >> SQLiteNode
        DriverManager >> OSSNode
        DriverManager >> IPFSNode
        DriverManager >> CRDTNode

    with Cluster("Networking & P2P (libp2p)") as NetLayer:
        P2PMesh = Mesh(title="P2P Mesh\n(libp2p/KadDHT)")
        QuicTransport = Queue(title="QUIC/WebTransport")
        NATTraversal = Router(title="NAT Traversal\n(ICE/STUN/TURN)")
        
        P2PMesh >> QuicTransport
        P2PMesh >> NATTraversal

    with Cluster("Observability & Security") as OpsLayer:
        Telemetry = Prometheus(title="Telemetry\n(OpenTelemetry)")
        Security = Firewall(title="Security\n(Noise/DTLS)")
        
        CoreAPI >> Telemetry
        ConsensusEngine >> Security
        StorageLayer >> Security

    with Cluster("Infrastructure") as InfraLayer:
        ComputeNode = Server(title="Compute Node\n(Go Runtime)")
        StorageNode = Server(title="Storage Node\n(Zero-Allocation)")
        NetworkNode = Router(title="Network Node")
        
        ComputeNode >> CoreAPI
        ComputeNode >> StorageLayer
        ComputeNode >> P2PMesh
        
        RedisProxy >> ComputeNode
        SQLProxy >> ComputeNode
        PubSubModule >> ComputeNode

    # External Connections
    Internet >> RedisProxy
    Internet >> SQLProxy
    
    # Internal Flows
    CoreAPI >> ConsensusEngine
    CoreAPI >> DriverManager
    DriverManager >> BadgerDBNode
    DriverManager >> SQLiteNode
    DriverManager >> OSSNode
    DriverManager >> IPFSNode
    DriverManager >> CRDTNode
    ConsensusEngine >> P2PMesh
    P2PMesh >> QuicTransport
    P2PMesh >> NATTraversal
    CoreAPI >> Telemetry
    ConsensusEngine >> Security
    StorageLayer >> Security