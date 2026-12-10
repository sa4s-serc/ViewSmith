from diagrams import Cloud, Box, Server, Terminal, Shape, Text, Subdir
from diagrams.onprem.vcs import Github
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import C
from diagrams.programming.framework import Cmake
from diagrams.generic.os import Linux
from diagrams.generic.virtualization import Qemu
from diagrams.programming.framework import Makefile
from diagrams.gis.server import Geoserver
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Process
from diagrams.onprem.monitoring import Datadog
from diagrams.generic.container import Docker
from diagrams.onprem.iac import Terraform

# Define the repository and submodule structure
cfs_repo = Box("cFS Meta-Repository (.gitmodules)", fill="#0078d7", color="white")
cfe = Server("cFE (Core Flight Executive)", fill="#0078d7", color="white")
osal = Server("OSAL (OS Abstraction Layer)", fill="#0078d7", color="white")
psp = Server("PSP (Platform Support Package)", fill="#0078d7", color="white")
lab_apps = Box("Lab Apps & Ground System", fill="#0078d7", color="white")
tools = Box("Development Tools", fill="#0078d7", color="white")

# Define the abstraction layers
psp_layer = Box("PSP Layer (Hardware)", fill="#e6e6e6", color="black")
osal_layer = Box("OSAL Layer (OS Agnostic)", fill="#e6e6e6", color="black")
cfe_layer = Box("cFE Layer (Application)", fill="#e6e6e6", color="black")

# Define runtimes
linux_host = Cloud("Linux Host (Native)", fill="#f5f5f5")
rtems_emulator = Cloud("RTEMS Emulator (QEMU)", fill="#f5f5f5")
spacecraft = Cloud("Spacecraft Hardware", fill="#f5f5f5")

# Define CI/CD components
github = Github("GitHub Repository")
github_actions = GithubActions("GitHub Actions Pipeline")
cppcheck = Shape("Cppcheck (MISRA C)", label="Static Analysis", fill="#ffeb3b", color="#000000")
codeql = Shape("CodeQL", label="Vulnerability Scan", fill="#ffeb3b", color="#000000")

# Define user/client
ground_operator = Terminal("Ground Operator")
ground_system_tool = Server("cFS Ground System Tool", fill="#0078d7", color="white")
client = Terminal("Mission Engineer")

# Define build and config tools
cmake = Server("CMake Config", fill="#f5f5f5", color="black")

# Define relationships (Git Submodules)
github >> cfs_repo
cfs_repo >> cfe
cfs_repo >> osal
cfs_repo >> psp
cfs_repo >> lab_apps
cfs_repo >> tools

# Define Layer Abstraction
psp >> osal_layer
osal >> cfe_layer
psp >> linux_host
psp >> rtems_emulator
psp >> spacecraft
osal >> linux_host
osal >> rtems_emulator
osal >> spacecraft
cfe >> linux_host
cfe >> rtems_emulator
cfe >> spacecraft

# Define CI/CD Interactions
github_actions >> cfs_repo
github_actions >> github
github_actions >> cppcheck
github_actions >> codeql
github_actions >> cmake

# Define User Interactions
client >> ground_system_tool
ground_system_tool >> cfe
ground_operator >> ground_system_tool

# Add labels and metadata
lab_apps.add("SampleApp", "SchedulerLab")
tools.add("elf2cfetbl", "tblCRCTool")
github_actions.add("build-cfs.yml", "build-cfs-rtems5.yml")

# Create the main diagram
diagram = Box("NASA Core Flight System (cFS) Architecture", fill="#ffffff")

# Add main nodes
diagram += cfs_repo
diagram += cfe
diagram += osal
diagram += psp
diagram += lab_apps
diagram += tools
diagram += cfs_repo
diagram += github
diagram += github_actions
diagram += cppcheck
diagram += codeql
diagram += cmake
diagram += linux_host
diagram += rtems_emulator
diagram += spacecraft
diagram += ground_system_tool
diagram += client
diagram += ground_operator

# Add Layer Boxes
diagram += osal_layer
diagram += cfe_layer
diagram += psp_layer

# Draw Git Submodule connections
github >> cfs_repo
cfs_repo >> cfe
cfs_repo >> osal
cfs_repo >> psp
cfs_repo >> lab_apps
cfs_repo >> tools

# Draw CI/CD Pipeline
github >> github_actions
github_actions >> cfs_repo
github_actions >> cppcheck
github_actions >> codeql
github_actions >> cmake

# Draw Platform Abstraction
psp >> osal_layer
osal >> cfe_layer
psp >> linux_host
psp >> rtems_emulator
psp >> spacecraft
osal >> linux_host
osal >> rtems_emulator
osal >> spacecraft
cfe >> linux_host
cfe >> rtems_emulator
cfe >> spacecraft

# Draw Ground System
client >> ground_system_tool
ground_system_tool >> cfe

# Draw Ground System Tool
ground_system_tool >> psp

# Draw Build System
cmake >> cfe
cmake >> osal
cmake >> psp

# Draw Analysis Tools
cppcheck >> cfe
codeql >> cfe

# Add text annotations for safety and portability
safety_note = Text("MISRA C & Safety First", fill="#ffffff", color="black")
portability_note = Text("Platform Agnostic", fill="#ffffff", color="black")

diagram.add(safety_note, loc="bottom center")
diagram.add(portability_note, loc="top center")

# Save the diagram
diagram.draw("./cfs_architecture_view.svg", "png")