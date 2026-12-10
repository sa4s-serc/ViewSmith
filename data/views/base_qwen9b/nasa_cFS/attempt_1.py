from diagrams import Diagram, Cluster
from diagrams.onprem.container import Kubernetes
from diagrams.onprem.database import Postgresql
from diagrams.aws.security import IAM
from diagrams.aws.management import CloudFormation
from diagrams.programming.framework import Python
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.iac import Terraform
from diagrams.onprem.network import Firewall
from diagrams.generic import Generic

with Diagram("NASA Core Flight System (cFS) Bundler Architecture", show=False):
    with Cluster("Development & Build Environment"):
        DevHost = Generic("Developer Workstation", shape="cylinder")
        CI_Pipeline = GithubActions("CI/CD Pipeline", shape="cylinder")
        QEMU_Emulator = Generic("QEMU Containerized Emulator (RTEMS/Linux)", shape="cylinder")
        
        DevHost >> CloudFormation("Build Orchestration (CMake/Make)")
        CI_Pipeline >> DevHost
        DevHost >> QEMU_Emulator
    
    with Cluster("Core Framework (Submodules)"):
        CFE = Kubernetes("cFE (Core Flight Executable)", shape="cylinder")
        OSAL = Kubernetes("OSAL (Operating System Abstraction Layer)", shape="cylinder")
        PSP = Kubernetes("PSP (Platform Support Package)", shape="cylinder")
        
        CFE << OSAL
        CFE << PSP
        CFE >> CloudFormation
    
    with Cluster("Mission Critical Applications"):
        SampleApp = Generic("Sample Application (Lab)", shape="cylinder")
        HK = Generic("HouseKeeping (HK)", shape="cylinder")
        FM = Generic("File Manager (FM)", shape="cylinder")
        DS = Generic("Data Storage (DS)", shape="cylinder")
        
        SampleApp >> CloudFormation
        HK >> CloudFormation
        FM >> CloudFormation
        DS >> CloudFormation
    
    with Cluster("Tools & Utilities"):
        GroundSys = Generic("cFS-GroundSystem (GUI)", shape="cylinder")
        Elf2Cfetbl = Generic("elf2cfetbl (Table Gen)", shape="cylinder")
        TblCRCTool = Generic("tblCRCTool (Checksums)", shape="cylinder")
        
        GroundSys >> SampleApp
        Elf2Cfetbl >> CFE
        TblCRCTool >> CFE
    
    with Cluster("Quality Assurance & Security"):
        StaticAnalysis = Generic("Static Analysis (Cppcheck/CodeQL/MISRA)", shape="cylinder")
        ClangFormat = Generic("Clang Format Linting", shape="cylinder")
        Coverage = Generic("Code Coverage (lcov)", shape="cylinder")
        
        CI_Pipeline >> StaticAnalysis
        CI_Pipeline >> ClangFormat
        CI_Pipeline >> Coverage
        
        StaticAnalysis >> CFE
        ClangFormat >> CFE
    
    with Cluster("Configuration & Governance"):
        GitModules = Generic(".gitmodules (Submodule Config)", shape="file")
        CMakeLists = Generic("CMakeLists.txt", shape="file")
        SampleDefs = Generic("sample_defs (Config-as-Code)", shape="file")
        CLA = Generic("Contributor License Agreement", shape="file")
        
        GitModules >> CFE
        GitModules >> OSAL
        GitModules >> PSP
        GitModules >> SampleApp
        
        CMakeLists >> CloudFormation
        SampleDefs >> CFE
        
        DevHost >> CLA

    # Connect Submodules to Framework
    CFE >> CFE
    OSAL >> OSAL
    PSP >> PSP
    
    # Connect Tools to Framework
    Elf2Cfetbl >> CFE
    TblCRCTool >> CFE
    
    # Connect Ground System to Apps
    GroundSys >> HK
    GroundSys >> FM
    GroundSys >> DS
    
    # Connect CI to Emulator
    QEMU_Emulator >> CFE
    QEMU_Emulator >> OSAL
    QEMU_Emulator >> PSP
    
    # Connect Static Analysis to Framework
    StaticAnalysis >> OSAL
    StaticAnalysis >> PSP