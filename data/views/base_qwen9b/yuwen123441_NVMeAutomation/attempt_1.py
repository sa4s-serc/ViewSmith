from diagrams import Diagram, Cluster
from diagrams.onprem import language, framework, database, script
from diagrams.programming import language as lang
from diagrams import Box, Node, Edge

with Diagram("NVMe Automation Framework Architecture", show=False):
    with Cluster("Tier 1: Infrastructure / Driver Layer"):
        c_source = Node("nvme-ioctl.c", shape="file", label="C Source Code", fontname="monospace", fillcolor="#98FB98", fontcolor="black")
        c_header = Node("nvme-ioctl.h", shape="file", label="C Header", fontname="monospace", fillcolor="#98FB98", fontcolor="black")
        c_lib = Node("nvme_library.so", shape="file", label="Shared Lib (.so)", fontname="monospace", fillcolor="#98FB98", fontcolor="black")
        c_lang = Node("C", shape="language", fillcolor="#FFD700", fontcolor="black")
        
        c_lang >> c_source
        c_source >> c_lib
        c_header >> c_source

    with Cluster("Tier 2: Common / Library Layer"):
        bridge = Node("nvme.py", shape="file", label="Python Bridge (ctypes)", fontname="monospace", fillcolor="#87CEEB", fontcolor="black")
        structs = Node("data_structures.py", shape="file", label="ctypes Structures", fontname="monospace", fillcolor="#87CEEB", fontcolor="black")
        py_lang = Node("Python", shape="language", fillcolor="#FFE135", fontcolor="black")
        
        py_lang >> bridge
        bridge >> structs
        c_lib >> bridge

    with Cluster("Tier 3: Application / Test Case Layer"):
        admin_logic = Node("admin/*.py", shape="file", label="Admin Logic\n(Strategy Pattern)", fontname="monospace", fillcolor="#FFA500", fontcolor="black")
        io_logic = Node("io/*.py", shape="file", label="IO Logic", fontname="monospace", fillcolor="#FFA500", fontcolor="black")
        fw_logic = Node("fw/*.py", shape="file", label="Firmware Logic", fontname="monospace", fillcolor="#FFA500", fontcolor="black")
        test_suite = Node("test_case/admin", shape="file", label="Test Suites\n(nose framework)", fontname="monospace", fillcolor="#FF69B4", fontcolor="black")
        py_app = Node("Python", shape="language", fillcolor="#FFE135", fontcolor="black")
        
        py_app >> admin_logic
        py_app >> io_logic
        py_app >> fw_logic
        admin_logic >> test_suite
        io_logic >> test_suite
        fw_logic >> test_suite

    # Connectors / Edges
    c_lib >> bridge
    bridge >> admin_logic
    bridge >> io_logic
    bridge >> fw_logic
    
    admin_logic << bridge
    io_logic << bridge
    fw_logic << bridge

    bridge << c_lib

    # Styling
    c_source.outline = "#2E8B57"
    c_header.outline = "#2E8B57"
    c_lib.outline = "#2E8B57"
    c_lang.outline = "#B8860B"
    
    bridge.outline = "#4682B4"
    structs.outline = "#4682B4"
    py_lang.outline = "#DAA520"
    
    admin_logic.outline = "#D2691E"
    io_logic.outline = "#D2691E"
    fw_logic.outline = "#D2691E"
    test_suite.outline = "#C71585"
    py_app.outline = "#B8860B"
    
    admin_logic.shape = "file"
    io_logic.shape = "file"
    fw_logic.shape = "file"
    test_suite.shape = "file"

    admin_logic.label = "Admin Logic\n(Strategy Pattern)"
    io_logic.label = "IO Commands\n(Read/Write)"
    fw_logic.label = "Firmware Mgmt"
    test_suite.label = "Test Suites"

    c_source.label = "nvme-ioctl.c"
    c_header.label = "nvme-ioctl.h"
    c_lib.label = "nvme_library.so"
    bridge.label = "nvme.py (ctypes)"
    structs.label = "Data Structures"