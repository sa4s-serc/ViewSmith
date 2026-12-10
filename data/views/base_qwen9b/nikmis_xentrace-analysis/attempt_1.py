from diagrams import Diagram, Cluster
from diagrams.programming.language import Python
from diagrams.onprem.database import Database
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.os import Linux
from diagrams.generic.network import Tcp, Udp, Http
from diagrams import Direction

with Diagram("Xentrace-Analysis: Modular Framework Architecture", show_owner=True):
    
    # Core Infrastructure
    with Cluster("Core Engine (Reader/CpuList)"):
        reader = Python("Reader Engine") << "src/Reader.c"
        cpu_list = Python("CpuList Manager") << "src/CpuList.c"
        event_parsing = Python("Event Parser") << "src/Event.c"
        event_handler = Python("Event Handler") << "src/EventHandler.c"
        
    # Input Source
    trace_file = Database("Trace Log (.out)")
    
    # Plugin System (Consumers)
    with Cluster("Analysis Plugin System (Strategy Pattern)"):
        cpu_util = Python("CPU Utilization")
        cpu_wait = Python("Scheduling Latency")
        blk_io = Python("Disk I/O Queues")
        xen_stats = Python("Xen Statistics")
        lost_records = Python("Lost Records Handler")
        trap_example = Python("Trap Example")
        
    # Output & Monitoring
    with Cluster("Outputs & Visualization"):
        stats_output = Database("Statistics (.dat)")
        metrics_store = Prometheus("Metrics Store")
        visualization = Database("Visual Report")
        
    # External World
    with Cluster("Execution Environment"):
        supervisor = Linux("Supervisor (xa)")
        trace_gen = Linux("Trace Generator (xentrace)")
        xen_hypervisor = Database("Xen Hypervisor")
        guest_os = Database("Guest OS")
        
    # Data Flow Connections
    trace_file >> Http("Binary Trace Data") >> reader
    reader >> Udp("Parsed Events") >> cpu_list
    reader >> Udp("Parsed Events") >> event_parsing
    
    # Plugin Registration and Invocation
    reader >> Kafka("Registered Handler List") << event_handler
    reader >> Kafka("Event Dispatch") >> cpu_util
    reader >> Kafka("Event Dispatch") >> cpu_wait
    reader >> Kafka("Event Dispatch") >> blk_io
    reader >> Kafka("Event Dispatch") >> xen_stats
    reader >> Kafka("Event Dispatch") >> lost_records
    reader >> Kafka("Event Dispatch") >> trap_example
    
    # Plugin Outputs
    cpu_util >> visualization
    cpu_wait >> visualization
    blk_io >> stats_output
    xen_stats >> stats_output
    lost_records >> visualization
    trap_example >> visualization
    
    # Execution Model (Fork-Exec)
    supervisor >> Tcp("Fork/Exec Command") << trace_gen
    supervisor >> Tcp("Trace Filename") << trap_example
    trace_gen >> Udp("Trace Stream") >> xen_hypervisor
    xen_hypervisor >> Udp("Guest Activity") >> guest_os
    
    # Styling
    reader = reader.with_styling(shape="rectangle", fillcolor="#d1ecf1", stroke="#0c5460", stroke_width=2)
    plugin_system = PluginSystem = Python("Handler Registry") << "handler_array"
    plugin_system = plugin_system.with_styling(shape="cylinder", fillcolor="#fff3cd", stroke="#856404", stroke_width=2)