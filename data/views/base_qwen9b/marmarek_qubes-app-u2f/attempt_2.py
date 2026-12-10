from diagrams import Diagram, Cluster, Direction
from diagrams.onprem.network import Internet
from diagrams.onprem.security import BastionHost
from diagrams.programming.framework import Python
from diagrams.onprem.database import Database
from diagrams.onprem.container import Container
from diagrams.programming.language import Shell
from diagrams.onprem.storage import Storage
from diagrams.programming.language import Bash
from diagrams.generic.os import Linux
from diagrams import Label

with Diagram("Qubes CTAP Proxy Architecture (Zero Trust)", show_legend=True, direction=Direction.TOP_BOTTOM):
    
    # --- Domain: Untrusted Frontend ---
    with Cluster("Untrusted Frontend (AppVM)", "Browser Domain"):
        browser = Python("Browser", "WebApp")
        browser_vm = Linux("AppVM", "Host")
        browser >> browser_vm
        
    # --- Domain: Trust Boundary / Proxy ---
    with Cluster("Trust Boundary (sys-usb)", "Secure Domain"):
        proxy_daemon = Container("qctap-proxy", "Stateful Proxy Daemon")
        proxy_logic = Python("qctap_proxy.py", "Main Logic")
        hid_engine = Python("hidemu.py", "HID Emulation Engine")
        uhid_driver = Python("uhid.py", "UHID Kernel API")
        
        proxy_logic >> proxy_daemon
        proxy_daemon >> hid_engine
        hid_engine >> uhid_driver
        
    # --- Domain: Trusted Backend ---
    with Cluster("Trusted Backend (sys-usb)", "Hardware Domain"):
        usb_controller = Linux("sys-usb VM", "Host")
        mux_script = Python("mux.py", "USB Multiplexer")
        auth_script = Python("qctap-get-assertion.py", "Auth Handler")
        cred_script = Python("qctap-make_credential.py", "Cred Handler")
        
        usb_controller >> mux_script
        mux_script >> auth_script
        mux_script >> cred_script
        
    # --- Domain: Physical Hardware ---
    with Cluster("Physical Hardware"):
        hid_devices = Storage("USB HID Devices", "YubiKey, etc.")
        
    # --- Domain: RPC Policy Layer ---
    with Cluster("Qubes RPC Policy Layer", "Security Policy"):
        rpc_stub = Bash("qrexec RPC Stub", "Policy Enforcer")
        rpc_policy = Bash("qubes-rpc-policy", "Access Control List")
        
    # --- Connections ---
    
    # 1. Browser communicates with Proxy via UHID (Emulated USB)
    browser_vm >> proxy_daemon
    label = Label("Bidirectional\nHID Report Stream\n(UHID Bus)")
    proxy_daemon >> browser_vm
    
    # 2. Proxy invokes Backend via qrexec (RPC)
    # The proxy generates qrexec_args and calls the backend
    proxy_logic >> rpc_stub
    label = Label("qrexec RPC Call\n(Encapsulated Args)")
    rpc_stub >> usb_controller
    
    # 3. Backend multiplexes to Physical Devices
    mux_script >> hid_devices
    label = Label("Physical USB\nConnection")
    hid_devices >> mux_script
    
    # 4. Policy Enforcement (Implicit in qrexec but visualized for clarity)
    rpc_policy >> rpc_stub
    label = Label("Validate Source VM\n& Policy Rules")
    
    # 5. Internet Access (for Browser)
    browser_vm >> Internet
    label = Label("Network\n(HTTPS)")
    Internet >> browser_vm

## Legend
    legend = Cluster("Legend", "Style Guide")
    legend += Python("Python Code", "Logic Layer")
    legend += Container("Container", "Service/Daemon")
    legend += Linux("Linux Host", "OS Level")
    legend += Bash("Shell Script", "RPC/Utility")
    legend += Storage("Storage", "Physical Hardware")
    legend += Internet("Internet", "External Network")
    legend += Label("Arrow", "Data Flow")