from diagrams import Diagram, Cluster
from diagrams.programming import language as lang
from diagrams.programming import framework
from diagrams.generic import os

with Diagram("NVMe Automation Framework Architecture", show=False, direction="TB", rankdir="TB"):
    
    # Tier 1: Infrastructure / Driver Layer
    with Cluster("Tier 1: Infrastructure / Driver Layer (Low Level)", fillcolor="#f0f0f0", strokecolor="#666666"):
        c_lang = lang.C()
        c_file = os.File("nvme-ioctl.c", driver="nvme-ioctl.c")
        c_header = os.File("nvme-ioctl.h", driver="nvme-ioctl.h")
        c_lib = os.File("nvme_library.so", driver="nvme_library.so")

        c_lang >> c_file
        c_header >> c_file
        c_file >> c_lib

    # Tier 2: Common / Library Layer
    with Cluster("Tier 2: Common / Library Layer (Middle Level)", fillcolor="#f0f0f0", strokecolor="#666666"):
        py_lang = lang.Python()
        py_bridge = framework.Library("nvme.py", driver="nvme.py")
        py_structs = framework.Library("data_structures.py", driver="data_structures.py")

        py_lang >> py_bridge
        c_lib >> py_bridge
        py_bridge >> py_structs

    # Tier 3: Application / Test Case Layer
    with Cluster("Tier 3: Application / Test Case Layer (High Level)", fillcolor="#f0f0f0", strokecolor="#666666"):
        admin_logic = framework.Library("admin/*.py", driver="admin_logic")
        fw_logic = framework.Library("fw/*.py", driver="fw_logic")
        io_logic = framework.Library("io/*.py", driver="io_logic")
        test_suite = framework.Test("test_case/admin", driver="test_suite")

        py_bridge >> admin_logic
        py_bridge >> fw_logic
        py_bridge >> io_logic
        
        admin_logic >> test_suite
        io_logic >> test_suite
        fw_logic >> test_suite

    # External Hardware Interaction
    hardware = os.File("/dev/nvme0", driver="Hardware Device")
    
    # Logical Flows
    c_lib >> hardware
    py_bridge << hardware
    hardware << py_bridge

    # Strategy Pattern Indication
    admin_logic.label = "Admin Logic\n(Strategy Pattern)"
    py_bridge.label = "Bridge Module\n(ctypes Wrapper)"
    c_lib.label = "C Shared Library"
    
    # Styling Adjustments
    c_file.outline = "#2E8B57"
    c_lang.outline = "#B8860B"
    py_bridge.outline = "#4682B4"
    py_lang.outline = "#DAA520"
    admin_logic.outline = "#D2691E"
    test_suite.outline = "#C71585"