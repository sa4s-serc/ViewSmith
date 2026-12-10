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

with Diagram("Codis Distributed Redis Architecture", show=False):
    with Cluster("Control Plane (Go)"):
        Dashboard = FastAPI("Codis Dashboard")
        Proxy = FastAPI("Codis Proxy")
        HA_Daemon = FastAPI("Codis HA Daemon")
        Admin_CLI = Python("Codis Admin CLI")
        Coordination = Zookeeper("ZooKeeper / etcd")

    with Cluster("Data Plane (Patched Redis 3.2.11 + C)"):
        with Cluster("Memory Management"):
            Jemalloc = Jemalloc("Jemalloc Allocator")
            Tcache = Jemalloc("Thread Cache")
            Arena = Jemalloc("Arena Partitioning")
        
        with Cluster("Data Structures & Persistence"):
            Ziplist = C("ZIPLIST (Small Data)")
            HashTable = C("Hash Table (Large Data)")
            SkipList = C("Skip List (Sorted Sets)")
            RDB = Redis("RDB Persistence (CoW)")
            AOF = Redis("AOF Persistence (BgRewrite)")
            Dict = C("Dictionaries (Incremental Rehash)")

        Server = RedisServer("Codis Server Wrapper")
        Backend = Redis("Embedded Redis 3.2.11")

    with Cluster("External Clients & Infrastructure"):
        Clients = Cluster("Clients")
        Client_Web = Http("Web Clients")
        Client_Mobile = Http("Mobile Clients")
        Client_API = Http("API Clients")
        
        IaC = Ansible("Ansible Deployment")
        CI_CD = Jenkins("Jenkins CI/CD")
        Monitoring = Prometheus("Prometheus Monitoring")
        
        Other_DBS = Cluster("Other Data Stores")
        Mongo = MongoDB("MongoDB (Optional)")
        Cache = Memcached("Memcached (Optional)")

    # Coordination & Topology
    Coordination.connect_to(Dashboard)
    Proxy.connect_to(Coordination)
    HA_Daemon.connect_to(Dashboard)
    Proxy.connect_to(Coordination)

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