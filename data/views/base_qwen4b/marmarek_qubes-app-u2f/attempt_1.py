from diagrams import Cls, Box, Node
from diagrams.aws.general import Client, Server, Internet, Switch
from diagrams.programming.framework import Python, C, Shell, Docker
from diagrams.onprem.vcs import Git
from diagrams.onprem.storage import NFS
from diagrams.generic.os import LinuxGeneral, Windows
from diagrams.programming.flowchart import StartEnd, Decision, Process, Document, InputOutput, LoopLimit
from diagrams.onprem.network import HAProxy, Nginx
from diagrams.onprem.container import LXC
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.monitoring import Grafana

# Define architectural layers and components
class QubesCTAPArch(Clss):
    # Browser and User VM Layer
    Browser = Node("Browser (WebAuthn API)", style="double", color="blue")
    UserVM = Node("User VM (e.g., Firefox)", style="double", color="green")
    
    # RPC and Proxy Layer
    RPCPolicy = Node("RPC Policy Engine", style="double", color="purple")
    RPCScript = Node("RPC Script Wrapper", style="double", color="purple")
    QCTAPProxy = Node("qctap_proxy.py (Main Daemon)", style="double", color="red", fill="lightblue")
    ProtocolLayer = Node("Protocol Layer (CTAP1/CTAP2)", style="double", color="brown", fill="lightyellow")
    
    # Emulation Layer
    UHID = Node("UHID Driver Layer", style="double", color="orange", fill="lightgreen")
    Hidemu = Node("HID Emulator (CTAPHID)", style="double", color="orange", fill="lightgreen")
    VirtualDevice = Node("Virtual HID Device", style="double", color="orange", fill="lightgreen")
    
    # System Integration Layer
    SysUSB = Node("sys-usb (FIDO Device)", style="double", color="gray", fill="lightgray")
    QubesRPC = Node("Qubes RPC System", style="double", color="gray", fill="lightgray")
    QubesBuilder = Node("Qubes Builder Framework", style="double", color="gray", fill="lightgray")
    Systemd = Node("systemd Service Manager", style="double", color="gray", fill="lightgray")

# Create the diagram
Q = QubesCTAPArch()

# Layout positions
# Top: Browser -> User VM
# Middle: RPC Policy -> RPC Script -> QCTAP Proxy -> Protocol -> UHID/Hidemu -> Virtual Device -> SysUSB
# Bottom: Systemd/Infrastructure

# Vertical Stack
Q.add_node(Browser, y=10)
Q.add_node(UserVM, y=8)
Q.add_node(RPCPolicy, y=6)
Q.add_node(RPCScript, y=4)
Q.add_node(QCTAPProxy, y=2)
Q.add_node(ProtocolLayer, y=0)
Q.add_node(UHID, y=-2)
Q.add_node(Hidemu, y=-4)
Q.add_node(VirtualDevice, y=-6)
Q.add_node(SysUSB, y=-8)
Q.add_node(QubesRPC, y=-10)
Q.add_node(QubesBuilder, y=-12)
Q.add_node(Systemd, y=-14)

# Connections
# Browser to User VM
Q.add_edge(Browser, UserVM, label="WebAuthn API", style="dashed", color="blue")

# User VM to RPC Policy
Q.add_edge(UserVM, RPCPolicy, label="RPC Call", style="dashed", color="purple")

# RPC Policy to RPC Script
Q.add_edge(RPCPolicy, RPCScript, label="Policy Check", style="dashed", color="purple")

# RPC Script to QCTAP Proxy
Q.add_edge(RPCScript, QCTAPProxy, label="qrexec Command", style="dashed", color="red")

# QCTAP Proxy to Protocol Layer
Q.add_edge(QCTAPProxy, ProtocolLayer, label="State Machine", style="dashed", color="brown")

# Protocol Layer to Emulation Layer (UHID/Hidemu)
Q.add_edge(ProtocolLayer, UHID, label="HID Events", style="dashed", color="orange")
Q.add_edge(ProtocolLayer, Hidemu, label="HID Events", style="dashed", color="orange")

# UHID/Hidemu to Virtual Device
Q.add_edge(UHID, VirtualDevice, label="Emulate Device", style="dashed", color="orange")
Q.add_edge(Hidemu, VirtualDevice, label="Emulate Device", style="dashed", color="orange")

# Virtual Device to SysUSB
Q.add_edge(VirtualDevice, SysUSB, label="Forward to FIDO", style="dashed", color="gray")

# SysUSB to Qubes RPC
Q.add_edge(SysUSB, QubesRPC, label="RPC Response", style="dashed", color="gray")

# Qubes RPC to Qubes RPC (Internal loop for response)
Q.add_edge(QubesRPC, QubesRPC, label="Internal Routing", style="dotted", color="gray")

# Qubes RPC to Qubes Builder
Q.add_edge(QubesRPC, QubesBuilder, label="Build/Deploy", style="dotted", color="gray")

# Qubes Builder to Systemd
Q.add_edge(QubesBuilder, Systemd, label="Service Management", style="dotted", color="gray")

# Systemd to QCTAP Proxy
Q.add_edge(Systemd, QCTAPProxy, label="Spawn Instance", style="dotted", color="gray")

# UHID and Hidemu to Linux
Q.add_edge(UHID, LinuxGeneral, label="/dev/uhid", style="dotted", color="black")
Q.add_edge(Hidemu, LinuxGeneral, label="hidraw", style="dotted", color="black")

# Styling
Q.set_style("node", fontname="Arial", fontsize=12)
Q.set_style("edge", fontname="Arial", fontsize=10, color="black")

# Finalize diagram
Q.finalize()