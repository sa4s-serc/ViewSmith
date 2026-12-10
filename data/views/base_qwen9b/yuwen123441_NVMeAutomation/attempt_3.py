from diagrams import Diagram, Cluster
from diagrams.programming import language as lang
from diagrams.gcp.compute import ComputeEngine
from diagrams.programming import framework
from diagrams.generic import os
from diagrams.aws.integration import Lambda

with Diagram("NVMe Automation Framework - 3-Tier Architecture", show=False, direction="TB", height=800, width=1200):

    # Tier 1: Infrastructure / Driver Layer
    with Cluster("Tier 1: Infrastructure / Driver Layer (Low Level)", fillcolor="#f0f0f0", strokecolor="#666666"):
        c_lang = lang.C()
        c_source = os.File("nvme-ioctl.c")
        c_header = os.File("nvme-ioctl.h")
        c_lib = os.File("nvme_library.so")

        c_source >> c_lib
        c_header >> c_lib
        c_lib.label = "Shared Library (.so)"

    # Tier 2: Common / Library Layer
    with Cluster("Tier 2: Common / Library Layer (Middle Level)", fillcolor="#e0e0e0", strokecolor="#666666"):
        py_lang = lang.Python()
        py_bridge = framework.Library("nvme.py")
        py_structs = framework.Library("data_structures.py")
        py_utils = framework.Library("utils/buffer.py")

        py_bridge.label = "Bridge Module (ctypes)"
        py_structs.label = "Binary Structures"
        py_utils.label = "Buffer Builder"

        c_lib >> py_bridge
        py_bridge >> py_structs
        py_bridge >> py_utils

    # Tier 3: Application / Test Case Layer
    with Cluster("Tier 3: Application / Test Case Layer (High Level)", fillcolor="#d0d0d0", strokecolor="#666666"):
        admin_logic = framework.Library("admin/*.py")
        io_logic = framework.Library("io/*.py")
        fw_logic = framework.Library("fw/*.py")
        test_suite = framework.Test("test_case/admin")

        admin_logic.label = "Admin Ops\n(Strategy Pattern)"
        io_logic.label = "I/O Commands"
        fw_logic.label = "Firmware Mgmt"
        test_suite.label = "Test Suites (nose)"

        py_bridge >> admin_logic
        py_bridge >> io_logic
        py_bridge >> fw_logic
        
        admin_logic >> test_suite
        io_logic >> test_suite
        fw_logic >> test_suite

    # External Environment
    hardware = ComputeEngine(path="/dev/nvme0", label="NVMe Device")
    internet = os.File("Internet")

    # Logical Flows & Interactions
    c_lib >> hardware
    hardware << py_bridge
    py_bridge << hardware

    # Documentation & Build
    docs = os.File("README.md")
    setup = os.File("setup.py")
    docs << py_structs
    setup << c_lib

    # Styling
    c_lang.outline = "#B8860B"
    c_source.outline = "#2E8B57"
    c_lib.outline = "#2E8B57"
    
    py_bridge.outline = "#4682B4"
    py_lang.outline = "#DAA520"
    
    admin_logic.outline = "#D2691E"
    test_suite.outline = "#C71585"
    hardware.outline = "#2F4F4F"

    # Annotations
    admin_logic.label = "Admin Logic\n(Strategy Pattern)"
    py_bridge.label = "Bridge Module\n(ctypes Wrapper)"
    c_lib.label = "C Shared Library"
    py_structs.label = "Binary Structures"