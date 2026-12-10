from diagrams import Diagram, Cluster
from diagrams.onprem.iac import Terraform, CloudFormation
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.compute import VM, VMSS, AutomanagedVM
from diagrams.azure.network import Subnets, NetworkSecurityGroups, VirtualNetworks, LoadBalancers, VirtualNetworkGateways
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.database import SQLServers
from diagrams.onprem.workflow import Ansible, Docker
from diagrams.onprem.iac import Pulumi
from diagrams.generic.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.analytics import Hadoop
from diagrams.onprem.queue import Rabbitmq
from diagrams.onprem.inmemory import Aerospike
from diagrams.onprem.vcs import Github
from diagrams.azure.web import APIConnections
from diagrams.azure.devops import Pipelines
from diagrams.azure.monitor import Monitor
from diagrams.programming.language import Python, Bash, PowerShell
from diagrams.generic.os import Ubuntu, CentOS
from diagrams.k8s.controlplane import API, APIServer
from diagrams.k8s.compute import Deployment, Pod
from diagrams.onprem.iac import ArgoCD
from diagrams.programming.framework import Flask
from diagrams.onprem.analytics import Snowflake
from diagrams.onprem.database import MongoDB
from diagrams.onprem.blockchain import Ethereum
from diagrams.azure.migration import DatabaseMigrationServices
from diagrams.azure.iot import IotHub
from diagrams.azure.enduser import Workbooks
from diagrams.aws.security import KMS
from diagrams.azure.storage import QueuesStorage

with Diagram("Azure Stack QuickStart Architecture", show=False):
    with Cluster("Infrastructure as Code"):
        Terraform << Terraform("Terraform")
        CloudFormation << CloudFormation("CloudFormation")
        Pulumi << Pulumi("Pulumi")
        Ansible << Ansible("Ansible")

    with Cluster("Identity & Networking"):
        AD << ActiveDirectory("Active Directory")
        VNet << VirtualNetworks("VNet")
        NSG << NetworkSecurityGroups("NSG")
        LB << LoadBalancers("Load Balancer")
        VPN << VirtualNetworkGateways("VPN Gateway")
        AD.connect(VNet)
        VNet.connect(NSG)
        VNet.connect(LB)
        VNet.connect(VPN)
        LB.connect(APIConnections)

    with Cluster("Compute & Virtualization"):
        Vm1 << VM("VM Instance")
        Vm2 << VM("VM Instance")
        VMSS << VMSS("VM Scale Set")
        AutoVM << AutomanagedVM("Automanaged VM")
        Docker << Docker("Docker")
        K8sAPI << APIServer("K8s API Server")
        Pod << Pod("Pod")
        Deployment << Deployment("Deployment")
        
        Vm1.connect(APIConnections)
        Vm2.connect(APIConnections)
        VMSS.connect(APIConnections)
        AutoVM.connect(APIConnections)
        Docker.connect(APIConnections)
        K8sAPI.connect(Deployment)
        Deployment.connect(Pod)

    with Cluster("Data & Storage"):
        Storage << StorageAccounts("Storage Accounts")
        SQL << SQLServers("SQL Server")
        Blob << QueuesStorage("Blob Storage")
        RedisCache << Redis("Redis Cache")
        Mongo << MongoDB("MongoDB")
        MySQLDB << MySQL("MySQL")
        HadoopCluster << Hadoop("Hadoop Cluster")
        
        Storage.connect(VM1)
        Storage.connect(VM2)
        Storage.connect(VMSS)
        Storage.connect(SQL)
        Storage.connect(AutoVM)
        Blob.connect(SQL)
        RedisCache.connect(VM1)
        Mongo.connect(VM2)
        MySQLDB.connect(HadoopCluster)

    with Cluster("Applications & Workloads"):
        App << Flask("App Server")
        API << APIConnections("API Gateway")
        IoT << IotHub("IoT Hub")
        Analytics << Workbooks("Power BI / Analytics")
        Blockchain << Ethereum("Ethereum Node")
        
        App.connect(API)
        API.connect(VM1)
        API.connect(VM2)
        API.connect(SQL)
        IoT.connect(VM2)
        Analytics.connect(SQL)
        Blockchain.connect(VM2)

    with Cluster("DevOps & Monitoring"):
        Monitor << Monitor("Azure Monitor")
        Pipelines << Pipelines("Pipelines")
        ArgoCD << ArgoCD("ArgoCD")
        Github << Github("GitHub")
        BashScript << Bash("Bash Script")
        PS1Script << PowerShell("PowerShell Script")
        
        Monitor.connect(VM1)
        Monitor.connect(VM2)
        Monitor.connect(SQL)
        Monitor.connect(K8sAPI)
        Pipelines.connect(Github)
        Pipelines.connect(Terraform)
        Pipelines.connect(CloudFormation)
        ArgoCD.connect(K8sAPI)
        BashScript.connect(Ansible)
        PS1Script.connect(ANSIBLE)

    with Cluster("Security & Migration"):
        KMSKey << KMS("Key Management Service")
        Migrate << DatabaseMigrationServices("Migration Service")
        
        KMSKey.connect(VM1)
        KMSKey.connect(VM2)
        KMSKey.connect(SQL)
        Migrate.connect(SQL)
        Migrate.connect(MySQLDB)
        Migrate.connect(Mongo)

    # Cross-cluster connections
    Terraform.connect(Storage)
    Terraform.connect(VNet)
    Terraform.connect(VM1)
    Terraform.connect(VM2)
    
    Pipelines.connect(Monitor)
    Pipelines.connect(AD)
    
    Ansible.connect(Docker)
    Ansible.connect(K8sAPI)
    
    AD.connect(VM1)
    AD.connect(SQL)
    
    Storage.connect(KMSKey)
    
    # Highlighting Hybrid focus
    CloudFormation.connect(VNet)
    CloudFormation.connect(SQL)
    CloudFormation.connect(VMSS)