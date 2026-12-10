from diagrams import Diagram, Cluster
from diagrams.onprem.container import Docker
from diagrams.onprem.iac import Terraform
from diagrams.aws.security import IAM
from diagrams.generic import Generic
from diagrams.generic.os import Linux
from diagrams.programming.language import Cpp
from diagrams.k8s.compute import Pod
from diagrams.k8s.controlplane import ClusterNode
from diagrams.programming.flowchart import StartEnd, Process, Decision, InputOutput

with Diagram("NASA Core Flight System (cFS) Bundler Architecture", show=False, direction="TB", ranking="uniform"):
    
    # Define Styles for Visual Distinction
    style_bundle = {"fillcolor": "#f0f8ff", "strokecolor": "#4682b4", "penwidth": "2", "fontname": "Helvetica", "fontsize": "14"}
    style_framework = {"fillcolor": "#e6ffed", "strokecolor": "#228b22", "penwidth": "3", "fontname": "Helvetica", "fontsize": "14"}
    style_app = {"fillcolor": "#fffacd", "strokecolor": "#daa520", "penwidth": "2", "fontname": "Helvetica", "fontsize": "14"}
    style_tool = {"fillcolor": "#e0e0e0", "strokecolor": "black", "penwidth": "2", "shape": "hexagon", "fontname": "Helvetica", "fontsize": "12"}
    style_qa = {"fillcolor": "#ffe4e1", "strokecolor": "#dc143c", "penwidth": "2", "fontname": "Helvetica", "fontsize": "12"}
    style_config = {"fillcolor": "#fafafa", "strokecolor": "#333333", "penwidth": "2", "shape": "document", "fontname": "Helvetica", "fontsize": "12"}
    style_ci = {"fillcolor": "#e6e6fa", "strokecolor": "#9370db", "penwidth": "3", "fontname": "Helvetica", "fontsize": "14"}

    # --- Top Layer: Development & Build Environment (Host) ---
    with Cluster("Host Build Environment (x86/Linux)", style=style_bundle):
        DevHost = Generic("Developer Workstation", **style_bundle)
        CI_Pipeline = Generic("GitHub Actions CI/CD", **style_ci)
        QEMU_Emulator = Docker("QEMU Containerized Emulator", **style_bundle)
        BuildOrchestrator = Generic("Build System (CMake/Make)", **style_bundle)
        
        DevHost >> BuildOrchestrator
        BuildOrchestrator >> QEMU_Emulator
        QEMU_Emulator >> DevHost
        CI_Pipeline >> DevHost
        CI_Pipeline >> QEMU_Emulator
        
        # QA Gates
        StaticAnalysis = Generic("Static Analysis (Cppcheck/CodeQL)", **style_qa)
        ClangFormat = Generic("Clang Format Linting", **style_qa)
        Coverage = Generic("Code Coverage (lcov)", **style_qa)
        
        CI_Pipeline >> StaticAnalysis
        CI_Pipeline >> ClangFormat
        CI_Pipeline >> Coverage
        StaticAnalysis >> DevHost
        ClangFormat >> DevHost
        Coverage >> DevHost

    # --- Middle Layer: Core Framework (Submodules) ---
    with Cluster("Core Framework (Submodules)", style=style_bundle):
        CFE = Pod("cFE (Core Flight Executable)", **style_framework)
        OSAL = Pod("OSAL (Operating System Abstraction Layer)", **style_framework)
        PSP = Pod("PSP (Platform Support Package)", **style_framework)
        
        # Dependencies: PSP provides hardware access to OSAL, OSAL provides API to cFE
        PSP >> OSAL
        OSAL >> CFE
        PSP >> CFE

    # --- Middle Layer: Applications & Tools ---
    with Cluster("Applications & Lab Examples", style=style_bundle):
        SampleApp = Pod("Sample Application (Lab)", **style_app)
        HK = Pod("HouseKeeping (HK)", **style_app)
        FM = Pod("File Manager (FM)", **style_app)
        DS = Pod("Data Storage (DS)", **style_app)
        
        # Lab apps are built against the framework
        SampleApp >> CFE
        HK >> CFE
        FM >> CFE
        DS >> CFE
        
        # Ground System Tool
        GroundSys = Generic("cFS-GroundSystem (GUI)", **style_tool)
        GroundSys >> HK
        GroundSys >> FM
        GroundSys >> DS

    # --- Lower Layer: Configuration & Governance ---
    with Cluster("Configuration & Governance", style=style_bundle):
        GitModules = Generic(".gitmodules (Submodule Config)", **style_config)
        CMakeLists = Generic("CMakeLists.txt (Build Config)", **style_config)
        SampleDefs = Generic("sample_defs (Config-as-Code)", **style_config)
        CLA = Generic("Contributor License Agreement (CLA)", **style_config)
        
        # Git Submodules link the frameworks
        GitModules >> CFE
        GitModules >> OSAL
        GitModules >> PSP
        GitModules >> SampleApp
        GitModules >> SampleDef
        
        # Build orchestration
        CMakeLists >> BuildOrchestrator
        SampleDefs >> CFE
        
        # Governance
        DevHost >> CLA

    # --- Cross-Cutting Concerns: CI Integration ---
    with Cluster("Continuous Integration & Verification", style=style_bundle):
        BuildTarget = Generic("Target Build (RTEMS/Linux)", **style_ci)
        StaticAnalysis >> CFE
        ClangFormat >> CFE
        Coverage >> CFE
        
        # CI runs builds in QEMU
        CI_Pipeline >> BuildTarget
        BuildTarget >> QEMU_Emulator
        QEMU_Emulator >> CFE
        QEMU_Emulator >> OSAL
        QEMU_Emulator >> PSP

    # --- Styling for Diagram ---
    CFE.shape = "cylinder"
    OSAL.shape = "cylinder"
    PSP.shape = "cylinder"
    SampleApp.shape = "cylinder"
    HK.shape = "cylinder"
    FM.shape = "cylinder"
    DS.shape = "cylinder"
    GroundSys.shape = "hexagon"
    
    # Color Mapping for Nodes
    CFE.fillcolor = "#e6ffed"
    OSAL.fillcolor = "#e6ffed"
    PSP.fillcolor = "#e6ffed"
    SampleApp.fillcolor = "#fffacd"
    HK.fillcolor = "#fffacd"
    FM.fillcolor = "#fffacd"
    DS.fillcolor = "#fffacd"
    GroundSys.fillcolor = "#e0e0e0"
    StaticAnalysis.fillcolor = "#ffe4e1"
    ClangFormat.fillcolor = "#ffe4e1"
    Coverage.fillcolor = "#ffe4e1"
    GitModules.fillcolor = "#fafafa"
    CMakeLists.fillcolor = "#fafafa"
    SampleDefs.fillcolor = "#fafafa"

    # Explicit connections for clarity
    PSP >> OSAL
    OSAL >> CFE
    PSP >> CFE
    
    SampleApp >> CFE
    HK >> CFE
    FM >> CFE
    DS >> CFE
    
    GroundSys >> HK
    GroundSys >> FM
    GroundSys >> DS
    
    StaticAnalysis >> CFE
    ClangFormat >> CFE
    Coverage >> CFE
    
    GitModules >> CFE
    GitModules >> OSAL
    GitModules >> PSP
    
    CI_Pipeline >> StaticAnalysis
    CI_Pipeline >> ClangFormat
    CI_Pipeline >> Coverage

    # Add Legend
    with Cluster("Legend", style=style_bundle):
        Generic("Component").fillcolor = "#f0f8ff"
        Pod("Framework").fillcolor = "#e6ffed"
        Generic("App").fillcolor = "#fffacd"
        Generic("Tool").fillcolor = "#e0e0e0"
        Generic("QA").fillcolor = "#ffe4e1"
        Generic("Config").fillcolor = "#fafafa"
        Generic("CI").fillcolor = "#e6e6fa"