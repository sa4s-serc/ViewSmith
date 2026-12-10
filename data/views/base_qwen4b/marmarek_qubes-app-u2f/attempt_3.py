from diagrams import Cls, Box, Node
from diagrams.programming.framework import Python, Shell
from diagrams.onprem.network import Nginx, HAProxy, Nginx
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.storage import NFS, S3
from diagrams.onprem.container import Docker
from diagrams.programming.language import JavaScript, Go, Python
from diagrams.generic.os import LinuxGeneral, Windows
from diagrams.programming.flowchart import StartEnd, Decision, Process
from diagrams.onprem.vcs import Git
from diagrams.onprem.database import Ceph

# Define the architectural structure
class QubesCTAPArch:
    # Core Components
    Browser = Node("Web Browser (User VM)", style="rounded", color="blue", fill="#e3f2fd", shape="cylinder")
    QubesRPC = Node("Qubes RPC System", style="rounded", color="orange", fill="#fff3e0", shape="cylinder")
    SysUSB = Node("sys-usb (Kernel VM)", style="rounded", color="orange", fill="#ffe0b2", shape="cylinder")
    
    # Proxy Layer
    QCTAPProxy = Node("qctap_proxy.py (Main Daemon)", shape="box", style="filled", color="red", fill="#f8d7da", label="qctap_proxy.py")
    RPCScript = Node("RPC Script Wrapper", shape="box", style="filled", color="purple", fill="#f3e5f5", label="RPC Script Wrapper")
    RPCPolicy = Node("RPC Policy Engine", shape="box", style="filled", color="purple", fill="#f3e5f5", label="RPC Policy Engine")
    
    # Protocol Layers
    CTAP1Layer = Node("CTAP1 Layer (UHID)", shape="box", style="filled", color="brown", fill="#fff8e1", label="ctap1.py\nUHID")
    CTAP2Layer = Node("CTAP2 Layer (CBOR)", shape="box", style="filled", color="brown", fill="#fff8e1", label="ctap2.py\nCBOR")
    ProtocolBridge = Node("Protocol Bridge (qrexec)", shape="box", style="filled", color="brown", fill="#fff8e1", label="protocol.py\nRequest/Response Wrapper")
    
    # Emulation Layer
    UHIDDriver = Node("UHID Driver (/dev/uhid)", shape="box", style="filled", color="orange", fill="#ffe0b2", label="uhid.py")
    Hidemu = Node("HID Emulator (CTAPHID)", shape="box", style="filled", color="orange", fill="#ffe0b2", label="hidemu.py")
    
    # System Integration
    Systemd = Node("systemd Service Manager", shape="box", style="filled", color="gray", fill="#eceff1", label="systemd")
    QubesBuilder = Node("Qubes Builder Framework", shape="box", style="filled", color="gray", fill="#eceff1", label="Qubes Builder")
    
    # Infrastructure
    Dom0 = Node("Dom0 (Root VM)", style="rounded", color="green", fill="#e8f5e9", shape="cylinder")
    DomU = Node("DomU (User VM)", style="rounded", color="green", fill="#e8f5e9", shape="cylinder")

# Create the diagram instance
Q = QubesCTAPArch()

# Layout positions
Q.add_node(Browser, y=10)
Q.add_node(DomU, y=9)
Q.add_node(QCTAPProxy, y=7)
Q.add_node(RPCScript, y=6)
Q.add_node(RPCPolicy, y=5)
Q.add_node(QubesRPC, y=4)
Q.add_node(CTAP1Layer, y=3)
Q.add_node(CTAP2Layer, y=2)
Q.add_node(ProtocolBridge, y=1)
Q.add_node(UHIDDriver, y=0)
Q.add_node(Hidemu, y=-1)
Q.add_node(SysUSB, y=-2)
Q.add_node(Dom0, y=-3)
Q.add_node(Systemd, y=-4)
Q.add_node(QubesBuilder, y=-5)

# Connections: User Interaction Flow
Q.add_edge(DomU, QCTAPProxy, label="qrexec Call", style="dashed", color="blue")
Q.add_edge(QCTAPProxy, RPCScript, label="Invoke", style="solid", color="red")
Q.add_edge(RPCScript, RPCPolicy, label="Policy Check", style="dashed", color="purple")
Q.add_edge(RPCPolicy, QubesRPC, label="Forward", style="solid", color="purple")

# Connections: Protocol Handling
Q.add_edge(QubesRPC, CTAP1Layer, label="CTAP1", style="dotted", color="brown")
Q.add_edge(QubesRPC, CTAP2Layer, label="CTAP2", style="dotted", color="brown")
Q.add_edge(CTAP1Layer, ProtocolBridge, label="APDU/Command", style="solid", color="brown")
Q.add_edge(CTAP2Layer, ProtocolBridge, label="CBOR/Command", style="solid", color="brown")

# Connections: Emulation & Transport
Q.add_edge(ProtocolBridge, UHIDDriver, label="HID Events", style="solid", color="orange")
Q.add_edge(ProtocolBridge, Hidemu, label="HID Events", style="solid", color="orange")
Q.add_edge(UHIDDriver, SysUSB, label="Emulate Device", style="dashed", color="orange")
Q.add_edge(Hidemu, SysUSB, label="Forward HID", style="dashed", color="orange")

# Connections: Response Flow
Q.add_edge(SysUSB, UHIDDriver, label="HID Response", style="dashed", color="orange")
Q.add_edge(SysUSB, Hidemu, label="HID Response", style="dashed", color="orange")
Q.add_edge(UHIDDriver, ProtocolBridge, label="Process HID", style="solid", color="orange")
Q.add_edge(Hidemu, ProtocolBridge, label="Process HID", style="solid", color="orange")
Q.add_edge(ProtocolBridge, QubesRPC, label="Return Response", style="dotted", color="brown")
Q.add_edge(QubesRPC, RPCPolicy, label="Validate", style="dashed", color="purple")
Q.add_edge(RPCPolicy, RPCScript, label="Pass Through", style="dashed", color="purple")
Q.add_edge(RPCScript, QCTAPProxy, label="Return", style="solid", color="red")
Q.add_edge(QCTAPProxy, DomU, label="WebAuthn API", style="dashed", color="blue")

# Connections: System Integration
Q.add_edge(Systemd, QCTAPProxy, label="Spawn Instance", style="dotted", color="gray")
Q.add_edge(QubesBuilder, Systemd, label="Deploy Config", style="dotted", color="gray")
Q.add_edge(Dom0, DomU, label="Isolation", style="dashed", color="green")
Q.add_edge(Dom0, SysUSB, label="Kernel Access", style="dashed", color="green")

# Styling
Q.set_style("node", fontname="Arial", fontsize=12)
Q.set_style("edge", fontname="Arial", fontsize=10, color="black")