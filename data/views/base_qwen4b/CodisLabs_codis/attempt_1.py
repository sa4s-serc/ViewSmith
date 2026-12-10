from diagrams import CLD
from diagrams.cld import Box
from diagrams.vmware import Cloud, Compute, Network, VM
from diagrams.programming import Go, C, Python, JavaScript, TypeScript
from diagrams.aws import EBS, EC2, EKS, ELB, ALB, NAT
from diagrams.onprem import ZooKeeper, Etcd, Consul, Redis, Cassandra, Kafka, RabbitMQ, MySQL, PostgreSQL, MongoDB, Elasticsearch, Kafka, Consul
from diagrams.azure import AppService, KeyVault
from diagrams.k8s import Namespace, Pod, Service, Ingress, Deployment, ConfigMap, Secret

class Proxy(Go, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class Server(C, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class Dashboard(Javascript, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class Admin(Go, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class HA(Go, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class SlotIntegrity(C, style="black,fill=gray,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class Jemalloc(C, style="black,fill=gray,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class Coordination(Etcd, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")
class ExternalClient(Generic, style="black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10")

Proxy << "Redis Protocol" -> Server
Proxy << "Slot Routing" -> Server

SlotIntegrity << "Internal Hash Ring" -> Proxy
SlotIntegrity << "Data Partitioning" -> Server

Jemalloc << "Memory Allocator" -> Proxy
Jemalloc << "Memory Allocator" -> Server

Dashboard << "REST API" -> Proxy
Dashboard << "Web UI" -> Admin
Admin << "CLI Commands" -> Proxy
Admin << "Cluster Ops" -> SlotIntegrity

HA << "Sentinel Logic" -> Server
HA << "Failover" -> HA

Proxy << "Lazy Release" -> SlotIntegrity
Server << "Lazy Release" -> Proxy

Coordination << "State Store" -> Dashboard
Coordination << "State Store" -> SlotIntegrity

ExternalClient << "Read/Write" -> Proxy
Proxy << "Transparent Redirect" -> Server

Proxy.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
Server.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
Dashboard.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
Admin.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
HA.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
SlotIntegrity.style = "black,fill=gray,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
Jemalloc.style = "black,fill=gray,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
Coordination.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"
ExternalClient.style = "black,fill=white,shadow=true,note=none,shaded=false,fontname=Helvetica,fontsize=10"

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA

HA << "HA Daemon" -> Server
Server << "Redis Server" -> HA

SlotIntegrity << "Slot Info" -> Proxy
SlotIntegrity << "Slot Info" -> Server

Proxy << "Proxy Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Proxy

Server << "Redis Server" -> SlotIntegrity
SlotIntegrity << "Slot Integrity" -> Server

Proxy << "Proxy Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Proxy

Server << "Redis Server" -> Jemalloc
Jemalloc << "JEMalloc" -> Server

Dashboard << "Dashboard" -> Coordination
Coordination << "Etcd" -> Dashboard

Admin << "Admin CLI" -> Coordination
Coordination << "Etcd" -> Admin

HA << "HA Daemon" -> Coordination
Coordination << "Etcd" -> HA