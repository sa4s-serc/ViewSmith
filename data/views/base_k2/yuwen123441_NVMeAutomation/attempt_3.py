import os
from diagrams import Diagram, Edge
from diagrams.onprem.lib import C, Python, Base
from diagrams.onprem.compute import Server
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet


class CustomNode(Base):
    pass


with Diagram("NVMeAutomation Three-Layer Architecture", show=False, direction="LR"):
    # Layer 1: C Dynamic Library
    c_lib = C(
        "C Dynamic Library\n"
        "(lib/driver/dynamic_library/nvme/\n"
        "nvme-ioctl.c / nvme-ioctl.h\n"
        "built via build.sh)"
    )

    # Layer 2: Python Common Library
    driver_wrapper = Python(
        "Driver Wrapper\n"
        "lib/driver/nvme/nvme.py\n"
        "ctypes.CDLL binding to nvme_library.so;"
        " manages /dev/nvme0 device fd;"
        " exposes all NVME ioctl operations"
    )
    data_structures = Python(
        "Data Structures\n"
        "lib/driver/data_structures/\n"
        "log_page.py, identify.py, sqe.py*, opcode.py*"
    )
    buffer_mgmt = Python(
        "Buffer Management\n"
        "lib/driver/utils/buffer.py\n"
        "Typed Buffer class for structured NVMe responses"
    )
    helpers = Python(
        "Helpers\n"
        "lib/driver/utils/utils.py\n"
        "Structure introspection/printing (print_structure)"
    )
    admin_logic = Python(
        "Business Logic\n"
        "lib/logic/nvme/admin/\n"
        "identify, get_log_page, namespace, firmware"
    )
    io_stub = Python(
        "I/O Layer (Stub)\n"
        "lib/logic/nvme/io/io.py\n"
        "planned read/write/compare/verify/DSM/metadata"
        " via ioctl passthrough"
    )

    # Layer 3: Test Framework
    test_suite = User(
        "Test Framework\n"
        "test_case/ - nose-based test suite\n"
        "validates admin/log-page paths"
        " against real hardware"
    )

    # Kernel and hardware boundary
    kernel = Server(
        "OS Kernel NVMe Driver\n"
        "ioctl syscalls on /dev/nvme*"
    )
    ssd_device = Server(
        "NVMe SSD Device\n"
        "VID=5284 (tested controller)"
    )

    # Communication flow
    driver_wrapper - Edge(label="ctypes binding (CDLL)") - c_lib
    data_structures - Edge(label="ctypes structs mirror NVMe spec") - c_lib
    buffer_mgmt - Edge(label="parses responses into typed buffers") - admin_logic
    helpers - Edge(label="introspection & printing") - data_structures
    admin_logic - Edge(label="wraps driver calls", style="dashed") - driver_wrapper
    io_stub - Edge(label="ioctl passthrough (future)", style="dashed") - c_lib
    driver_wrapper - Edge(label="ioctl() syscalls") - kernel
    kernel - Edge(label="NVMe protocol") - ssd_device
    test_suite - Edge(label="calls admin/log-page logic", style="dashed") - admin_logic
    test_suite - Edge(label="integration targets real hardware", style="dashed") - ssd_device
    os.system("dot -Tpng -o nvmeframework.png <run-root>/runs/experiment_20261127/k2-horizon-7b-bf16-nothink/baseline/yuwen123441_NVMeAutomation/attempt_2.dot")