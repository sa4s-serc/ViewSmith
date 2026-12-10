from diagrams import Diagram, Cluster
from diagrams.k8s import Pod, Deployment, DaemonSet, Service, Ingress
from diagrams.k8s.storage import PV, PVC, StorageClass
from diagrams.onprem.cloud import IBM_Cloud
from diagrams.onprem.network import NFS, S3
from diagrams.onprem.database import MongoDB, Database
from diagrams.generic.database import External_DB
from diagrams.onprem.iac import Helm
from diagrams.onprem.workflow import Operator
from diagrams.programming.language import NodeJS
from diagrams.onprem.queue import Redis
from diagrams.k8s.controlplane import Etcd
from diagramsgcpml import AIPlatform
from diagrams import Container, ContainerService, Database, Compute, Storage, Network

with Diagram("IBM Kubernetes Storage Workshop Architecture", show=False, direction="TB", rankdir="TB"):
    
    # External Cloud Providers
    cloud = IBM_Cloud("IBM Cloud")
    
    # Kubernetes Control Plane
    k8s_cluster = Cluster("Kubernetes Cluster", shape="box", fillcolor="lightblue", style="filled")
    etcd = Etcd("Etcd")
    apiserver = Service("API Server")
    controller = DaemonSet("Controller Manager")
    scheduler = DaemonSet("Scheduler")
    
    # Application Layer
    app_layer = Cluster("Application Layer (Guestbook)", shape="box", fillcolor="lightyellow", style="filled")
    guestbook_pod = Pod("guestbook-nodejs", shape="cyl", fillcolor="gold", style="filled")
    redis_cache = Redis("Redis Cache")
    guestbook_svc = Service("guestbook-service", shape="cyl", fillcolor="lightblue", style="filled")
    ingress = Ingress("Ingress", sub_domain="guestbook.ibm.com")
    
    # Storage Layer Abstractions
    storage_layer = Cluster("Storage Abstraction Layers", shape="box", fillcolor="lightgreen", style="filled")
    
    # Layer 1: Node-Level (Ephemeral & Local)
    node_storage = Cluster("Layer 1: Node-Level (Ephemeral & Local)", shape="box", fillcolor="lightgreen", style="filled")
    empty_dir = PV("EmptyDir (tmpfs/host)", shape="database", fillcolor="lightgray")
    host_path = PV("HostPath", shape="database", fillcolor="lightgray")
    
    # Layer 2: Zone/Cluster-Level (Network Attached)
    zone_storage = Cluster("Layer 2: Zone/Cluster-Level (Network Attached)", shape="box", fillcolor="lightgreen", style="filled")
    nfs_storage = NFS("NFS (ibmc-file)", shape="database", fillcolor="lightgreen")
    block_storage = PV("Block Storage (ibmc-block)", shape="database", fillcolor="lightgreen")
    
    # Layer 3: Region/Global (Object & External)
    global_storage = Cluster("Layer 3: Region/Global (Object & External)", shape="box", fillcolor="lightgreen", style="filled")
    cos_storage = S3("COS (s3fs-fuse)", shape="database", fillcolor="lightgreen")
    external_db = External_DB("Cloudant", shape="database", fillcolor="orange")
    
    # Management & Orchestration
    mgmt_layer = Cluster("Management & Orchestration", shape="box", fillcolor="lightpink", style="filled")
    helm_charts = Helm("Helm Charts", shape="cylinder", fillcolor="pink")
    operator_auth = Operator("Operator (CRDs/Bindings)", shape="cylinder", fillcolor="pink")
    
    # Connections
    with Cluster("Deployment & Scheduling"):
        ingress >> guestbook_svc
        guestbook_svc >> guestbook_pod
        guestbook_svc >> redis_cache
        guestbook_pod >> |guestbook_pod| etcd
        guestbook_pod >> |guestbook_pod| apiserver
        
        # Storage Connections
        guestbook_pod >> empty_dir
        guestbook_pod >> host_path
        guestbook_pod >> nfs_storage
        guestbook_pod >> block_storage
        guestbook_pod >> cos_storage
        guestbook_pod >> external_db
        
        # Management Connections
        helm_charts >> block_storage
        helm_charts >> nfs_storage
        operator_auth >> external_db
        operator_auth >> cos_storage
        
    # Layout
    k8s_cluster >> app_layer
    app_layer >> storage_layer
    mgmt_layer >> storage_layer
    cloud >> mgmt_layer