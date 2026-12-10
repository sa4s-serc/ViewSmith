from diagrams import Cloud, Device, Document, Process, Decision, InputOutput, Output
from diagrams.programming.language import C, Cpp
from diagrams.programming.framework import Strategy, Adapter, Facade
from diagrams.onprem.container import Docker

class TaymindisFcgiFunctionArchitecture:
    def __init__(self):
        # Define the diagram container
        self.diagram = Cloud("Taymindis_fcgi-function Framework Architecture")
        
        # 1. External Context & Web Server
        self.diagram.add(InputOutput("Nginx/Apache"), label="Upstream Web Server", color="#e0e0e0", shape="cube")
        
        # 2. Core Application Components
        self.diagram.add(Document("ffunc.h"), label="API Definition", color="#333", shape="book", style="bold")
        self.diagram.add(Document("ffunc.c"), label="Implementation Logic", color="#333", shape="book", style="bold")
        self.diagram.add(Device("ffunc_config_t"), label="Configuration Aggregator", color="#d4a017", shape="cylinder")
        self.diagram.add(Device("ffunc_session_t"), label="Session Manager", color="#d4a017", shape="cylinder")
        
        # 3. Runtime & Infrastructure
        self.diagram.add(Device("Thread Pool"), label="Worker Threads", color="#4682b4", shape="server")
        self.diagram.add(Device("Custom Allocator"), label="ffunc_pool", color="#4682b4", shape="server")
        self.diagram.add(Device("Mutex"), label="Synchronization Primitives", color="#4682b4", shape="server")
        self.diagram.add(Device("Dynamic Loader"), label="dlopen/dlsym", color="#8b4513", shape="server")
        
        # 4. Handler Layer (Strategy Pattern)
        self.diagram.add(Process("Handler Dispatcher"), label="FCGI Handler Dispatch", color="#ff8c00", shape="box")
        self.diagram.add(Process("Body Reader"), label="Smart Body Reader", color="#ff8c00", shape="box")
        self.diagram.add(Decision("Match Handler?"), label="Route Fallback", color="#cd7f32", shape="diamond")
        
        # 5. Deployment Context
        self.diagram.add(Docker("Docker Container"), label="Containerized Deployment", color="#666666", shape="cloud")
        
        # 6. Abstract Base Classes (Design Patterns)
        self.diagram.add(Strategy("ffunc_read_body_ptr"), label="Strategy Pattern", color="#faebd7", shape="rectangle")
        self.diagram.add(Adapter("fcgiapp.h"), label="Adapter Pattern", color="#faebd7", shape="rectangle")
        self.diagram.add(Facade("ffunc_macros"), label="Facade Pattern", color="#faebd7", shape="rectangle")
        
        # Add Connections (Relationships)
        
        # Request Flow
        self.diagram.add(InputOutput("Nginx/Apache").to(Handler Dispatcher("Handler Dispatcher")))
        self.diagram.add(Handler Dispatcher("Handler Dispatcher").to(Decision("Match Handler?")))
        self.diagram.add(Decision("Match Handler?").to(Process("Body Reader")))
        self.diagram.add(Decision("Match Handler?").to(Process("ffunc_direct_consume")))
        self.diagram.add(Process("Body Reader").to(Output("Response Sent")))
        
        # Component Relationships
        self.diagram.add(Device("ffunc_config_t").to(Device("ffunc_session_t")))
        self.diagram.add(Device("ffunc_session_t").to(Device("Thread Pool")))
        self.diagram.add(Device("ffunc_session_t").to(Device("Custom Allocator")))
        self.diagram.add(Device("Dynamic Loader").to(Device("ffunc_config_t")))
        self.diagram.add(Device("Thread Pool").to(Device("Mutex")))
        self.diagram.add(Device("Thread Pool").to(Handler Dispatcher("Handler Dispatcher")))
        self.diagram.add(Handler Dispatcher("Handler Dispatcher").to(Device("Dynamic Loader")))
        self.diagram.add(Device("Custom Allocator").to(Handler Dispatcher("Handler Dispatcher")))
        self.diagram.add(Document("ffunc.h").to(Device("ffunc_session_t")))
        self.diagram.add(Document("ffunc.c").to(Device("Dynamic Loader")))
        self.diagram.add(Device("ffunc_config_t").to(Strategy("ffunc_read_body_ptr")))
        
        # Deployment Context
        self.diagram.add(Docker("Docker Container").to(Device("ffunc_session_t")))
        self.diagram.add(Docker("Docker Container").to(Device("Thread Pool")))
        
        # Render the diagram
        self.diagram.show("Taymindis_fcgi_arch_view.png")

if __name__ == "__main__":
    TaymindisFcgiFunctionArchitecture()