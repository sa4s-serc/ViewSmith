from diagrams import CL, Cloud, Box, Edge, Shape
from diagrams.aws.iot import IotCore, IotDeviceGateway
from diagrams.aws.iot import IotShadow, IotTopic
from diagrams.azure.iot import IotHub, IotCentralApplications
from diagrams.programming import Python
from diagrams.aws.security import IAM
from diagrams.onprem.vcs import Github
from diagrams.onprem.network import Nginx
from diagrams.onprem.container import Docker
from diagrams.programming.flowchart import StartEnd, Decision, Parallel
from diagrams.aws.general import Internet

# Define nodes based on the NodleCode_n1 architecture
# Hardware Layer
mcu = Box("DA14531 SoC", fill="#008080", style="filled")
external_flash = Box("SPI Flash (MX25R2035F)", fill="#FFFF99", style="filled")
panelized_pcb = Box("Panelized PCB (2333.Panel.Nodle.SL)", fill="#808080", style="filled")

# Software/Firmware Layer
firmware = Box("Embedded Firmware", fill="#FFA500", style="filled")
glt_interface = Box("GTL Interface", fill="#FFFF00", style="filled")

# Host & Cloud Layer
host_processor = Box("External Host Processor", fill="#FF00FF", style="filled")
python_script = Box("Python Scripts (getBeaconInformation.py)", fill="#0000FF", style="filled")
nodle_cloud = Shape("Cloud", fill="#E6F2FF", style="filled", label="Nodle Cloud APIs")
cloud_storage = Shape("Database", fill="#E6F2FF", style="filled", label="Cloud Data/Telemetry")

# Development/Manufacturing Layer
keil_env = Box("Keil uVision (MDK-ARM)", fill="#333333", style="filled")
codebase = Box("NodleCode_n1 Repository", fill="#CCCCCC", style="filled")
gerber_files = Box("Gerber/NC Drill Files", fill="#D2691E", style="filled")
git_repo = Box("GitHub/GitLab", fill="#FFFFFF", style="filled")

# Connections and Edges
internet = Internet()

# Hardware-Specific Connections
mcu.connect_to(external_flash)
mcu.connect_to(panelized_pcb)

# Software Layer Architecture
firmware.connect_to(glt_interface)
glt_interface.connect_to(host_processor)

# Host & Cloud Interaction
host_processor.connect_to(python_script)
python_script.connect_to(nodle_cloud)
nodle_cloud.connect_to(cloud_storage)

# Development & Tooling
keil_env.connect_to(firmware)
keil_env.connect_to(github_repo = Github())
codebase.connect_to(gerber_files)
codebase.connect_to(keil_env)

# Infrastructure & Security
host_processor.connect_to(iam = IAM())
iam.connect_to(nodle_cloud)

# Manufacturing Pipeline
codebase.connect_to(gerber_files)
gerber_files.connect_to(cloud_storage)

# Main Flow Diagram Structure
main_diagram = CL("NodleCode_n1 Architecture")

# Add nodes
main_diagram += mcu
main_diagram += external_flash
main_diagram += panelized_pcb
main_diagram += firmware
main_diagram += glt_interface
main_diagram += host_processor
main_diagram += python_script
main_diagram += nodle_cloud
main_diagram += cloud_storage
main_diagram += keil_env
main_diagram += codebase
main_diagram += gerber_files
main_diagram += github_repo
main_diagram += internet

# Add edges
main_diagram += mcu >> external_flash
main_diagram += mcu >> panelized_pcb
main_diagram += firmware >> glt_interface
main_diagram += glt_interface >> host_processor
main_diagram += host_processor >> python_script
main_diagram += python_script >> nodle_cloud
main_diagram += nodle_cloud >> cloud_storage
main_diagram += keil_env >> firmware
main_diagram += codebase >> gerber_files
main_diagram += codebase >> keil_env
main_diagram += gerber_files >> cloud_storage
main_diagram += iam >> host_processor
main_diagram += internet >> python_script

# Draw
main_diagram.draw("./nodle_architecture.pdf")