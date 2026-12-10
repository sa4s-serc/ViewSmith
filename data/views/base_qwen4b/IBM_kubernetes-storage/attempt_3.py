from diagrams.k8s.controlplane import API, Scheduler, ControllerManager, Etcd
from diagrams.k8s.compute import Deployment, StatefulSet, Pod
from diagrams.k8s.rbac import Role, ServiceAccount
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim, StorageClass
from diagrams.k8s.network import Service

# Define Nodes
# Control Plane
api_server = API("IBM K8S API Server")
scheduler = Scheduler("Scheduler")
controller_manager = ControllerManager("Controller Manager")
etcd = Etcd("IBM Cloud Etcd Cluster")
ingress_controller = API("Ingress Controller (Traefik)")

# Application Layers
guestbook_deployment = Deployment("Guestbook Deployment")
guestbook_pods = Pod("Guestbook Pods")
guestbook_service = Service("Guestbook Cluster IP")

# Storage Layers - Lab 1 (Ephemeral)
empty_dir = StorageClass("emptyDir (Pod Bound)")
host_path = StorageClass("hostPath (Node Bound)")

# Storage Layers - Lab 2 (File)
nfs_storage = StorageClass("IBM Cloud File Storage (NFS)")

# Storage Layers - Lab 3 & 4 (Block & Stateful)
block_storage = StorageClass("IBM Cloud Block Storage (SAN)")
mongo_statefulset = StatefulSet("MongoDB StatefulSet")
mongo_pods = Pod("MongoDB Replica Pods")
mongo_service = Service("MongoDB Service")
mongo_pvc = PersistentVolumeClaim("MongoDB PVC")
mongo_pv = PersistentVolume("MongoDB PV")

# Storage Layers - Lab 5 (Object)
s3_storage = StorageClass("IBM Cloud Object Storage (S3)")
s3_pv = PersistentVolume("S3 PVC")

# Storage Layers - Lab 7 (Cloudant)
cloudant_operator = API("Cloudant Operator")
cloudant_db = API("IBM Cloud Document DB")

# CI/CD Infrastructure
github_actions = API("GitHub Actions CI/CD")

# Styling
# Colors
control_plane_color = "#5D8AA8"
app_color = "#6699CC"
storage_color = "#E0E0E0"
db_color = "#0099CC"
ephemeral_color = "#FFCCCB"
cloud_color = "#D4E157"

# Shapes
guestbook_deployment.style = "fill=white,stroke=black,shadow=true"
guestbook_service.style = "fill=white,stroke=black,shadow=true"
nfs_storage.style = "fill=lightblue,stroke=black,shadow=true"
block_storage.style = "fill=lightcoral,stroke=black,shadow=true"
s3_storage.style = "fill=lightyellow,stroke=black,shadow=true"
cloudant_db.style = "fill=gold,stroke=black,shadow=true"
cloudant_operator.style = "fill=lightgoldenrodyellow,stroke=black,shadow=true"
mongo_statefulset.style = "fill=lightgreen,stroke=black,shadow=true"
empty_dir.style = "fill=ephemeral_color,stroke=black,shadow=true"
host_path.style = "fill=ephemeral_color,stroke=black,shadow=true"
github_actions.style = "fill=white,stroke=black,shadow=true"
api_server.style = "fill=white,stroke=black,shadow=true"

# Connections (Edges)

# 1. GitHub & CI/CD to K8s
github_actions >> guestbook_deployment
github_actions >> mongo_statefulset
github_actions >> cloudant_operator

# 2. K8s Control Plane
api_server >> scheduler
api_server >> controller_manager
api_server >> guestbook_deployment
api_server >> mongo_statefulset
api_server >> cloudant_operator
api_server << etcd
api_server >> ingress_controller

# 3. Kubernetes Internal Networking
guestbook_deployment >> guestbook_pods
guestbook_service << guestbook_pods

mongo_statefulset >> mongo_pods
mongo_service << mongo_pods
mongo_pvc >> mongo_pods
mongo_pv >> mongo_pvc

# 4. Storage Abstraction & Provisions
# Lab 1: Ephemeral Storage
guestbook_pods >> empty_dir
guestbook_pods >> host_path

# Lab 2: File Storage
guestbook_pods >> nfs_storage

# Lab 3/4: Block & Stateful
guestbook_pods >> nfs_storage # Guestbook can also use NFS
mongo_pods >> block_storage
mongo_pvc >> block_storage # PVC bound to PV bound to Block Storage

# Lab 5: Object Storage
guestbook_pods >> s3_storage # Mounting S3 as PVC
s3_pv >> s3_storage

# Lab 7: Operator Pattern
cloudant_operator >> cloudant_db
cloudant_db >> nfs_storage # Operator abstracts the external cloud resource

# 5. External Cloud Providers (IBM Cloud)
nfs_storage >> "IBM Cloud File Storage"
block_storage >> "IBM Cloud Block Storage"
s3_storage >> "IBM Cloud Object Storage"
cloudant_db >> "IBM Cloud Document DB"