from diagrams import Diagram, Node, Edge, Group
from diagrams.aws.compute import EC2, EC2Instance, EC2ContainerRegistry, EC2SpotInstance, EC2ImageBuilder
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, KMS, SecretsManager
from diagrams.aws.storage import S3, S3Glacier, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows

with Diagram("cFS Architecture", show=False) as cfs:
    cfs.attr(label="NASA Core Flight System (cFS) Architecture", style="rounded")

    # Core Framework
    cfe = Node("cFE (Core Flight Executable)", fillcolor="#1f77b4", fontsize="14")
    osal = Node("OSAL (Operating System Abstraction Layer)", fillcolor="#ff7f0e", fontsize="14")
    psp = Node("PSP (Platform Support Package)", fillcolor="#2ca02c", fontsize="14")

    # Submodules
    apps = Group("Apps", fillcolor="#aec7e8", strokecolor="#1f77b4", fontsize="13")
    libs = Group("Libs", fillcolor="#98df8a", strokecolor="#1f77b4", fontsize="13")
    tools = Group("Tools", fillcolor="#d53e4f", strokecolor="#1f77b4", fontsize="13")

    # Submodules details
    ci_lab = Node("ci_lab", fillcolor="#c5d5e0", fontsize="11")
    sample_app = Node("sample_app", fillcolor="#c5d5e0", fontsize="11")
    sch_lab = Node("sch_lab", fillcolor="#c5d5e0", fontsize="11")
    to_lab = Node("to_lab", fillcolor="#c5d5e0", fontsize="11")
    sample_lib = Node("sample_lib", fillcolor="#c5d5e0", fontsize="11")
    elf2cfetbl = Node("elf2cfetbl", fillcolor="#c5d5e0", fontsize="11")
    tblCRCTool = Node("tblCRCTool", fillcolor="#c5d5e0", fontsize="11")
    cFS_GroundSystem = Node("cFS-GroundSystem", fillcolor="#c5d5e0", fontsize="11")

    # Build System
    cmake = Node("CMake Build System", fillcolor="#d62758", fontsize="13")
    targets_cmake = Node("targets.cmake", fillcolor="#d62758", fontsize="13")
    test_infra = Node("Test Infrastructure", fillcolor="#9467bd", fontsize="13")
    rtems = Node("RTEMS (Bare-metal Simulation)", fillcolor="#9467bd", fontsize="13")

    # CI/CD Pipeline
    github_actions = Node("GitHub Actions CI/CD", fillcolor="#e377c2", fontsize="13")
    codeql = Node("CodeQL Static Analysis", fillcolor="#e377c2", fontsize="13")
    cppcheck = Node("Cppcheck Static Checks", fillcolor="#e377c2", fontsize="13")
    clang_format = Node("Clang Format", fillcolor="#e377c2", fontsize="13")
    lcov_ctest = Node("lcov / ctest / Coverage", fillcolor="#e377c2", fontsize="13")

    # Ground System
    ground_system = Node("cFS-Ground System", fillcolor="#8c564b", fontsize="13")
    command_line = Node("CLI Interfaces (Command-line)", fillcolor="#8c564b", fontsize="13")
    telemetry = Node("Telemetry Interfaces", fillcolor="#8c564b", fontsize="13")

    # Design Patterns
    modular_monolith = Node("Modular Monolith", fillcolor="#17becf", fontsize="13")
    c_cpp_cmake = Node("C/C++ + CMake", fillcolor="#17becf", fontsize="13")
    ci_cd_pipeline = Node("CI/CD Pipeline", fillcolor="#17becf", fontsize="13")
    extensible = Node("Extensible Framework", fillcolor="#17becf", fontsize="13")

    # Security & Non-Functional
    security_policy = Node("Security Policy", fillcolor="#bcbd22", fontsize="13")
    codeql_security = Node("CodeQL (Vulnerability Detection)", fillcolor="#bcbd22", fontsize="13")
    fuzz_testing = Node("Fuzz Testing", fillcolor="#bcbd22", fontsize="13")
    scalable_fault_tolerant = Node("Scalability & Fault Tolerance", fillcolor="#bcbd22", fontsize="13")
    documentation = Node("Documentation (GitHub Pages)", fillcolor="#bcbd22", fontsize="13")

    # Connections
    cfe >> osal >> psp
    cfe >> apps
    cfe >> libs
    cfe >> tools
    apps >> ci_lab
    apps >> sample_app
    apps >> sch_lab
    apps >> to_lab
    libs >> sample_lib
    tools >> elf2cfetbl
    tools >> tblCRCTool
    tools >> cFS_GroundSystem
    cmake >> targets_cmake
    test_infra >> rtems
    test_infra >> cmake
    github_actions >> test_infra
    github_actions >> cFS_GroundSystem
    codeql >> security_policy
    cppcheck >> security_policy
    clang_format >> security_policy
    lcov_ctest >> security_policy
    ground_system >> command_line
    ground_system >> telemetry
    ground_system >> cFS_GroundSystem
    security_policy >> cFS_GroundSystem
    security_policy >> cfe
    security_policy >> osal
    security_policy >> psp
    security_policy >> tools
    security_policy >> github_actions

    # Visual grouping
    cfe << "Framework" >> osal
    cfe << "Framework" >> psp
    apps << "Applications" >> cFS_GroundSystem
    tools << "Build & Tools" >> cmake
    tools << "Build & Tools" >> test_infra
    tools << "Build & Tools" >> github_actions
    tools << "Build & Tools" >> security_policy
    cFS_GroundSystem << "Ground System" >> command_line
    cFS_GroundSystem << "Ground System" >> telemetry
    cFS_GroundSystem << "Ground System" >> cFS_GroundSystem

    # Additional nodes for relationships
    cFS_GroundSystem << "Ground System" >> ground_system
    cFS_GroundSystem << "Ground System" >> cFS_GroundSystem
    cFS_GroundSystem << "Ground System" >> ground_system

    # Security connections
    security_policy << "Security" >> security_policy
    security_policy << "Security" >> codeql
    security_policy << "Security" >> fuzz_testing
    security_policy << "Security" >> documentation
    security_policy << "Security" >> cFS_GroundSystem

    # External dependencies
    github_actions >> ground_system
    github_actions >> cFS_GroundSystem
    codeql >> cFS_GroundSystem
    cppcheck >> cFS_GroundSystem
    clang_format >> cFS_GroundSystem
    lcov_ctest >> cFS_GroundSystem

    # Documentation
    documentation >> cFS_GroundSystem
    documentation >> cFS_GroundSystem