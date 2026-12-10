from diagrams import CLD
from diagrams.aws.compute import EKS
from diagrams.k8s.controlplane import API
from diagrams.k8s.compute import Deployment, StatefulSet, ReplicaSet
from diagrams.k8s.rbac import Role, ServiceAccount
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.aws.storage import S3, EFS
from diagrams.onprem.database import MongoDB, Cloudant
from diagrams.ibm.storage import BlockStorage
from diagrams.k8s.network import Service, Ingress
from diagrams.gcp.storage import GCS
from diagrams.onprem.database import Cassandra
from diagrams.onprem.network import NFS
from diagrams.openstack.storage import Cinder
from diagrams.aws.iot import IoT
from diagrams.programming.language import NodeJS
from diagrams.ibm.applications import Guestbook
from diagrams.onprem.cicd import GitHubActions

# Define Nodes
eks_cluster = EKS("IBM K8S Cluster (IKS)")
api_server = API("API Server")
controller_manager = API("Controller Manager")
etcd = API("ETCD")
ingress_controller = API("Ingress Controller")
guestbook_deployment = Deployment("Guestbook Deployment")
guestbook_statefulset = StatefulSet("MongoDB ReplicaSet")
guestbook_replicaset = ReplicaSet("MongoDB ReplicaSet")
pvc_guestbook = PersistentVolumeClaim("Guestbook PVC")
pvc_database = PersistentVolumeClaim("Database PVC")
pv_guestbook = PersistentVolume("Guestbook PV")
pv_database = PersistentVolume("Database PV")
storage_class = PersistentVolume("StorageClass")
nfs_storage = NFS("NFS Storage")
s3_storage = S3("IBM Object Storage (S3)")
block_storage = BlockStorage("IBM Block Storage (SAN)")
cloudant_db = Cloudant("IBM Cloudant")
cassandra_db = Cassandra("Cassandra Cluster")
cinder_vol = Cinder("Cinder Volume")
guestbook_service = Service("Guestbook Service")
database_service = Service("Database Service")
guestbook_ingress = Ingress("Guestbook Ingress")
cloudant_operator = API("Cloudant Operator")
github_repo = GitHubActions("IBM Kubernetes Storage Workshop Repo")

# Style
guestbook_deployment.style = "fill=lightblue,stroke=black"
guestbook_statefulset.style = "fill=lightblue,stroke=black"
storage_class.style = "fill=lightgreen,stroke=black"
pv_guestbook.style = "fill=lightgray,stroke=black"
pv_database.style = "fill=lightgray,stroke=black"
nfs_storage.style = "fill=lightyellow,stroke=black"
s3_storage.style = "fill=lightpink,stroke=black"
block_storage.style = "fill=lightcoral,stroke=black"
cloudant_db.style = "fill=lightcyan,stroke=black"
cassandra_db.style = "fill=lightgreen,stroke=black"
cinder_vol.style = "fill=lightgray,stroke=black"
guestbook_service.style = "fill=white,stroke=black"
database_service.style = "fill=white,stroke=black"
guestbook_ingress.style = "fill=white,stroke=black"
cloudant_operator.style = "fill=lightgoldenrodyellow,stroke=black"
github_repo.style = "fill=lightblue,stroke=black"
eks_cluster.style = "fill=white,stroke=black"
api_server.style = "fill=white,stroke=black"
controller_manager.style = "fill=white,stroke=black"
etcd.style = "fill=white,stroke=black"
ingress_controller.style = "fill=white,stroke=black"
guestbook_service.style = "fill=white,stroke=black"
database_service.style = "fill=white,stroke=black"
guestbook_ingress.style = "fill=white,stroke=black"
github_repo.style = "fill=white,stroke=black"

# Draw the diagram
guestbook_deployment << guestbook_statefulset
guestbook_deployment >> guestbook_service
guestbook_service << guestbook_ingress
guestbook_ingress >> Guestbook("IBM Guestbook NodeJS")
guestbook_deployment >> pv_guestbook
guestbook_ingress >> guestbook_service

guestbook_statefulset << guestbook_replicaset
guestbook_replicaset >> guestbook_service
guestbook_replicaset >> pv_database
guestbook_statefulset >> pv_database

pv_guestbook >> storage_class
pv_database >> storage_class

guestbook_ingress >> ingress_controller
ingress_controller >> api_server
api_server << etcd
api_server >> controller_manager

guestbook_deployment << eks_cluster
guestbook_statefulset << eks_cluster

eks_cluster >> nfs_storage
nfs_storage >> pv_guestbook
nfs_storage >> pv_database

eks_cluster >> s3_storage
s3_storage >> pv_guestbook
s3_storage >> pv_database

eks_cluster >> block_storage
block_storage >> pv_database

cloudant_operator >> cloudant_db
cloudant_db >> pv_database

cassandra_db >> pv_database
cassandra_db >> storage_class

cinder_vol >> storage_class

github_repo >> guestbook_deployment
github_repo >> guestbook_statefulset

# Final connections
github_repo << Guestbook("IBM Guestbook NodeJS")

# Legend
legend = """
Legend:
EKS - IBM Kubernetes Service
API - Kubernetes API Server
Deployment - Guestbook App
StatefulSet - MongoDB
ReplicaSet - MongoDB
PV - Persistent Volume
PVC - Persistent Volume Claim
StorageClass - Kubernetes Storage Class
NFS - Network File System
S3 - Object Storage
Block - Block Storage
Cloudant - Document DB
CSI - Container Storage Interface
"""

guestbook_deployment << legend
guestbook_statefulset << legend
pv_guestbook << legend
pv_database << legend
nfs_storage << legend
s3_storage << legend
block_storage << legend
cloudant_db << legend
cassandra_db << legend
cinder_vol << legend
storage_class << legend
github_repo << legend
api_server << legend
controller_manager << legend
etcd << legend
ingress_controller << legend
cloudant_operator << legend
eks_cluster << legend

# Render
guestbook_deployment.draw("k8s_storage_architecture")