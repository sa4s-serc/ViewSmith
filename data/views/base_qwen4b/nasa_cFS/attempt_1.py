from diagrams import CL, Cloud, Box, Database, Server, Terminal, Shape
from diagrams.aws.general import Client
from diagrams.onprem.vcs import Github
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import C
from diagrams.programming.framework import Cmake
from diagrams.generic.os import Linux
from diagrams.generic.virtualization import Qemu
from diagrams.onprem.network import Nginx

# Define the core components
cfs_repo = Box("cFS Repository", fill="#0078d7", color="white")
cfe = Server("cFE (Core Flight Executive)", fill="#0078d7", color="white")
osal = Server("OSAL (Operating System Abstraction Layer)", fill="#0078d7", color="white")
psp = Server("PSP (Platform Support Package)", fill="#0078d7", color="white")
ground_system = Server("Ground Station (Python)", fill="#0078d7", color="white")
lab_apps = Box("Lab Apps", fill="#0078d7", color="white")
tools = Box("Tools", fill="#0078d7", color="white")
build_pipeline = Box("CI/CD Pipeline (GitHub Actions)", fill="#0078d7", color="white")
native_host = Cloud("Linux Host", fill="#f5f5f5")
rtems_emulator = Cloud("RTEMS Emulator (QEMU)", fill="#f5f5f5")

# Draw the main repository structure
cfs_repo >> cfe
cfs_repo >> osal
cfs_repo >> psp
cfs_repo >> lab_apps
cfs_repo >> tools

# Draw dependencies and interactions
cfe >> osal
psp >> osal
cfe >> ground_system
ground_system >> cfe

# Show Lab Apps within cFS
lab_apps >> cfe
tools >> cfe

# Show CI/CD Pipeline
build_pipeline >> cfs_repo
build_pipeline >> native_host
build_pipeline >> rtems_emulator

# Show Platform Support Package
psp >> native_host
psp >> rtems_emulator

# Add external client
client = Client("Ground Operator")
client >> ground_system

# Add Nginx for ground system interface
nginx = Nginx("Nginx Proxy")
nginx >> ground_system

# Draw the diagram
diagram = CL("NASA Core Flight System (cFS) Architecture")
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
diagram += client
diagram += nginx

# Add labels for clarity
diagram += "Main Bundle"
diagram += "Core Subsystems"
diagram += "Platform Abstraction"
diagram += "Verification & Testing"
diagram += "Development Environment"
diagram += "Real-time Emulation"

# Output the diagram
diagram.draw("./cfs_architecture.svg")