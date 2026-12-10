from diagrams import Diagram, Cluster
from diagrams.aws.general import Client
from diagrams.programming.language import C
from diagrams.programming.language import Python
from diagrams.programming.language import Cpp
from diagrams.programming.library import Library
from diagrams.programming.library import Library as Lib

with Diagram("NVMe Automation Framework Architecture", show_labels=True, scale=1.5, box="B4"):
    # Layer 1: Device/OS Interface (C Core)
    Cluster("Layer 1: Device/OS Interface (C Core)",
        C("nvme-ioctl.c", color="#3366CC"),
        Lib("nvme.h", "nvme-ioctl.h", "C Headers"),
        C("ioctl passthrough", color="#3366CC", class="protocol_handling"),
    )
    
    # Layer 2: Library/Adapter (Python Wrapper)
    Cluster("Layer 2: Library/Adapter (Python Wrapper)",
        Lib("nvme/nvme.py", "NVMe class", "Python API"),
        C("ctypes", color="#999999", class="bridge"),
        C("nvme_library.so", color="#999999", class="shared_object"),
    )
    
    # Layer 3: Business Logic & Abstraction
    Cluster("Layer 3: Business Logic & Abstraction",
        C("test_case", color="#CC3333", class="tests"),
        C("lib/logic", "Abstract classes (LogPage, Identify)", color="#CC3333", class="logic"),
        C("utils/buffer.py", "Buffer Abstraction", color="#CC3333", class="buffer"),
    )
    
    # Connectors
    C("nvme-ioctl.c", "nvme/nvme.py", style="->", label="ioctl calls", color="#3366CC")
    C("nvme/nvme.py", "Abstract classes", style="->", label="Instance creation", color="#3366CC")
    C("Abstract classes", "Buffer Abstraction", style="->", label="Data handling", color="#3366CC")
    C("nvme-ioctl.c", "lib/logic", style="->", label="Tests execution", color="#3366CC")
    
    # Global Client
    Client("Test Engineer", style="->", label="Executes tests via Python API", target="test_case")