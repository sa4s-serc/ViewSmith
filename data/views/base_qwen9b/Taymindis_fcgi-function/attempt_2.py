from diagrams import Diagram, Block, Container, App
from diagrams.onprem import server, network, storage, container
from diagrams.programming import framework, language
from diagrams.aws.compute import EC2
from diagrams.k8s import controlplane

# Define the architectural view
with Diagram("Taymindis_fcgi-function: Master-Worker Architecture", show=False, directions="LR"):
    
    # Define Blocks for high-level zones
    WebZone = Block("Web Zone", container.KubePod, network.LB)
    AppZone = Block("Application Zone", server.Process, language.C, language.Cpp)
    DataZone = Block("Data & Memory", storage.Memory, storage.Pool)
    ExternalZone = Block("External Clients", server.User)

    # Layout the zones
    external_clients = ExternalZone
    web_servers = WebZone
    app_layer = AppZone
    data_layer = DataZone

    # 1. External Clients -> Web Server
    external_clients >> web_servers[label="HTTP Request"]

    # 2. Web Server -> Application Zone (FastCGI Socket / IPC)
    # Using a specific label to denote the FastCGI mechanism described
    web_servers -> app_layer[label="FCGI Socket / IPC", style="solid"]

    # 3. Application Zone Internal Structure
    # Master Process
    master = AppZone["Master Process"]
    master = AppZone["Master Process"]
    
    # Worker Threads
    worker = AppZone["Worker Thread"]
    
    # Memory Pool
    memory_pool = DataZone["Custom Memory Pool"]
    
    # Symbol Table (for dynamic linking)
    symbol_table = DataZone["Symbol Table"]

    # Connections within AppZone and to DataZone
    # Master forks Workers
    master >> worker[label="fork / Create"]
    
    # Master manages lifecycle and config
    master >> memory_pool[label="Initialize Pool"]
    master >> symbol_table[label="Load Config/Symbols"]
    
    # Workers handle requests
    worker >> memory_pool[label="Request Allocation"]
    worker >> symbol_table[label="dlsym/GetProcAddress"]

    # 4. Strategy Pattern: Read Body Strategy
    # The workers use the strategy to read from the pool
    memory_pool -> worker[label="ffunc_read_body Strategy"]

    # 5. Cross-Platform Support Note
    AppZone.note("<b>Control Flow:</b> Master manages lifecycle/signaling (fork/IPC).<br>"
                 "<b>Static:</b> Custom Memory Pool (ffunc_pool), Dynamic Linking (dlsym/GetProcAddress)<br>"
                 "<b>OS Adaptation:</b> POSIX fork/pthread (Linux) vs CreateMutex/NamedPipe (Windows).")

# Explicitly connect the zones to show the flow clearly
external_clients >> web_servers
web_servers >> app_layer
app_layer >> data_layer

# Finalize the diagram structure
with Diagram("Taymindis_fcgi-function: High-Level Architecture", show=True, opt={"title": "Taymindis FCGI Function Architecture"}):
    external_clients = ExternalZone
    web_servers = WebZone
    app_layer = AppZone
    data_layer = DataZone

    external_clients >> web_servers
    web_servers -> app_layer
    app_layer >> data_layer

    # Detailed Internal Flow
    master = AppZone["Master Process"]
    worker = AppZone["Worker Thread"]
    memory_pool = DataZone["Custom Memory Pool"]
    symbol_table = DataZone["Symbol Table"]

    master >> worker
    master >> memory_pool
    master >> symbol_table
    worker >> memory_pool
    worker >> symbol_table