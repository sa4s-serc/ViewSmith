from diagrams import Diagram, Block, Container, App
from diagrams.onprem import server
from diagrams.programming import framework, language
from diagrams.k8s import controlplane
from diagrams.generic import virtualization

# Define the architectural view
with Diagram("Taymindis_fcgi-function: Master-Worker Architecture", show=False, directions="LR"):
    
    # Define Blocks for high-level zones and components based on metadata
    # 1. External Clients (Nginx/Apache mentioned in metadata)
    WebServers = Block("Web Server", server.Nginx, server.Apache, container.KubePod)
    ExternalClients = Block("External Clients", server.User)

    # 2. Core Engine (The single monolithic file ffunc.c)
    # Represents the Master-Worker logic
    CoreEngine = Block("Core Engine (ffunc)", language.C, language.Cpp, framework.FastAPI)
    
    # Breakdown of Core Engine components as described in Project Structure
    MasterProcess = CoreEngine["Master Process"]
    WorkerThreads = CoreEngine["Worker Thread Pool"]

    # 3. Data & Memory (Custom Memory Pool, Symbol Table)
    MemoryZone = Block("Data & Memory", storage.Memory, storage.Pool)
    MemoryPool = MemoryZone["Custom Memory Pool (ffunc_pool)"]
    SymbolTable = MemoryZone["Symbol Table"]

    # 4. OS Abstraction Layer (Cross-platform logic)
    OSLayer = Block("OS Abstraction", virtualization.Linux, virtualization.Windows)

    # Layout the zones
    external_clients = ExternalClients
    web_servers = WebServers
    core_layer = CoreEngine
    data_layer = MemoryZone
    os_layer = OSLayer

    # 1. External Clients -> Web Server
    external_clients >> web_servers[label="HTTP Request / URL Mapping"]

    # 2. Web Server -> Core Engine (FastCGI Socket / IPC)
    # Using a specific label to denote the FastCGI mechanism described
    web_servers -> core_layer[label="FastCGI Socket / IPC", style="solid"]

    # 3. Core Engine Internal Structure
    # Master Process Logic
    MasterProcess["Lifecycle Mgmt"] >> WorkerThreads[label="fork / Create"]
    
    # Master manages config and symbols
    MasterProcess["Config Loader"] >> SymbolTable[label="Load Config/Symbols"]
    MasterProcess["Config Loader"] >> MemoryPool[label="Initialize Pool"]

    # Workers handle requests and use dynamic linking
    WorkerThreads["Request Handler"] >> SymbolTable[label="dlsym/GetProcAddress"]
    WorkerThreads["Request Handler"] >> MemoryPool[label="Request Allocation"]

    # 4. Strategy Pattern: Read Body Strategy
    # The workers use the strategy to read from the pool
    MemoryPool["Strategy: ffunc_read_body"] -> WorkerThreads[label="Dynamic Strategy Switch"]

    # 5. Cross-Platform Support Note
    OSLayer.note("<b>Control Flow:</b> Master manages lifecycle/signaling (fork/IPC).<br>"
                 "<b>Static:</b> Custom Memory Pool (ffunc_pool), Dynamic Linking (dlsym/GetProcAddress)<br>"
                 "<b>OS Adaptation:</b> POSIX fork/pthread (Linux) vs CreateMutex/NamedPipe (Windows).")

# Explicitly connect the main flow
external_clients >> web_servers
web_servers -> core_layer
core_layer >> data_layer

# Finalize the diagram structure with a clear visual representation
with Diagram("Taymindis_fcgi-function: High-Level Architecture", show=True, opt={"title": "Taymindis FCGI Function Architecture"}):
    external_clients = ExternalClients
    web_servers = WebServers
    core_layer = CoreEngine
    data_layer = MemoryZone
    os_layer = OSLayer

    external_clients >> web_servers
    web_servers -> core_layer
    core_layer >> data_layer
    os_layer << core_layer

    # Detailed Internal Flow
    master = core_layer["Master Process"]
    worker = core_layer["Worker Thread Pool"]
    memory_pool = data_layer["Custom Memory Pool (ffunc_pool)"]
    symbol_table = data_layer["Symbol Table"]

    master >> worker
    master >> memory_pool
    master >> symbol_table
    worker >> memory_pool
    worker >> symbol_table