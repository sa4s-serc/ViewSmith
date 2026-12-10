from diagrams import Diagram, Cluster
from diagrams.k8s.compute import Pod, StatefulSet, Deployment, DaemonSet
from diagrams.k8s.controlplane import APIServer, Etcd
from diagrams.k8s.network import Service, Ingress
from diagrams.k8s.storage import PVC, PV, StorageClass
from diagrams.onprem.iac import Helm
from diagrams.onprem.workflow import Operator
from diagrams.onprem.network import NFS, S3, FlexVolume
from diagrams.onprem.database import MongoDB, Database
from diagrams.ibm.general import Cloudant
from diagrams.ibm.storage import BlockStorage, FileStorage, ObjectStorage
from diagrams.generic.container import Docker
from diagrams.programming.language import NodeJS
from diagrams.onprem.iac import Kubernetes

# Define the diagram
with Diagram(
    "IBM Kubernetes Storage Workshop Architecture",
    show=False,
    direction="TB",
    rankdir="TB"
):
    
    # Top Level: Cloud & Cluster
    cloud_ctx = Cluster("IBM Cloud Environment", fillcolor="lightblue", style="filled")
    
    # Kubernetes Control Plane
    k8s_control = Cluster("Kubernetes Control Plane", fillcolor="lightyellow", style="filled")
    api = APIServer("API Server")
    etcd_cluster = Etcd("Etcd Cluster")
    controller = DaemonSet("Controller Manager")
    scheduler = DaemonSet("Scheduler")
    kubelet = DaemonSet("Kubelet")
    
    # Management & Orchestration Layer
    mgmt_layer = Cluster("Infrastructure as Code & Operators", fillcolor="lightpink", style="filled")
    helm = Helm("Helm Charts")
    operator = Operator("Operator Pattern (CRDs/Bindings)")
    csi_drivers = Cluster("Storage Drivers", fillcolor="lightgray", style="filled")
    flexvol = FlexVolume("FlexVolume Driver")
    csi = Kubernetes("CSI Driver")
    
    # Application Layer
    app_layer = Cluster("Application Layer (Guestbook)", fillcolor="lightgreen", style="filled")
    guestbook_app = Deployment("Node.js Guestbook App")
    mongostateful = StatefulSet("MongoDB ReplicaSet")
    guestbook_svc = Service("guestbook-service", shape="db")
    ingress = Ingress("Ingress Controller")
    
    # Storage Abstraction Layers
    storage_layers = Cluster("Storage Abstraction Layers", fillcolor="lightcyan", style="filled")
    
    # Layer 1: Node-Level (Ephemeral & Local)
    layer1 = Cluster("Layer 1: Node-Level (Ephemeral & Local)", fillcolor="#d4e6b5", style="filled")
    pv_emptydir = PV("EmptyDir (tmpfs/host)", shape="database")
    pv_hostpath = PV("HostPath", shape="database")
    pvc_ephemeral = PVC("Ephemeral PVC")
    
    # Layer 2: Zone/Cluster-Level (Network Attached)
    layer2 = Cluster("Layer 2: Zone/Cluster-Level (Network Attached)", fillcolor="#b5d4e6", style="filled")
    nfs_plugin = FileStorage("IBM File Storage (NFS)")
    block_plugin = BlockStorage("IBM Block Storage")
    pvc_nfs = PVC("NFS PVC (RWX)")
    pvc_block = PVC("Block PVC")
    
    # Layer 3: Region/Global (Object & External)
    layer3 = Cluster("Layer 3: Region/Global (Object & External)", fillcolor="#e6b5d4", style="filled")
    cos_bucket = ObjectStorage("IBM Cloud Object Storage (S3 API)")
    cos_mount = FlexVolume("s3fs-fuse Mount")
    pvc_cos = PVC("COS PVC")
    
    # External Services
    external_services = Cluster("External Managed Services", fillcolor="#d4b5e6", style="filled")
    cloudant_svc = Cloudant("IBM Cloudant DB")
    
    # Connections: Application to Storage
    with Cluster("Data Flow & Persistence"):
        ingress >> guestbook_svc
        
        # Guestbook App Connections
        guestbook_svc >> guestbook_app
        guestbook_svc >> mongostateful
        guestbook_svc >> pvc_ephemeral
        guestbook_svc >> pvc_nfs
        guestbook_svc >> pvc_block
        guestbook_svc >> pvc_cos
        
        # StatefulSet Connection
        mongostateful >> cos_mount
        
        # External Service Connection (Operator Managed)
        operator >> cloudant_svc
        
        # Driver Installation
        helm >> block_plugin
        helm >> nfs_plugin
        flexvol >> cos_bucket
        
        # Volume Binding
        pvc_ephemeral >> pv_emptydir
        pvc_ephemeral >> pv_hostpath
        pvc_nfs >> nfs_plugin
        pvc_block >> block_plugin
        pvc_cos >> cos_mount

    # Layout Connections
    k8s_control >> mgmt_layer
    mgmt_layer >> storage_layers
    storage_layers >> app_layer
    external_services >> storage_layers
    cloud_ctx >> k8s_control