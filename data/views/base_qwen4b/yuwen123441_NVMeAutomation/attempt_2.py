from diagrams import Diagram, Cluster
from diagrams.programming.language import C
from diagrams.programming.language import Python
from diagrams.programming.library import Library

with Diagram("NVMe Automation Framework Architecture", show_labels=True, scale=1.5, box="B4"):
    # Layer 1: Device/OS Interface (C Core)
    Cluster("Layer 1: Device/OS Interface (C Core)",
        C("nvme-ioctl.c", color="#3366CC", style="solid"),
        Lib("nvme.h", "nvme-ioctl.h", "C Headers"),
    )
    
    # Layer 2: Library/Adapter (Python Wrapper)
    Cluster("Layer 2: Library/Adapter (Python Wrapper)",
        Lib("nvme/nvme.py", "NVMe class", "Python API"),
        Lib("nvme_library.so", "Shared Object", "Native C Library"),
    )
    
    # Layer 3: Business Logic & Abstraction
    Cluster("Layer 3: Business Logic & Abstraction",
        Lib("lib/logic", "Abstract Classes", "Domain Logic"),
        Lib("utils/buffer.py", "Buffer Abstraction", "Memory Management"),
    )
    
    # Test Layer
    Cluster("Layer 4: Testing & Orchestration",
        Python("test_case", "Test Runner (nose)", "Validation Suite"),
    )
    
    # Connectors
    C("nvme-ioctl.c", "nvme_library.so", style="->", label="ioctl passthrough", color="#3366CC")
    C("nvme/nvme.py", "nvme_library.so", style="->", label="ctypes interface", color="#999999")
    C("nvme/nvme.py", "lib/logic", style="->", label="Instance creation", color="#999999")
    C("lib/logic", "utils/buffer.py", style="->", label="Data handling", color="#999999")
    C("test_case", "lib/logic", style="->", label="Execution", color="#CC3333")