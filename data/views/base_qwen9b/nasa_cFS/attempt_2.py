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
from diagrams.generic.os import Linux
from diagrams.generic.virtualization import Docker

with Diagram("NASA Core Flight System (cFS) Bundler Architecture", show=False):
    # Define Styles for Visual Distinction
    style_bundle = {"fillcolor": "lightblue", "strokecolor": "blue", "penwidth": "2"}
    style_framework = {"fillcolor": "lightgreen", "strokecolor": "green", "penwidth": "2"}
    style_app = {"fillcolor": "lightyellow", "strokecolor": "orange", "penwidth": "1"}
    style_tool = {"fillcolor": "lightgray", "strokecolor": "black", "penwidth": "1", "shape": "hexagon"}
    style_qa = {"fillcolor": "pink", "strokecolor": "red", "penwidth": "1"}
    style_config = {"fillcolor": "white", "strokecolor": "black", "penwidth": "2", "shape": "document"}

    with Cluster("Development & Build Environment (Host)", style=style_bundle):
        DevHost = Generic("Developer Workstation", shape="cylinder")
        CI_Pipeline = GithubActions("CI/CD Pipeline", shape="cylinder")
        QEMU_Emulator = Docker("QEMU Containerized Emulator (RTEMS/Linux)", shape="container")
        
        DevHost >> CloudFormation("Build Orchestration (CMake/Make)")
        CI_Pipeline >> DevHost
        DevHost >> QEMU_Emulator

    with Cluster("Core Framework (Submodules)", style=style_bundle):
        CFE = Kubernetes("cFE (Core Flight Executable)", shape="cylinder")
        OSAL = Kubernetes("OSAL (Operating System Abstraction Layer)", shape="cylinder")
        PSP = Kubernetes("PSP (Platform Support Package)", shape="cylinder")
        
        CFE << OSAL
        CFE << PSP
        CFE >> CloudFormation

    with Cluster("Mission Critical Applications & Lab Examples", style=style_bundle):
        SampleApp = Generic("Sample Application (Lab)", shape="cylinder")
        HK = Generic("HouseKeeping (HK)", shape="cylinder")
        FM = Generic("File Manager (FM)", shape="cylinder")
        DS = Generic("Data Storage (DS)", shape="cylinder")
        
        SampleApp >> CloudFormation
        HK >> CloudFormation
        FM >> CloudFormation
        DS >> CloudFormation

    with Cluster("Tools & Utilities", style=style_bundle):
        GroundSys = Generic("cFS-GroundSystem (GUI)", shape="cylinder")
        Elf2Cfetbl = Generic("elf2cfetbl (Table Gen)", shape="cylinder")
        TblCRCTool = Generic("tblCRCTool (Checksums)", shape="cylinder")
        
        GroundSys >> SampleApp
        Elf2Cfetbl >> CFE
        TblCRCTool >> CFE

    with Cluster("Quality Assurance & Continuous Integration", style=style_bundle):
        StaticAnalysis = Generic("Static Analysis (Cppcheck/CodeQL/MISRA)", shape="cylinder")
        ClangFormat = Generic("Clang Format Linting", shape="cylinder")
        Coverage = Generic("Code Coverage (lcov)", shape="cylinder")
        
        CI_Pipeline >> StaticAnalysis
        CI_Pipeline >> ClangFormat
        CI_Pipeline >> Coverage
        
        StaticAnalysis >> CFE
        ClangFormat >> CFE
        Coverage >> CFE

    with Cluster("Configuration & Governance", style=style_bundle):
        GitModules = Generic(".gitmodules (Submodule Config)", shape="document")
        CMakeLists = Generic("CMakeLists.txt", shape="document")
        SampleDefs = Generic("sample_defs (Config-as-Code)", shape="document")
        CLA = Generic("Contributor License Agreement", shape="document")
        
        GitModules >> CFE
        GitModules >> OSAL
        GitModules >> PSP
        GitModules >> SampleApp
        
        CMakeLists >> CloudFormation
        SampleDefs >> CFE
        
        DevHost >> CLA

    # Connect Submodules to Framework (Dependencies)
    CFE << OSAL
    CFE << PSP
    OSAL << PSP

    # Connect Tools to Framework
    Elf2Cfetbl >> CFE
    TblCRCTool >> CFE

    # Connect Ground System to Apps
    GroundSys >> HK
    GroundSys >> FM
    GroundSys >> DS

    # Connect CI to Emulator for Target Builds
    QEMU_Emulator >> CFE
    QEMU_Emulator >> OSAL
    QEMU_Emulator >> PSP

    # Connect Static Analysis to Framework
    StaticAnalysis >> OSAL
    StaticAnalysis >> PSP

    # Link CI to Pipeline Execution
    CI_Pipeline >> QEMU_Emulator
    CI_Pipeline >> StaticAnalysis
    CI_Pipeline >> ClangFormat
    CI_Pipeline >> Coverage