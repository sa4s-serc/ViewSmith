from diagrams import Diagram, Edge
from diagrams.onprem.client import Browser
from diagrams.onprem.compute import Server
from diagrams.onprem.network import Internet
from diagrams.onprem.lib import C


with Diagram("NVMeAutomation Three-Layer Architecture", show=False, direction="LR"):
    # Layer 1: C Dynamic Library (shared objects)
    c_lib = C("nvme_library.so\n(lib/driver/dynamic_library/nvme/\n    nvme-ioctl.c / nvme-ioctl.h\n    built via build.sh)")

    # Layer 2: Python Common Library
    driver_wrapper = C("Driver Wrapper\nlib/driver/nvme/nvme.py\nctypes.CDLL loading of nvme_library.so;\nmanages /dev/nvme0 device fd; exposes all ioctl ops")
    data_structures = C("Data Structures\nlib/driver/data_structures/\nlog_page.py, identify.py, sqe.py*, opcode.py*")
    buffer_mgmt = C("Buffer Management\nlib/driver/utils/buffer.py\nTyped Buffer class for NVMe responses")
    helpers = C("Helpers\nlib/driver/utils/utils.py\nprint_structure introspection")
    admin_logic = C("Business Logic\nlib/logic/nvme/admin/\nidentify, get_log_page, namespace, firmware")
    io_stub = C("I/O Layer (Stub)\nlib/logic/nvme/io/io.py\nPlanned read/write/compare/verify/DSM/metadata")

    # Layer 3: Test Framework
    test_suite = Browser("Test Framework\ntest_case/ - nose-based tests\nvalidates admin/log-page paths")

    # Kernel and hardware boundary
    kernel = Server("OS Kernel NVMe Driver\nioctl syscalls on /dev/nvme*")
    ssd_device = Server("NVMe SSD Device\nVID=5284 (tested controller)")

    # Communication flow
    driver_wrapper - Edge(label="ctypes binding\n(CDLL)") - c_lib
    data_structures - Edge(label="ctypes structs\nmirror NVMe spec") - c_lib
    buffer_mgmt - Edge(label="parses response\ninto typed buffers") - admin_logic
    helpers - Edge(label="introspection\n& printing") - data_structures
    admin_logic - Edge(label="wraps driver calls", style="dashed") - driver_wrapper
    io_stub - Edge(label="ioctl passthrough (future)", style="dashed") - c_lib
    driver_wrapper - Edge(label="ioctl() syscalls") - kernel
    kernel - Edge(label="NVMe protocol") - ssd_device
    test_suite - Edge(label="calls admin/log-page logic", style="dashed") - admin_logic
    test_suite - Edge(label="integration targets real hardware", style="dashed") - ssd_device