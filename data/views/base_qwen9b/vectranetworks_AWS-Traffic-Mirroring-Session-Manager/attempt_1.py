from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.network import VPC, NetworkLoadBalancer, ElasticIP
from diagrams.aws.security import IAM
from diagrams.onprem.programming import Python
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.storage import S3
from diagrams.onprem.generic import External
from diagrams.programming.flowchart import Start, Stop, Process, Decision, InputOutput
from diagrams import Container

with Diagram("AWS VPC Traffic Mirroring Session Manager - Architecture", show=False, config={"ratios": "scale=500"}):

    # --- External & User Context ---
    with Cluster("User / Operator"):
        Operator = External("Security Analyst") << External("Operator", "Console")
    
    with Cluster("Entry Points & CLI Tools"):
        TapEntry = External("tap.py") << External("CLI", "Entry Point")
        ConfigEntry = External("config_vpc.py") << External("CLI", "Config Tool")
        ManageEntry = External("blacklist.py/whitelist.py") << External("CLI", "Management Tools")

    # --- Core Logic Package (aws_network_tap/) ---
    with Cluster("Core Business Logic"):
        # Client Layer
        Ec2Client = EC2("Ec2ApiClient [Singleton]")
        
        # Strategy Layer
        SpileTapper = Process("SpileTapper [Orchestrator]")
        
        # Strategy Implementation (Dynamic)
        with Cluster("Strategy Pattern: Enrollment Mode"):
            AutoStrategy = Process("Strategy: Auto Mode")
            WhitelistStrategy = Process("Strategy: Whitelist Mode")
            
            # Connect Strategies to Tapper
            SpileTapper >> AutoStrategy
            SpileTapper >> WhitelistStrategy
            
        # Factory Layer
        with Cluster("Factory Pattern: Resource Mgmt"):
            NlbFactory = Process("NlbFactory [Target Mgmt]")
            NlbTargetFactory = Process("NlbTargetFactory")
            
            # Connect Factories to Client
            Ec2Client >> NlbFactory
            Ec2Client >> NlbTargetFactory

        # Domain Logic Layer
        with Cluster("Session & Filter Logic"):
            Spile = Process("Spile [Session Driver]")
            SapFilter = Process("SapFilter [Traffic Filter]")
            TagConfig = Process("TagConfig [State Source]")
            
            # Logic Flow
            AutoStrategy >> Spile
            WhitelistStrategy >> Spile
            Spile >> SapFilter
            
            # Tag Config feeds everything
            TagConfig >> AutoStrategy
            TagConfig >> WhitelistStrategy
            TagConfig >> NlbFactory

        # Utilities
        AwsTag = Process("AwsTag [Serializer]")
        Constants = Process("Constants [Vendor ID]")
        
        # Connect Utilities
        AwsTag >> TagConfig
        Constants >> Spile
        Constants >> TagConfig

    # --- AWS Infrastructure (The Environment) ---
    with Cluster("AWS Cloud Environment"):
        # VPC Structure
        Vpc = VPC("Target VPC")
        Subnet = VPC("Target Subnet [Private]")
        
        # Components
        TargetNLB = NetworkLoadBalancer("Target NLB")
        
        # Instances
        Ec2Instance = EC2("Nitro EC2 Instance")
        Ec2Instance2 = EC2("Nitro EC2 Instance [Blacklisted]")
        
        # Connect Infrastructure
        Vpc >> Subnet
        Subnet >> TargetNLB
        Subnet >> Ec2Instance
        Subnet >> Ec2Instance2
        
        # Connect Logic to Infrastructure
        NlbFactory >> TargetNLB
        Spile >> Ec2Instance
        # Spile ignores Ec2Instance2 based on strategy
        
        # AWS Services
        with Cluster("AWS Managed Services"):
            AWSIam = IAM("AWS IAM [Permissions]")
            AWSLogs = External("CloudWatch Logs")
            
            Ec2Client >> AWSIam
            Spile >> AWSLogs

    # --- Data & Storage ---
    with Cluster("State Management & Data"):
        # Tag-Driven State (AWS Native)
        AwsTags = External("AWS Tags [Source of Truth]")
        
        # Local Cache (In-Memory)
        RegionCache = External("Region Cache [In-Memory]")
        
        # Historical Data
        S3Bucket = S3("S3 [Session History/Artifacts]")
        
        # Connect Data
        AwsTags >> TagConfig
        Ec2Client >> RegionCache
        Spile >> S3Bucket

    # --- Control Flow & Dynamics ---
    with Cluster("Control Flow & Lifecycle"):
        StartNode = Start("Start Workflow")
        StopNode = Stop("End / Drift Corrected")
        
        # Entry Point Flow
        Operator >> TapEntry
        TapEntry >> SpileTapper
        ConfigEntry >> TagConfig
        
        # Lifecycle Loop
        SpileTapper >> Spile
        Spile >> Decision("State Drift Detected?")
        
        with Cluster("Drift Correction Loop"):
            Decision("Yes") >> Spile
            Decision("No") >> StopNode
            
        # Connect Start/End
        StartNode >> TapEntry
        StopNode >> Operator

    # --- Cross-Cutting Concerns ---
    # Vendor Identification (Tagging Strategy)
    VendorTag = Process("Vendor Tagging [Vectra:...]")
    Spile >> VendorTag
    VendorTag >> AwsTags

    # Visual Styling
    Ec2Client.labelext("Singleton", "Singleton Pattern")
    SpileTapper.labelext("Orchestrator", "Strategy Pattern")
    NlbFactory.labelext("Factory", "Factory Method Pattern")
    AwsTags.labelext("Source of Truth", "Tag-Driven State")
    
    # Color Coding
    Ec2Client.color("lightblue")
    SpileTapper.color("lightgreen")
    TagConfig.color("lightyellow")
    AwsTags.color("lightgray")