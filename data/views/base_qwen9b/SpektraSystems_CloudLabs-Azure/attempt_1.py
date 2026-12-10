from diagrams import Group, Cluster, Diagram
from diagrams.aws.compute import EC2, Lambda, Fargate
from diagrams.aws.database import CosmosDB
from diagrams.aws.integration import EventBridge, APIGateway
from diagrams.aws.security import IAM, KMS
from diagrams.azure.compute import VM, AKS, ContainerRegistry
from diagrams.azure.database import BlobStorage, StorageAccounts
from diagrams.azure.monitor import ApplicationInsights, LogAnalyticsWorkspaces
from diagrams.azure.devops import ApplicationInsights as AzureAppInsights
from diagrams.azure.services import EventHubs, ServiceBus, LogicApps
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.iac import Terraform, Ansible
from diagrams.python.framework.flask import Flask
from diagrams.programming.language import Python, CSharp
from diagrams.onprem.ci import GithubActions
from diagrams.generic.network import Internet, VPC
from diagrams.programming.flowchart import StartEnd, PredefinedProcess, ManualInput, Operation, Decision, Terminate

# Define the diagram
with Diagram("CloudLabs-Azure: End-to-End Cloud Learning Architecture", show=False, direction="TB"):

    # --- External Actors & Clients ---
    with Cluster("Clients & Users"):
        User = StartEnd(name="User/Developer", shape="Cylinder")
        OnPremVM = StartEnd(name="On-Premise VM", shape="Cylinder")

    # --- Network & Connectivity ---
    with Cluster("Network & Security"):
        Internet = Internet()
        AzureVPC = VPC("Azure VNET")
        OnPremVPC = VPC("On-Prem VPC")
        
        # Security
        AzureFirewall = Operation("Azure Firewall")
        NSG = Operation("Network Security Groups")
        AAD = Operation("Azure Active Directory (AAD)")

        # Connectors
        User >> Internet
        OnPremVM >> Internet
        Internet >> AzureFirewall
        AzureFirewall >> AzureVPC
        Internet >> OnPremVPC
        AzureVPC - NSG - AzureVPC
        AAD >> User
        AAD >> AzureVPC

    # --- Governance & Identity (Top Layer) ---
    with Cluster("1. Governance & Identity"):
        ManagementGroup = Operation("Management Group")
        Blueprint = Operation("Azure Blueprints")
        Policy = Operation("Azure Policy")
        RBAC = Operation("Role-Based Access Control")
        
        SimulationTools = Cluster("Simulation Tools (Local)")
        with SimulationTools:
            SimGovernance = PredefinedProcess("Governance Sim")
            SimMigrate = PredefinedProcess("Migrate Sim")
            SimCompliance = PredefinedProcess("Compliance Sim")

        ManagementGroup > Blueprint
        ManagementGroup > Policy
        ManagementGroup >> RBAC
        Blueprint >> AzureVPC
        Policy >> AzureVPC
        SimGovernance >> User
        SimMigrate >> User
        SimCompliance >> User

    # --- Hybrid Migration (Left Column) ---
    with Cluster("2. Hybrid Server Migration"):
        Assess = Operation("Assessment & Grouping")
        Replication = Operation("Replication Service (Hyper-V Replica)")
        AzureMigrate = Operation("Azure Migrate Appliance (On-Prem)")
        MigrateVM = EC2("Migrated VM (IaaS)")
        Validate = Operation("Validation & Failover")

        OnPremVPC >> Assess
        Assess >> Replication
        Replication >> AzureMigrate
        AzureMigrate >> AzureVPC
        AzureMigrate > MigrateVM
        MigrateVM >> Validate
        Validate >> User

    # --- Data Engineering & Storage (Middle Layer) ---
    with Cluster("3. Data Engineering & Storage (Synapse)"):
        StorageAcc = StorageAccounts("Storage Account")
        BlobStorage = BlobStorage()
        DataLake = Operation("Data Lake Gen2")
        Synapse = Operation("Synapse Analytics")
        KeyVault = Operation("Key Vault")
        AzCopy = Operation("azcopy Tool")

        BlobStorage >> DataLake
        DataLake >> Synapse
        StorageAcc >> KeyVault
        KeyVault >> AzCopy
        AzCopy >> DataLake

    # --- Machine Learning (Right Column - Top) ---
    with Cluster("4. Machine Learning"):
        MlWorkspace = Operation("ML Workspace")
        ComputeCluster = Operation("Compute Cluster")
        EventHub = EventHubs()
        StreamAnalytics = Operation("Stream Analytics")
        MlWebSvc = Operation("ML Web Service (REST)")
        QnABot = Operation("Azure Bot Service")
        PowerBI = Operation("Power BI")

        # Ingestion
        EventHub >> StreamAnalytics
        MlWorkspace >> ComputeCluster
        
        # Processing & Intelligence
        StreamAnalytics >> MlWebSvc
        MlWebSvc >> User
        
        # Conversational AI
        QnABot >> User
        
        # Visualization
        StreamAnalytics >> PowerBI
        PowerBI >> User

    # --- Observability & Monitoring (Right Column - Bottom) ---
    with Cluster("5. Monitoring & Observability"):
        AppInsights = ApplicationInsights()
        AKSCluster = AKS("AKS Cluster")
        GrafanaDashboard = Grafana()
        LogAnalytics = LogAnalyticsWorkspaces()
        AlertRule = Operation("Alert Rules (ARM/PowerShell)")
        ActionGroup = Operation("Action Group")

        AKSCluster >> AppInsights
        AKSCluster >> LogAnalytics
        VM >> AppInsights
        AppInsights >> LogAnalytics
        LogAnalytics >> GrafanaDashboard
        LogAnalytics >> AlertRule
        AlertRule >> ActionGroup
        ActionGroup >> User

    # --- Application Modernization (Bottom Layer) ---
    with Cluster("6. Application Modernization (.NET)"):
        BlazorFrontend = Flask("Blazor WASM Frontend")
        FunctionApp = Lambda("Azure Function (C#)")
        CosmosDBNoSQL = CosmosDB()
        ManagedIdentity = Operation("Managed Identity")
        AADAuth = Operation("AAD Authentication")

        BlazorFrontend >> APIGateway
        APIGateway >> FunctionApp
        FunctionApp >> CosmosDBNoSQL
        FunctionApp --> ManagedIdentity
        ManagedIdentity >> CosmosDBNoSQL
        FunctionApp >> AADAuth
        AADAuth >> BlazorFrontend
        BlazorFrontend >> User

    # --- Infrastructure as Code & DevOps (Cross-cutting) ---
    with Cluster("DevOps & IaC"):
        Terraform = Terraform()
        Ansible = Ansible()
        GithubActions = GithubActions()

        Terraform >> AzureVPC
        Terraform >> StorageAcc
        Terraform >> AKS
        Ansible >> VM
        GithubActions >> Terraform
        GithubActions >> Ansible

    # --- Connectors between major domains ---
    # Data flow from Modernization to Monitoring
    FunctionApp >> AppInsights
    
    # Data flow from Migration to Data Layer
    MigrateVM >> LogAnalytics
    
    # Data flow from ML to Visualization
    StreamAnalytics > PowerBI

    # Styling
    User.color = "#FF5733"
    OnPremVM.color = "#33FF57"
    AzureVPC.color = "#3357FF"
    Internet.color = "#F0F0F0"
    ManagementGroup.color = "#800080"
    MigrateVM.color = "#FFC300"
    Synapse.color = "#DAF7A6"
    MlWorkspace.color = "#581845"
    AKSCluster.color = "#2E86C1"
    BlazorFrontend.color = "#C0392B"
    FunctionApp.color = "#D35400"
    CosmosDBNoSQL.color = "#16A085"
    Terraform.color = "#27AE60"
    GithubActions.color = "#2980B9"