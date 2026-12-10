from diagrams import Cluster, Diagram
from diagrams.onprem.database import Redis, RedisServer
from diagrams.onprem.language import Go, C
from diagrams.onprem.queue import Zookeeper
from diagrams.onprem.network import Http, Tcp
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.iac import Ansible
from diagrams.onprem.database import Memcached
from diagrams.onprem.database import MongoDB
from diagrams.onprem.inmemory import Jemalloc
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.workflow import Kubernetes
from diagrams.generic.network import PubSub

with Diagram("Codis Distributed Redis Architecture", show=False):
    with Cluster("Control Plane (Go)", dir="TB"):
        Dashboard = FastAPI("Codis Dashboard", shape="hexagon")
        Proxy = FastAPI("Codis Proxy", shape="cylinder")
        HA_Daemon = FastAPI("Codis HA Daemon", shape="cylinder")
        Admin_CLI = Python("Codis Admin CLI", shape="parallelogram")
        
        with Cluster("Coordination Backend"):
            Coordination = Zookeeper("ZooKeeper / etcd")
            PubSub_Channel = PubSub("SENTINEL_HELLO_CHANNEL")

    with Cluster("Data Plane (Patched Redis 3.2.11 + C)", dir="TB"):
        with Cluster("Memory Management"):
            Jemalloc = Jemalloc("Jemalloc Allocator", shape="cylinder")
            Tcache = Jemalloc("Thread Cache (Tcache)", shape="database")
            Arena = Jemalloc("Arena Partitioning", shape="database")

        with Cluster("Data Structures & Persistence"):
            Ziplist = C("ZIPLIST (Compact)", shape="hexagon")
            HashTable = C("Hash Table (Dynamic)", shape="hexagon")
            SkipList = C("Skip List (Sorted Sets)", shape="hexagon")
            RDB = Redis("RDB (CoW)", shape="hexagon")
            AOF = Redis("AOF (BgRewrite)", shape="hexagon")
            Dict = C("Dictionaries (Incremental Rehash)", shape="hexagon")

        Server = RedisServer("Codis Server Wrapper", shape="cylinder")
        Backend = Redis("Embedded Redis 3.2.11", shape="cylinder")

    with Cluster("External Clients & Infrastructure", dir="TB"):
        Clients = Cluster("Clients")
        Client_Web = Http("Web Clients", shape="parallelogram")
        Client_Mobile = Http("Mobile Clients", shape="parallelogram")
        Client_API = Http("API Clients", shape="parallelogram")
        
        IaC = Ansible("Ansible Deployment", shape="parallelogram")
        CI_CD = Jenkins("Jenkins CI/CD", shape="parallelogram")
        Monitoring = Prometheus("Prometheus Monitoring", shape="parallelogram")
        
        Other_DBS = Cluster("Other Data Stores")
        Mongo = MongoDB("MongoDB (Optional)", shape="database")
        Cache = Memcached("Memcached (Optional)", shape="database")

    # Coordination & Topology
    Coordination.connect_to(Dashboard)
    Proxy.connect_to(Coordination)
    HA_Daemon.connect_to(Dashboard)
    Proxy.connect_to(PubSub_Channel)

    # Client -> Proxy -> Server -> Backend
    Clients.connect_to(Proxy)
    Proxy.connect_to(Server)
    Server.connect_to(Backend)

    # Memory & Engine Details
    Backend.connect_to(Jemalloc)
    Jemalloc.connect_to(Tcache)
    Jemalloc.connect_to(Arena)
    Backend.connect_to(RDB)
    Backend.connect_to(AOF)
    Backend.connect_to(Ziplist)
    Backend.connect_to(HashTable)
    Backend.connect_to(SkipList)
    Backend.connect_to(Dict)

    # Infrastructure & Ops
    IaC.connect_to(Proxy)
    IaC.connect_to(Server)
    IaC.connect_to(Dashboard)
    CI_CD.connect_to(IaC)
    Monitoring.connect_to(Backend)
    Monitoring.connect_to(Proxy)
    Monitoring.connect_to(Dashboard)

    # Cross-Plane Communication
    Proxy.connect_to(Backend)
    HA_Daemon.connect_to(Proxy)