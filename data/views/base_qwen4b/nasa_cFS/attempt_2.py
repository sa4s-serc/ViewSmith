from diagrams import Cloud, Box, Server, Terminal, Shape, Text
from diagrams.aws.general import Client
from diagrams.onprem.vcs import Github
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import C
from diagrams.programming.framework import Cmake
from diagrams.generic.os import Linux
from diagrams.generic.virtualization import Qemu

# Define the core components
cfs_repo = Box("cFS Bundle (Git Submodules)", fill="#0078d7", color="white")
cfe = Server("cFE (Core Flight Executive)", fill="#0078d7", color="white")
osal = Server("OSAL (OS Abstraction Layer)", fill="#0078d7", color="white")
psp = Server("PSP (Platform Support Package)", fill="#0078d7", color="white")
ground_system = Server("Ground Station (Python)", fill="#0078d7", color="white")
lab_apps = Box("Lab Apps", fill="#0078d7", color="white")
tools = Box("Tools", fill="#0078d7", color="white")
build_pipeline = Box("CI/CD Pipeline", fill="#0078d7", color="white")
native_host = Cloud("Linux Host", fill="#f5f5f5")
rtems_emulator = Cloud("RTEMS Emulator (QEMU)", fill="#f5f5f5")
git_hub = Github("GitHub Repository")

# Draw the main repository structure (Submodule Aggregation)
git_hub >> cfs_repo
cfs_repo >> cfe
cfs_repo >> osal
cfs_repo >> psp
cfs_repo >> lab_apps
cfs_repo >> tools

# Draw dependencies and interactions within the bundle
cfe >> osal
psp >> osal
cfe >> ground_system
ground_system >> cfe
lab_apps >> cfe
tools >> cfe

# Show CI/CD Pipeline orchestrating the build
build_pipeline >> cfs_repo
build_pipeline >> native_host
build_pipeline >> rtems_emulator
build_pipeline >> git_hub

# Show Platform Support Package bridging to targets
psp >> native_host
psp >> rtems_emulator

# Show external client interacting with Ground System
client = Client("Ground Operator")
client >> ground_system

# Add Nginx for ground system interface
nginx = Server("Nginx Proxy", fill="#f5f5f5", color="black")
client >> nginx
nginx >> ground_system

# Add CI/CD specific tools to the pipeline box
build_pipeline.add("GitHub Actions")
build_pipeline.add("MISRA C")
build_pipeline.add("Cppcheck")

# Define the diagram
diagram = Cloud("NASA Core Flight System (cFS) Architecture", fill="#f0f0f0")

# Add nodes to diagram
diagram += cfs_repo
diagram += cfe
diagram += osal
diagram += psp
diagram += ground_system
diagram += lab_apps
diagram += tools
diagram += build_pipeline
diagram += native_host
diagram += rtems_emulator
diagram += git_hub
diagram += client
diagram += nginx

# Draw the diagram
diagram.draw("./cfs_architecture.svg")