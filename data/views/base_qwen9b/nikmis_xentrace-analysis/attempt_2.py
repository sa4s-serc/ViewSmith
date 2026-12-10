from diagrams import Diagram, Cluster
from diagrams.programming.language import Python, C
from diagrams.onprem.database import Database
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.os import Linux
from diagrams.generic.network import Tcp, Udp, Http
from diagrams.generic.virtualization import Xen
from diagrams import Direction

with Diagram("Xentrace-Analysis: Modular Framework Architecture", show_owner=True, direction="TB"):
    
    # Execution Environment (Supervisor Pattern)
    with Cluster("Execution Environment (Fork-Exec)"):
        supervisor = Linux("Supervisor (xa)")
        trace_generator = Linux("Trace Generator (xentrace)")
        guest_os = Xen("Guest OS")
        hypervisor = Xen("Xen Hypervisor")
        
    # Input Source
    trace_file = Database("Trace Log (.out)")
    
    # Core Engine (Producer)
    with Cluster("Core Engine (Producer)"):
        reader_engine = C("Reader Engine") << "src/Reader.c"
        cpu_list = C("CpuList Manager") << "src/CpuList.c"
        event_parser = C("Event Parser") << "src/Event.c"
        event_handler = C("Event Handler") << "src/EventHandler.c"
        
    # Analysis Plugin System (Consumers/Strategy Pattern)
    with Cluster("Analysis Plugin System (Strategy Pattern)"):
        cpu_util = Python("CPU Utilization")
        cpu_wait = Python("Scheduling Latency")
        blk_io = Python("Disk I/O Queues")
        xen_stats = Python("Xen Statistics")
        lost_records = Python("Lost Records Handler")
        trap_example = Python("Trap Example")
        
    # Output & Monitoring
    with Cluster("Outputs & Monitoring"):
        stats_output = Database("Statistics (.dat)")
        metrics_store = Prometheus("Metrics Store")
        visual_report = Database("Visual Report")
        
    # Data Flow: Execution & Generation
    supervisor >> Tcp("Fork/Exec Command") << trace_generator
    supervisor >> Tcp("Trace Filename") << trap_example
    trace_generator >> Udp("Trace Stream") >> hypervisor
    hypervisor >> Udp("Guest Activity") << guest_os
    guest_os >> Udp("Raw Events") >> trace_file
    
    # Data Flow: Core Engine Processing
    trace_file >> Http("Binary Trace Data") >> reader_engine
    reader_engine >> Udp("Parsed Events") >> cpu_list
    reader_engine >> Udp("Parsed Events") >> event_parser
    
    # Plugin Registration & Invocation
    reader_engine >> Tcp("Register Handlers") >> event_handler
    event_handler << Tcp("Handler List") >> reader_engine
    
    # Event Dispatching (Producer-Consumer)
    reader_engine >> Udp("Dispatch Event") >> cpu_util
    reader_engine >> Udp("Dispatch Event") >> cpu_wait
    reader_engine >> Udp("Dispatch Event") >> blk_io
    reader_engine >> Udp("Dispatch Event") >> xen_stats
    reader_engine >> Udp("Dispatch Event") >> lost_records
    reader_engine >> Udp("Dispatch Event") >> trap_example
    
    # Plugin Internal Logic & Data Processing
    cpu_util >> Tcp("Utilize Time") >> cpu_list
    cpu_wait >> Tcp("Binning Histograms") >> stats_output
    blk_io >> Tcp("State Machine Logic") >> stats_output
    xen_stats >> Tcp("Aggregate Counts") >> stats_output
    lost_records >> Tcp("Detect Gaps") >> lost_records
    
    # Final Output Generation
    stats_output >> Tcp("Write Results") << visual_report
    visual_report >> Tcp("Final Stats") << metrics_store

