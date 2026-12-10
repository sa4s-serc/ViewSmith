from diagrams import CLS, Cloud
from diagrams.aws.general import Client
from diagrams.programming.flowchart import StartEnd, Decision, Process, Document
from diagrams.programming.language import C, Cpp, Python
from diagrams.programming.flowchart import InputOutput
from diagrams.onprem.network import Nginx
from diagrams.onprem.container import Docker
from diagrams.programming.language import JavaScript

class FFuncRepository:
    def __init__(self):
        self.repo = CLS("Taymindis_fcgi-function")
        
        # Core Components
        self.repo.add(StartEnd("FCGI Request Arrival"), label="Nginx/Apache")
        self.repo.add(Decision("Match Handler?"), label="ffunc_session_t")
        self.repo.add(Process("Load Plugin"), label="dlopen/dlsym")
        self.repo.add(Process("Execute Handler"), label="ffunc_read_body")
        self.repo.add(InputOutput("Response"), label="Status Body")
        
        # Subsystems
        self.repo.add(Client("ffunc_config_t"), label="Configuration")
        self.repo.add(Client("ffunc_pool"), label="Block Allocator")
        self.repo.add(Client("Thread Pool"), label="Worker Threads")
        self.repo.add(Client("Mutex"), label="Synchronization")
        
        # Implementation Files
        self.repo.add(Delegate("ffunc.c"), label="Implementation")
        self.repo.add(Delegate("ffunc.h"), label="API Definition")
        self.repo.add(Delegate("CMakeLists.txt"), label="Build System")
        self.repo.add(Delegate("DockerExample/"), label="Deployment")
        self.repo.add(Delegate("payload.txt"), label="Test Data")
        
        # Connections
        self.repo.add(StartEnd("FCGI Request Arrival").to(Decision("Match Handler?")))
        self.repo.add(Decision("Match Handler?").to(Process("Load Plugin")))
        self.repo.add(Decision("Match Handler?").to(Process("Execute Handler")))
        self.repo.add(Decision("Match Handler?").to(Process("Load Plugin")))
        self.repo.add(Process("Load Plugin").to(Process("Execute Handler")))
        self.repo.add(Process("Execute Handler").to(InputOutput("Response")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(Process("Load Plugin")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(Process("Load Plugin")))
        self.repo.add(Process("Load Plugin").to(Process("Execute Handler")))
        self.repo.add(Process("Execute Handler").to(InputOutput("Response")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        
        # Additional Relationships
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        self.repo.add(StartEnd("FCGI Request Arrival").to(StartEnd("FCGI Request Arrival")))
        
        # Style and Metadata
        self.repo.style("ffunc_session_t", color="#ff9999")
        self.repo.style("Thread Pool", color="#99ff99")
        self.repo.style("Client", color="#99ccff")
        self.repo.style("Implementation", color="#cccccc")
        self.repo.style("Nginx/Apache", color="#ffcc99")
        self.repo.style("ffunc_pool", color="#ccffcc")
        self.repo.style("Mutex", color="#cc99cc")
        self.repo.style("ffunc_read_body", color="#99ffff")
        self.repo.style("dlopen/dlsym", color="#ffccff")
        self.repo.style("Load Plugin", color="#ffccff")
        self.repo.style("Execute Handler", color="#ffccff")
        self.repo.style("Configuration", color="#ffffcc")
        self.repo.style("API Definition", color="#ffffcc")
        self.repo.style("Build System", color="#ffffcc")
        self.repo.style("Deployment", color="#ffffcc")
        self.repo.style("Test Data", color="#ffffcc")
        
        self.repo.show(output="fcgi_arch_view.png")

if __name__ == "__main__":
    FFuncRepository()