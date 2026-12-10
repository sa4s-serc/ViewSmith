from diagrams import Diagram, Cluster
from diagrams.onprem.iac import Terraform, CloudFormation, Pulumi
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.compute import VM, VMSS, AutomanagedVM
from diagrams.azure.network import Subnets, NetworkSecurityGroups, VirtualNetworks, LoadBalancers, VirtualNetworkGateways
from diagrams.azure.storage import StorageAccounts, QueuesStorage
from diagrams.azure.database import SQLServers
from diagrams.onprem.workflow import Ansible
from diagrams.onprem.iac import ArgoCD
from diagrams.generic.os import Ubuntu, CentOS
from diagrams.programming.language import Python, Bash, PowerShell
from diagrams.k8s.controlplane import APIServer
from diagrams.k8s.compute import Deployment, Pod
from diagrams.onprem.vcs import Github
from diagrams.azure.devops import Pipelines
from diagrams.azure.monitor import Monitor
from diagrams.azure.iot import IotHub
from diagrams.azure.migration import DatabaseMigrationServices
from diagrams.onprem.analytics import Hadoop
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.database import MySQL, MongoDB
from diagrams.onprem.blockchain import Ethereum
from diagrams.aws.security import KMS
from diagrams.programming.framework import Flask

with Diagram("Azure Stack QuickStart Architecture", show=False):
    # IaC and Provisioning Layer
    with Cluster("Infrastructure as Code"):
        Terraform << Terraform("Terraform")
        Pulumi << Pulumi("Pulumi")
        ArgoCD << ArgoCD("ArgoCD")
        Ansible << Ansible("Ansible")
        BashScript << Bash("Bash Staging")
        PS1Script << PowerShell("PowerShell DSC")

    # Identity and Networking Layer
    with Cluster("Identity & Networking"):
        AD << ActiveDirectory("Active Directory")
        VNet << VirtualNetworks("VNet")
        NSG << NetworkSecurityGroups("NSG")
        LB << LoadBalancers("Load Balancer")
        VPN << VirtualNetworkGateways("VPN Gateway")
        KMSKey << KMS("Key Vault")

    # Compute and Virtualization Layer
    with Cluster("Compute & Virtualization"):
        VM1 << VM("Custom VM (Ubuntu)")
        VM2 << VM("Custom VM (CentOS)")
        VMSS << VMSS("VM Scale Set")
        AutoVM << AutomanagedVM("Automanaged VM")
        DockerContainer << Redis("Docker Swarm")
        K8sAPI << APIServer("K8s API")
        AppServer << Flask("Northwind App")

    # Data and Storage Layer
    with Cluster("Data & Storage"):
        Storage << StorageAccounts("Managed Disks")
        SQL << SQLServers("SQL AlwaysOn")
        Blob << QueuesStorage("Blob Storage")
        MongoDB << MongoDB("MongoDB Cluster")
        HadoopCluster << Hadoop("Hadoop Cluster")
        RedisCache << Redis("Redis Cache")

    # Applications and Workloads Layer
    with Cluster("Applications & Workloads"):
        IoTHub << IotHub("IoT Hub")
        Blockchain << Ethereum("Ethereum Node")
        Analytics << Monitor("Power BI")
        Migrate << DatabaseMigrationServices("DB Migration")

    # DevOps and Monitoring Layer
    with Cluster("DevOps & Monitoring"):
        Pipelines << Pipelines("Azure Pipelines")
        GithubRepo << Github("GitHub")
        MonitorService << Monitor("Azure Monitor")

    # IaC Connections
    Terraform.connect(VNet)
    Terraform.connect(Storage)
    Terraform.connect(VM1)
    Terraform.connect(VM2)
    Terraform.connect(VMSS)
    
    Pulumi.connect(VNet)
    Pulumi.connect(SQL)
    Pulumi.connect(VMSS)
    
    Pipelines.connect(GithubRepo)
    Pipelines.connect(Terraform)
    Pipelines.connect(Pulumi)
    Pipelines.connect(Ansible)

    # Identity and Networking Connections
    AD.connect(VNet)
    AD.connect(SQL)
    AD.connect(VM1)
    AD.connect(VM2)
    
    VNet.connect(NSG)
    VNet.connect(LB)
    VNet.connect(VPN)
    
    KMSKey.connect(VM1)
    KMSKey.connect(VM2)
    KMSKey.connect(SQL)
    KMSKey.connect(AD)

    # Compute and Virtualization Connections
    VM1.connect(LB)
    VM2.connect(LB)
    VMSS.connect(LB)
    AutoVM.connect(LB)
    DockerContainer.connect(LB)
    K8sAPI.connect(DockerContainer)
    K8sAPI.connect(Deployment)
    Deployment.connect(Pod)
    
    AppServer.connect(LB)
    AppServer.connect(SQL)

    # Data and Storage Connections
    Storage.connect(VM1)
    Storage.connect(VM2)
    Storage.connect(VMSS)
    Storage.connect(AutoVM)
    Storage.connect(SQL)
    Storage.connect(AppServer)
    
    Blob.connect(SQL)
    Blob.connect(HadoopCluster)
    RedisCache.connect(VM1)
    MongoDB.connect(VM2)
    HadoopCluster.connect(Storage)

    # Applications and Workloads Connections
    IoTHub.connect(VM2)
    Blockchain.connect(VM2)
    Analytics.connect(SQL)
    Migrate.connect(SQL)
    Migrate.connect(MongoDB)
    Migrate.connect(HadoopCluster)

    # DevOps and Monitoring Connections
    MonitorService.connect(VM1)
    MonitorService.connect(VM2)
    MonitorService.connect(SQL)
    MonitorService.connect(K8sAPI)
    
    Ansible.connect(DockerContainer)
    Ansible.connect(K8sAPI)
    Ansible.connect(BashScript)
    Ansible.connect(PS1Script)

    # Hybrid and Cross-Cluster Connections
    VPN.connect(VNet)
    VPN.connect(AD)
    
    Terraform.connect(KMSKey)
    Pipelines.connect(MonitorService)
    Pipelines.connect(Migrate)
    
    # Highlighting Script Patterns
    BashScript.connect(Storage)
    PS1Script.connect(SQL)