with Diagram("Xentrace-Analysis: Modular Framework Architecture (Detailed View)", show_owner=True, direction="TB"):
    
    # Core Logic
    with Cluster("Core Engine Logic"):
        reader_engine = C("Reader Engine") << "src/Reader.c"
        cpu_list = C("CpuList Manager") << "src/CpuList.c"
        event_parser = C("Event Parser") << "src/Event.c"
        event_handler = C("Event Handler") << "src/EventHandler.c"
        
    # Plugins
    with Cluster("Analysis Plugins (Strategy Pattern)"):
        cpu_util = Python("CPU Utilization")
        cpu_wait = Python("Scheduling Latency")
        blk_io = Python("Disk I/O Queues")
        xen_stats = Python("Xen Statistics")
        lost_records = Python("Lost Records Handler")
        trap_example = Python("Trap Example")
        
    # Execution
    with Cluster("Execution Model"):
        supervisor = Linux("Supervisor (xa)")
        trace_gen = Linux("Trace Generator (xentrace)")
        
    # Flow
    trace_gen >> Tcp("Fork") << supervisor
    supervisor >> Tcp("Command") << trace_gen
    trace_gen >> Tcp("Generate Trace") >> cpu_list
    cpu_list >> Tcp("Active CPUs") >> reader_engine
    reader_engine >> Tcp("Parse Events") >> event_parser
    event_parser >> Tcp("Dispatch Handlers") >> event_handler
    event_handler >> Tcp("Invoke Handlers") >> cpu_util
    event_handler >> Tcp("Invoke Handlers") >> cpu_wait
    event_handler >> Tcp("Invoke Handlers") >> blk_io
    event_handler >> Tcp("Invoke Handlers") >> xen_stats
    event_handler >> Tcp("Invoke Handlers") >> lost_records
    event_handler >> Tcp("Invoke Handlers") >> trap_example
    cpu_util >> Tcp("Output Stats") >> stats_output
    cpu_wait >> Tcp("Output Stats") >> stats_output
    blk_io >> Tcp("Output Stats") >> stats_output
    xen_stats >> Tcp("Output Stats") >> stats_output
    lost_records >> Tcp("Output Stats") >> stats_output
    trap_example >> Tcp("Output Stats") >> stats_output
    stats_output >> Tcp("Visualize") << visual_report

from diagrams import Diagram, Cluster
from diagrams.programming.language import Python, C
from diagrams.onprem.database import Database
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.os import Linux
from diagrams.generic.network import Tcp, Udp, Http
from diagrams.generic.virtualization import Xen
from diagrams import Direction

with Diagram("Xentrace-Analysis: Modular Framework Architecture", show_owner=True, direction="TB"):
    
    # Execution Environment (Supervisor Pattern)
    with Cluster("Execution Environment (Fork-Exec)"):
        supervisor = Linux("Supervisor (xa)")
        trace_generator = Linux("Trace Generator (xentrace)")
        guest_os = Xen("Guest OS")
        hypervisor = Xen("Xen Hypervisor")
        
    # Input Source
    trace_file = Database("Trace Log (.out)")
    
    # Core Engine (Producer)
    with Cluster("Core Engine (Producer)"):
        reader_engine = C("Reader Engine") << "src/Reader.c"
        cpu_list = C("CpuList Manager") << "src/CpuList.c"
        event_parser = C("Event Parser") << "src/Event.c"
        event_handler = C("Event Handler") << "src/EventHandler.c"
        
    # Analysis Plugin System (Consumers/Strategy Pattern)
    with Cluster("Analysis Plugin System (Strategy Pattern)"):
        cpu_util = Python("CPU Utilization")
        cpu_wait = Python("Scheduling Latency")
        blk_io = Python("Disk I/O Queues")
        xen_stats = Python("Xen Statistics")
        lost_records = Python("Lost Records Handler")
        trap_example = Python("Trap Example")
        
    # Output & Monitoring
    with Cluster("Outputs & Monitoring"):
        stats_output = Database("Statistics (.dat)")
        metrics_store = Prometheus("Metrics Store")
        visual_report = Database("Visual Report")
        
    # Data Flow: Execution & Generation
    supervisor >> Tcp("Fork/Exec Command") << trace_generator
    supervisor >> Tcp("Trace Filename") << trap_example
    trace_generator >> Udp("Trace Stream") >> hypervisor
    hypervisor >> Udp("Guest Activity") << guest_os
    guest_os >> Udp("Raw Events") >> trace_file
    
    # Data Flow: Core Engine Processing
    trace_file >> Http("Binary Trace Data") >> reader_engine
    reader_engine >> Udp("Parsed Events") >> cpu_list
    reader_engine >> Udp("Parsed Events") >> event_parser
    
    # Plugin Registration & Invocation
    reader_engine >> Tcp("Register Handlers") >> event_handler
    event_handler << Tcp("Handler List") >> reader_engine
    
    # Event Dispatching (Producer-Consumer)
    reader_engine >> Udp("Dispatch Event") >> cpu_util
    reader_engine >> Udp("Dispatch Event") >> cpu_wait
    reader_engine >> Udp("Dispatch Event") >> blk_io
    reader_engine >> Udp("Dispatch Event") >> xen_stats
    reader_engine >> Udp("Dispatch Event") >> lost_records
    reader_engine >> Udp("Dispatch Event") >> trap_example
    
    # Plugin Internal Logic & Data Processing
    cpu_util >> Tcp("Utilize Time") >> cpu_list
    cpu_wait >> Tcp("Binning Histograms") >> stats_output
    blk_io >> Tcp("State Machine Logic") >> stats_output
    xen_stats >> Tcp("Aggregate Counts") >> stats_output
    lost_records >> Tcp("Detect Gaps") >> lost_records
    
    # Final Output Generation
    stats_output >> Tcp("Write Results") << visual_report
    visual_report >> Tcp("Final Stats") << metrics_store