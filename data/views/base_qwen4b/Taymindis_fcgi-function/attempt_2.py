from diagrams import Cloud, Device
from diagrams.aws.general import Client
from diagrams.programming.flowchart import StartEnd, Decision, Process, Document
from diagrams.programming.language import C, Cpp
from diagrams.programming.flowchart import InputOutput
from diagrams.onprem.network import Nginx
from diagrams.onprem.container import Docker
from diagrams.programming.language import JavaScript
from diagrams.programming.flowchart import LoopLimit

class TaymindisFcgiFunctionArchitecture:
    def __init__(self):
        # Define the diagram
        self.diagram = Cloud("Taymindis_fcgi-function")
        
        # Add Nodes based on metadata
        
        # 1. External World & Web Server
        self.diagram.add(StartEnd("FCGI Request Arrival"), label="Web Server (Nginx/Apache)", shape="round", color="#ffcccc")
        
        # 2. Core Application Data Structures
        self.diagram.add(Client("ffunc_session_t"), label="Session Object", color="#99ccff", shape="cylinder")
        self.diagram.add(Client("ffunc_config_t"), label="Configuration", color="#99ccff", shape="cylinder")
        
        # 3. Runtime Environment
        self.diagram.add(Device("Thread Pool"), label="Worker Threads", color="#ccffcc", shape="server")
        self.diagram.add(Device("Mutex"), label="Synchronization", color="#ccffcc", shape="server")
        self.diagram.add(Device("dlopen/dlsym"), label="Dynamic Loader", color="#ffccff", shape="server")
        
        # 4. Implementation Files
        self.diagram.add(Document("ffunc.c"), label="Implementation", color="#cccccc", shape="book")
        self.diagram.add(Document("ffunc.h"), label="API Definition", color="#cccccc", shape="book")
        self.diagram.add(Document("CMakeLists.txt"), label="Build System", color="#cccccc", shape="book")
        self.diagram.add(Device("Custom Allocator"), label="ffunc_pool", color="#99ff99", shape="server")
        
        # 5. Flow Control Nodes
        self.diagram.add(Decision("Match Handler?"), label="Dispatch Logic", color="#ff9999", shape="diamond")
        self.diagram.add(Process("ffunc_read_body"), label="Body Reading", color="#99ffff", shape="box")
        self.diagram.add(Process("ffunc_direct_consume"), label="Fallback Routine", color="#ffff99", shape="box")
        self.diagram.add(Process("Signal Handling"), label="Error Handling", color="#ff99ff", shape="box")
        
        # 6. Deployment Context
        self.diagram.add(Docker("Docker Container"), label="Containerized App", color="#666666", shape="cloud")
        
        # Add Connections (Relationships)
        
        # Request Flow
        self.diagram.add(StartEnd("FCGI Request Arrival").to(Decision("Match Handler?")))
        self.diagram.add(Decision("Match Handler?").to(Process("ffunc_read_body")))
        self.diagram.add(Process("ffunc_read_body").to(Process("ffunc_direct_consume")))
        self.diagram.add(Decision("Match Handler?").to(Process("Signal Handling")))
        self.diagram.add(Process("ffunc_read_body").to(StartEnd("Response Sent")))
        
        # Component Relationships
        self.diagram.add(Client("ffunc_session_t").to(Device("Thread Pool")))
        self.diagram.add(Client("ffunc_session_t").to(Device("Mutex")))
        self.diagram.add(Device("Thread Pool").to(Device("Mutex")))
        self.diagram.add(Device("dlopen/dlsym").to(Document("ffunc.c")))
        self.diagram.add(Device("Custom Allocator").to(Device("Thread Pool")))
        self.diagram.add(Document("ffunc.c").to(Document("ffunc.h")))
        
        # Deployment Context
        self.diagram.add(Docker("Docker Container").to(Device("Thread Pool")))
        self.diagram.add(Docker("Docker Container").to(Client("ffunc_session_t")))
        
        # Render the diagram
        self.diagram.show("fcgi_arch_view.png")

if __name__ == "__main__":
    TaymindisFcgiFunctionArchitecture()