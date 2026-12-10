from diagrams.cloud import cloud
from diagrams.k8s.controlplane import API, Scheduler, ControllerManager, Etcd
from diagrams.k8s.compute import Deployment, StatefulSet, Pod
from diagrams.k8s.rbac import Role, ServiceAccount
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim, StorageClass
from diagrams.k8s.network import Service, Ingress, NetworkPolicy
from diagrams.cloud import IBMCloud, S3, NFS, BlockStorage
from diagrams.onprem.database import MongoDB, Cloudant, Cassandra
from diagrams.programming.language import NodeJS, JavaScript, Python
from diagrams.ibm.applications import Guestbook
from diagrams.onprem.cicd import GitHub, GitHubActions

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
guestbook_ingress = Ingress("Guestbook Ingress (Domain)")

mongo_deployment = StatefulSet("MongoDB StatefulSet")
mongo_pods = Pod("MongoDB Replica Pods")
mongo_service = Service("MongoDB Service")
mongo_pvc = PersistentVolumeClaim("MongoDB PVC")
mongo_pv = PersistentVolume("MongoDB PV")

# Storage Layers
storage_class = StorageClass("Default Storage Class")
nfs_storage = NFS("IBM Cloud File Storage (NFS)")
s3_storage = S3("IBM Cloud Object Storage (S3)")
block_storage = BlockStorage("IBM Cloud Block Storage (SAN)")
cloudant_operator = API("Cloudant Operator")
cloudant_db = Cloudant("IBM Cloud Document DB")
cassandra_db = Cassandra("Cassandra Cluster")
cinder_vol = NFS("Cinder Volume (NFS)")

# External & Infrastructure
github_repo = GitHub("IBM Kubernetes Storage Workshop")
github_actions = GitHubActions("GitHub Actions CI/CD")

# Guestbook App Details
guestbook_nodejs = NodeJS("IBM Guestbook NodeJS")
guestbook_js = JavaScript("Entry.js, DataSources")
guestbook_python = Python("Backend Logic")

# Styling
# Colors
control_plane_color = "#5D8AA8"
app_color = "#6699CC"
storage_color = "#E0E0E0"
infra_color = "#CCCCCC"
db_color = "#0099CC"
# Shapes
guestbook_deployment.style = "fill=white,stroke=black,shadow=true"
guestbook_ingress.style = "fill=white,stroke=black,shadow=true"
mongo_deployment.style = "fill=lightblue,stroke=black,shadow=true"
cloudant_db.style = "fill=yellow,stroke=black,shadow=true"
s3_storage.style = "fill=lightyellow,stroke=black,shadow=true"
block_storage.style = "fill=lightcoral,stroke=black,shadow=true"
nfs_storage.style = "fill=lightcyan,stroke=black,shadow=true"
api_server.style = "fill=white,stroke=black,shadow=true"
cloudant_operator.style = "fill=lightgoldenrodyellow,stroke=black,shadow=true"
cassandra_db.style = "fill=lightgreen,stroke=black,shadow=true"
github_repo.style = "fill=white,stroke=black,shadow=true"

# Connections (Edges)

# 1. GitHub & CI/CD to K8s
github_repo >> github_actions
github_actions >> guestbook_deployment
github_actions >> mongo_deployment

# 2. K8s Control Plane
api_server >> scheduler
api_server >> controller_manager
api_server >> guestbook_deployment
api_server >> mongo_deployment
api_server << etcd
api_server >> ingress_controller

# 3. Kubernetes Internal Networking
guestbook_deployment >> guestbook_pods
guestbook_service << guestbook_pods
guestbook_ingress >> guestbook_service

mongo_deployment >> mongo_pods
mongo_service << mongo_pods
mongo_pvc >> mongo_pods
mongo_pv >> mongo_pvc # StatefulSet binds PVC
mongo_pv >> storage_class

# 4. Storage Abstraction
guestbook_pods >> nfs_storage
mongo_pods >> nfs_storage
mongo_pods >> s3_storage
mongo_pods >> block_storage

# 5. Guestbook Logic Flow
guestbook_deployment >> guestbook_nodejs
guestbook_nodejs >> guestbook_js
guestbook_js >> guestbook_python
guestbook_python >> guestbook_service

# 6. Operator Pattern (Lab 7)
cloudant_operator >> cloudant_db
cloudant_db >> nfs_storage # Abstracted storage view
cassandra_db >> cinder_vol
cinder_vol >> nfs_storage

# 7. External Cloud Providers
nfs_storage >> IBMCloud
s3_storage >> IBMCloud
block_storage >> IBMCloud
cloudant_db >> IBMCloud

# Legend
legend = """
Architecture: IBM Kubernetes Storage Workshop
1. Control Plane: API, Scheduler, Controller, Etcd
2. Apps: Guestbook (NodeJS), MongoDB (StatefulSet)
3. Storage: NFS, S3, Block, Cloudant, Cassandra
4. CI/CD: GitHub Actions
"""
legend.style = "fill=white,stroke=black,edge_color=black"
guestbook_deployment << legend