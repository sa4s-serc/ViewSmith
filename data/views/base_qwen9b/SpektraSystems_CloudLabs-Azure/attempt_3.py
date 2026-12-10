from diagrams import Diagram, Cluster
from diagrams.onprem.network import VPC, Internet, Firewall
from diagrams.onprem.security import LoadBalancer
from diagrams.onprem.iac import Terraform, Ansible
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.analytics import PowerBI
from diagrams.onprem.monitoring import Grafana
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.compute import VM, AKS, ContainerRegistry, FunctionApps, AppServices
from diagrams.azure.database import BlobStorage, CosmosDBForMongoDB
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.devops import ApplicationInsights
from diagrams.azure.iot import EventHubs, ServiceBus
from diagrams.azure.datafactory import DataFactory
from diagrams.azure.web import WebApp
from diagrams.onprem.workflow import Airflow
from diagrams.generic.programming import Python, CSharp, DotNet
from diagrams.programming.flowchart import StartEnd, PredefinedProcess, Operation, Decision, ManualInput
from diagrams.custom import Custom

with Diagram(
    "CloudLabs-Azure: Modular Learning & Simulation Architecture",
    show=False,
    direction="TB",
    width=200,
    height=400
):
    
    # Styling
    UserStyle = {"fill": "#ffcccc"}
    OnPremStyle = {"fill": "#ccffcc"}
    AzureStyle = {"fill": "#cce5ff"}
    SimStyle = {"fill": "#ffffcc", "stroke": "#333333", "stroke_width": 2}
    IaCStyle = {"fill": "#e6e6fa"}
    
    with Cluster("External Entities", "Clients"):
        User = StartEnd(name="Student/Dev", shape="Cylinder", style=UserStyle)
        OnPremVM = StartEnd(name="On-Prem Server", shape="Cylinder", style=OnPremStyle)
        
    with Cluster("Network & Security Layer", "Network"):
        Internet = Internet()
        AzureVPC = VPC("Azure VNet")
        OnPremVPC = VPC("On-Prem VPC")
        Firewall = Firewall("Azure Firewall")
        AAD = ActiveDirectory("Azure AD / Entra ID")
        LoadBalancer = LoadBalancer("Azure Load Balancer")
        
        # Connectivity
        User >> Internet
        OnPremVM >> Internet
        Internet > Firewall > AzureVPC
        Internet > OnPremVPC
        AzureVPC > LoadBalancer > User
        AAD >> User

    # Domain 1: Governance & Identity
    with Cluster("1. Governance & Identity", "Governance"):
        ManagementGroup = Custom("Management Group", "MGR", fill="#e6b3b3")
        Blueprints = Custom("Azure Blueprints", "BP", fill="#b3d9e6")
        Policies = Custom("Azure Policy", "POL", fill="#d9b3b3")
        RBAC = Custom("Role-Based Access", "RBAC", fill="#b3e6d9")
        SimGovernance = PredefinedProcess("Governance Sim (.exe)", style=SimStyle)
        
        ManagementGroup > Blueprints
        ManagementGroup > Policies
        ManagementGroup >> RBAC
        Blueprints >> AzureVPC
        Policies >> AzureVPC
        SimGovernance >> User

    # Domain 2: Hybrid Migration
    with Cluster("2. Hybrid Server Migration", "Migration"):
        Assess = Operation("Assessment (Azure Migrate)")
        Replica = Operation("Hyper-V Replica")
        MigrateAppliance = Custom("Migrate Appliance", "MIG-A", fill="#ffe6cc", style=SimStyle)
        MigratedVM = VM("Migrated IaaS VM")
        Validate = Operation("Validation & Failover")
        
        OnPremVPC >> Assess
        Assess >> Replica
        Replica >> MigrateAppliance
        MigrateAppliance >> AzureVPC
        MigrateAppliance > MigratedVM
        MigratedVM >> Validate
        Validate >> User

    # Domain 3: Data Engineering (Synapse)
    with Cluster("3. Data Engineering (Synapse)", "DataEng"):
        StorageAcc = StorageAccounts("Storage Account")
        Blob = BlobStorage()
        DataLake = Custom("Data Lake Gen2", "DLG2", fill="#d9e6ff")
        Synapse = Custom("Synapse Workspace", "SYN", fill="#e6ccff")
        KeyVault = Custom("Key Vault", "KV", fill="#ffd9cc")
        AzCopy = PredefinedProcess("azcopy", style=SimStyle)
        DataFactory = DataFactory()
        Airflow = Airflow()
        
        Blob >> DataLake
        DataLake >> Synapse
        StorageAcc >> KeyVault
        KeyVault >> AzCopy
        AzCopy >> DataLake
        DataFactory >> Blob
        Airflow >> DataFactory

    # Domain 4: Machine Learning
    with Cluster("4. Machine Learning", "ML"):
        MLWorkspace = Custom("ML Workspace", "ML-W", fill="#ccffcc")
        ComputeCluster = Custom("Compute Cluster", "CC", fill="#e6ccff")
        EventHub = EventHubs()
        StreamAnalytics = Custom("Stream Analytics", "SA", fill="#ccffff")
        MlWebSvc = Custom("ML Web Service", "ML-WEB", fill="#ffcccc")
        QnABot = Custom("Azure Bot Service", "BOT", fill="#e6e6cc")
        
        EventHub >> StreamAnalytics
        MLWorkspace >> ComputeCluster
        StreamAnalytics >> MlWebSvc
        MlWebSvc >> User
        QnABot >> User
        StreamAnalytics >> DataLake

    # Domain 5: Observability
    with Cluster("5. Monitoring & Observability", "Monitor"):
        AppInsights = ApplicationInsights()
        AKS = AKS("AKS Cluster")
        ContainerReg = ContainerRegistry()
        Grafana = Grafana()
        AlertRule = Operation("Alert Rules (ARM)")
        ActionGroup = Custom("Action Group", "AG", fill="#ffccff")
        
        AKS >> AppInsights
        AKS >> Grafana
        VM >> AppInsights
        AppInsights >> ActionGroup
        ActionGroup >> User
        Grafana >> User
        AKS >> ContainerReg

    # Domain 6: Modernization
    with Cluster("6. App Modernization (.NET)", "Modernize"):
        BlazorFrontend = Custom("Blazor WASM", "BLZ", fill="#ffccff")
        FunctionApp = FunctionApps("Function App (C#)", style=AzureStyle)
        CosmosNoSQL = CosmosDBForMongoDB("Cosmos DB NoSQL")
        ManagedIdentity = Custom("Managed Identity", "MI", fill="#ccffcc")
        
        BlazorFrontend >> LoadBalancer
        LoadBalancer >> FunctionApp
        FunctionApp >> CosmosNoSQL
        FunctionApp >> ManagedIdentity
        ManagedIdentity >> CosmosNoSQL
        FunctionApp >> AppInsights

    # Domain 7: Infrastructure as Code & DevOps
    with Cluster("DevOps & IaC", "DevOps"):
        Terraform = Terraform()
        Ansible = Ansible()
        GithubActions = GithubActions()
        
        Terraform >> AzureVPC
        Terraform >> StorageAcc
        Terraform >> AKS
        Ansible >> VM
        Ansible >> OnPremVM
        GithubActions >> Terraform
        GithubActions >> Ansible
        GithubActions >> FunctionApps

    # Cross-Domain Data Flows
    MigratedVM >> DataLake
    MigratedVM >> AppInsights
    MlWebSvc >> Grafana
    FunctionApp >> DataFactory