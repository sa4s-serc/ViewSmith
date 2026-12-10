from diagrams import Block, Container, Diagram
from diagrams.onprem import application, database, network, server, storage, webserver
from diagrams.programming import language
from diagrams.programming import framework

# Define Blocks for the architecture
WebZone = Block("Web Zone", webserver.Nginx, webserver.Apache)
AppZone = Block("Application Zone", server.Worker, server.Master)
DataZone = Block("Data & Memory", storage.MemoryPool, database.SymbolTable)
ExternalZone = Block("External Clients", "HTTP Clients")

# Create the diagram
with Diagram("Taymindis_fcgi-function: Master-Worker Architecture", show=False):
    # External Clients -> Web Server
    ExternalZone >> WebZone
    
    # Web Server -> FastCGI Socket (Implicit connection to Master)
    WebZone -> AppZone[label="FCGI Socket / IPC"]
    
    # Master Process
    with AppZone:
        Master = server.Master("Master Process")
        Master >> DataZone["Symbol Table"]
        Master >> DataZone["Memory Pool"]
        
        # Master forks Workers
        Master -> Worker = server.Worker("Worker Thread")
        Worker >> DataZone[label="Request Handling"]
        
    # Strategy Pattern: Read Body Strategy
    DataZone["Memory Pool"] -> Worker[label="ffunc_read_body Strategy"]
    
    # Dynamic Function Mapping
    DataZone["Symbol Table"] -> Worker[label="dlsym/GetProcAddress"]
    
    # Performance Note
    AppZone.note("<b>Control Flow:</b> Master manages lifecycle, Workers handle I/O.<br><b>Static:</b> Custom Memory Pool & Dynamic Linking.")