from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, NLB
from diagrams.aws.security import IAM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudWatch
from diagrams.onprem.generic import External
from diagrams.programming.flowchart import Start, Stop, Process, Decision, InputOutput
from diagrams.aws.general import Client

with Diagram("AWS VPC Traffic Mirroring Session Manager", show=False, config={"ratios": "scale=500"}):

    # --- User & Entry Points ---
    with Cluster("User & Entry Points"):
        Operator = External("Security Analyst")
        TapCLI = External("tap.py [Entry]")
        ConfigCLI = External("config_vpc.py [Init]")
        MgmtCLI = External("blacklist/whitelist.py")

    # --- Core Application Logic ---
    with Cluster("Core Application Logic"):
        # Singleton Client
        Ec2Client = Client("Ec2ApiClient [Singleton]")
        
        # Orchestration & Strategy
        SpileTapper = Process("SpileTapper [Orchestrator]")
        
        with Cluster("Strategy Pattern: Enrollment"):
            AutoStrategy = Process("Strategy: Auto Mode")
            WhitelistStrategy = Process("Strategy: Whitelist Mode")
            
            # Orchestrator delegates to strategies
            SpileTapper >> AutoStrategy
            SpileTapper >> WhitelistStrategy

        # Factory Pattern
        with Cluster("Factory Pattern: Resources"):
            NlbFactory = Process("NlbFactory [Target Mgmt]")
            TargetFactory = Process("NlbTargetFactory")
            
            # Client drives factories
            Ec2Client >> NlbFactory
            Ec2Client >> TargetFactory

        # Domain Logic
        with Cluster("Session & Filter Logic"):
            Spile = Process("Spile [Session Driver]")
            SapFilter = Process("SapFilter [Traffic Filter]")
            TagConfig = Process("TagConfig [State Parser]")
            
            # Strategies drive Session Driver
            AutoStrategy >> Spile
            WhitelistStrategy >> Spile
            
            # Session Driver applies filters
            Spile >> SapFilter
            
            # Tag Config drives logic
            TagConfig >> AutoStrategy
            TagConfig >> WhitelistStrategy
            TagConfig >> NlbFactory

        # Utilities
        AwsTag = Process("AwsTag [Serializer]")
        Constants = Process("Constants [Vendor ID]")
        
        Constants >> AwsTag
        AwsTag >> TagConfig
        Constants >> Spile

    # --- AWS Infrastructure Environment ---
    with Cluster("AWS Cloud Environment"):
        # Network Structure
        Vpc = VPC("Target VPC")
        Subnet = VPC("Target Subnet [Private]")
        
        # Target Resource
        TargetNLB = NLB("Target Network Load Balancer")
        
        # Instances
        NitroInstance = EC2("Nitro EC2 Instance")
        BlacklistedInstance = EC2("Nitro EC2 [Blacklisted]")
        
        # AWS Managed Services
        with Cluster("AWS Managed Services"):
            AWSIAM = IAM("AWS IAM [Permissions]")
            CloudWatchLogs = CloudWatch("CloudWatch Logs")

    # --- State Management & Data ---
    with Cluster("State Management & Data"):
        AwsTags = External("AWS Tags [Source of Truth]")
        RegionCache = External("Region Cache [In-Memory]")
        S3History = S3("S3 [Session History]")

    # --- Control Flow & Dynamics ---
    with Cluster("Control Flow & Lifecycle"):
        StartNode = Start("Start Workflow")
        StopNode = Stop("Lifecycle Complete")
        
        DecisionCheck = Decision("State Drift Detected?")
        
        # Vendor Tagging Strategy
        VendorTagging = Process("Vendor Tagging [Vectra:...]")
        Spile >> VendorTagging
        VendorTagging >> AwsTags

    # --- Connections & Flows ---
    
    # Entry Flow
    Operator >> TapCLI
    ConfigCLI >> TagConfig
    StartNode >> TapCLI

    # Application Logic Flow
    TapCLI >> SpileTapper
    SpileTapper >> Spile
    Spile >> DecisionCheck
    
    # Drift Correction Loop
    DecisionCheck"Yes" >> Spile
    DecisionCheck"No" >> StopNode

    # Infrastructure Interactions
    Spile >> NitroInstance
    NlbFactory >> TargetNLB
    Spile >> BlacklistedInstance[:1]  # Connect but logic filters (visualized via separate strategy node)

    # Data & State Flow
    AwsTags >> TagConfig
    Ec2Client >> RegionCache
    Spile >> S3History
    Spile >> CloudWatchLogs
    Spile >> AWSIAM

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
    Spile.color("lightorange")
    AutoStrategy.color("lightcoral")
    WhitelistStrategy.color("lightcoral")