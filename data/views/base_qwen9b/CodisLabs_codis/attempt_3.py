from diagrams import Cluster, Diagram, LinearDiagram
from diagrams.onprem.database import Redis
from diagrams.onprem.language import Go, C
from diagrams.onprem.queue import Zookeeper
from diagrams.onprem.network import Http
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI
from diagrams.onprem.iac import Ansible
from diagrams.onprem.streaming import Kafka
from diagrams.onprem.security import Firewall
from diagrams.generic.network import Tcp, P2P
from diagrams.onprem.inmemory import Cache

with Diagram("Codis Distributed Redis Architecture", show=False):
    # --- Layer 1: External Clients & Infrastructure ---
    with Cluster("External Clients & Infrastructure"):
        Clients = Cluster("Clients")
        Client_Web = Http("Web Clients", shape="parallelogram")
        Client_Mobile = Http("Mobile Clients", shape="parallelogram")
        Client_API = Http("API Clients", shape="parallelogram")
        
        IaC = Ansible("Ansible IaC")
        Monitoring = FastAPI("Prometheus/Monitoring", shape="database")
        Coordination_ZK = Zookeeper("ZooKeeper / etcd", shape="cylinder")

    # --- Layer 2: Control Plane (Go) ---
    with Cluster("Control Plane (Go)", label="Go Layer"):
        Dashboard = FastAPI("Codis Dashboard", shape="hexagon")
        Proxy = FastAPI("Codis Proxy", shape="cylinder")
        HA_Daemon = FastAPI("Codis HA Daemon", shape="cylinder")
        Admin_CLI = Python("Codis Admin CLI", shape="parallelogram")
        
        with Cluster("Coordination & Pub/Sub"):
            PubSub_Channel = Kafka("SENTINEL_HELLO_CHANNEL", shape="cylinder")

    # --- Layer 3: Data Plane (Embedded Redis C) ---
    with Cluster("Data Plane (C / Redis 3.2.11)", label="C Layer"):
        Server = Redis("Codis Server Wrapper", shape="cylinder")
        Backend = Redis("Embedded Redis 3.2.11", shape="cylinder")
        
        with Cluster("Memory Management (Jemalloc)"):
            Jemalloc = Cache("Jemalloc Allocator", shape="cylinder")
            Tcache = Cache("Thread Cache (Tcache)", shape="database")
            Arena = Cache("Arena Partitioning", shape="database")

        with Cluster("Data Structures"):
            Ziplist = C("ZIPLIST (Compact)", shape="hexagon")
            HashTable = C("Hash Table (Dynamic)", shape="hexagon")
            SkipList = C("Skip List (Sorted Sets)", shape="hexagon")
            Dict = C("Dictionaries (Incremental Rehash)", shape="hexagon")

        with Cluster("Persistence"):
            RDB = Redis("RDB (CoW Fork)", shape="hexagon")
            AOF = Redis("AOF (BgRewrite)", shape="hexagon")

    # --- Connections ---
    
    # Client Traffic
    Clients.connect_to(Proxy)
    Clients.connect_to(Client_Web)
    Clients.connect_to(Client_Mobile)
    Clients.connect_to(Client_API)
    
    # Control Plane Topology
    Coordination_ZK.connect_to(Dashboard)
    Coordination_ZK.connect_to(Proxy)
    Coordination_ZK.connect_to(HA_Daemon)
    
    Dashboard.connect_to(PubSub_Channel)
    Proxy.connect_to(PubSub_Channel)
    HA_Daemon.connect_to(Dashboard)
    
    # Data Plane Flow
    Proxy.connect_to(Server)
    Server.connect_to(Backend)
    
    # Memory & Engine Internal
    Backend.connect_to(Jemalloc)
    Jemalloc.connect_to(Tcache)
    Jemalloc.connect_to(Arena)
    
    Backend.connect_to(RDB)
    Backend.connect_to(AOF)
    
    # Data Structures (Internal to Backend)
    Backend.connect_to(Ziplist)
    Backend.connect_to(HashTable)
    Backend.connect_to(SkipList)
    Backend.connect_to(Dict)
    
    # Infrastructure & Ops
    IaC.connect_to(Dashboard)
    IaC.connect_to(Proxy)
    IaC.connect_to(Server)
    Monitoring.connect_to(Dashboard)
    Monitoring.connect_to(Proxy)
    Monitoring.connect_to(Backend)
    
    # Firewall for security
    Firewall("Security Group", shape="firewall")
    Clients.connect_to(Firewall)
    Firewall.connect_to(Proxy)

    # Styling
    Dashboard.set_style(fillcolor="#e1f5fe", stroke_color="#01579b")
    Proxy.set_style(fillcolor="#fff9c4", stroke_color="#fbc02d")
    Backend.set_style(fillcolor="#e8f5e9", stroke_color="#2e7d32")
    Coordination_ZK.set_style(fillcolor="#ffebee", stroke_color="#c62828")