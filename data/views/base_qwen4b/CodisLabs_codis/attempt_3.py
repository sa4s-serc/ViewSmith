from diagrams.cld import Cloud
from diagrams.cld import Box
from diagrams.programming import Go, C
from diagrams.onprem import Redis, ZooKeeper, Etcd
from diagrams.generic import Generic, Server
from diagrams.programming import Python

# Define components based on Codis architecture

# Proxy: Go-based, highly concurrent, traffic forwarding
Proxy = Go("codis-proxy", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Server: C-based Redis core, data storage engine
Server = C("codis-server", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Dashboard: Go-based, web UI, topology management
Dashboard = Go("codis-dashboard", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Admin: Go-based, CLI for administration
Admin = Go("codis-admin", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# HA Controller: Go-based, failover logic
HA = Go("codis-ha", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Slot Integrity: Conceptual representation of distributed state management
SlotIntegrity = Generic("Slot Manager", style="black,fill=gray,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Jemalloc: Embedded memory allocator for performance
Jemalloc = C("JEMalloc", style="black,fill=gray,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Coordination: External consensus backend (ZooKeeper/Etcd)
Coordination = ZooKeeper("Coordination (ZK/Etcd)", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# External Client: The Redis clients interacting with the system
ExternalClient = Generic("Redis Client", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Python imports for internal tools
InternalTools = Python("Internal Tools (internal)", style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

# Create Diagram
with CLD("Codis Architecture") as graph:
    # Layout groups
    graph.group("Deployment Layer", [Proxy, Server, Dashboard, Admin, HA, ExternalClient])
    graph.group("Infrastructure Layer", [Jemalloc, SlotIntegrity])
    graph.group("External Coordination", [Coordination])
    graph.group("Internal Tools", [InternalTools])

    # Traffic Flow
    ExternalClient -> Proxy : "Redis Protocol"
    Proxy -> Server : "Slot Routing"
    Proxy -> Server : "Transparent Redirect"

    # Data Integrity & Memory
    SlotIntegrity -> Proxy : "Slot Allocation"
    SlotIntegrity -> Server : "Data Partitioning"
    Jemalloc -> Proxy : "Memory Allocator"
    Jemalloc -> Server : "Memory Allocator"

    # Management Plane
    Dashboard -> Proxy : "REST API"
    Dashboard -> Admin : "Web UI"
    Admin -> Proxy : "CLI Commands"
    Admin -> SlotIntegrity : "Cluster Ops"

    # HA & Failover
    HA -> Server : "Failover Action"
    HA -> Coordination : "State Check"
    Coordination -> HA : "Consensus"
    Coordination -> Dashboard : "Topology State"
    Coordination -> SlotIntegrity : "Topology State"

    # Topology Management
    SlotIntegrity -> Proxy : "Slot Info"
    SlotIntegrity -> Server : "Slot Info"

    # Layered Connections (Conceptual Overlay)
    Proxy << "Control Plane"
    Server << "Data Plane"
    Coordination << "External Dependency"

    # Internal Tools
    InternalTools -> Proxy : "Internal Testing"
    InternalTools -> Server : "Internal Testing"

    # Lua Scripting
    graph.link(Proxy, Server, label="Lua Scripting (EVAL)", style="dashed")

    # Lazy Release
    graph.link(Server, SlotIntegrity, label="Lazy Release", style="dotted")

    # State Sync
    graph.link(Dashboard, Coordination, label="State Sync", style="dashed")