from diagrams import Diagram, Cluster
from diagrams.generic.os import Linux, Unix
from diagrams.generic.virtualization import Xen_Hypervisor, VirtualMachine
from diagrams.programming.language import C, Python
from diagrams.onprem.database import Database
from diagrams.onprem.network import Tcp, Udp, File
from diagrams.onprem.queue import Kafka
from diagrams.generic.network import Http
from diagrams import Direction

with Diagram("Xentrace-Analysis: Modular Framework Architecture", show_label=True, direction=Direction.TOP_BOTTOM, ratio="1.2,0.8,0.8,0.8"):
    
    # --- Execution Environment ---
    with Cluster("Execution Environment (Fork-Exec)", fillcolor="#f0f0f0", style="rounded"):
        supervisor = Linux("Supervisor (xa)")
        trace_gen = Unix("Trace Generator (xentrace)")
        
        # Isolated Analysis Process
        with Cluster("Analysis Process (Child)"):
            # Input
            trace_input = File("Trace Log (.out)")
            
            # Core Engine (Producer)
            with Cluster("Core Engine (Producer)", fillcolor="#e6f7ff", style="rounded"):
                reader_engine = C("Reader Engine")
                cpu_list_mgr = C("CpuList Manager")
                event_parser = C("Event Parser")
                event_handler = C("Event Handler")
                
            # Analysis Plugins (Consumers/Strategy)
            with Cluster("Analysis Plugins (Strategy Pattern)", fillcolor="#fff4e6", style="rounded"):
                cpu_util = Python("CPU Utilization")
                cpu_wait = Python("Scheduling Latency")
                blk_io = Python("Disk I/O Queues")
                xen_stats = Python("Xen Statistics")
                lost_records = Python("Lost Records Handler")
                trap_example = Python("Trap Example")
                
            # Output
            with Cluster("Output & Stats", fillcolor="#e6ffe6", style="rounded"):
                stats_db = Database("Statistics (.dat)")
                final_report = Database("Final Report")
                
    # --- External System ---
    with Cluster("Virtualized Workload", fillcolor="#f0f0f0", style="rounded"):
        guest_os = VirtualMachine("Guest OS")
        # Xen Hypervisor layer
        hypervisor_layer = Xen_Hypervisor("Xen Hypervisor")
        
    # --- Data Flows ---
    
    # 1. Execution Flow (Supervisor)
    supervisor >> Tcp("Fork/Exec Command") << trace_gen
    supervisor >> Tcp("Trace Filename") << trap_example
    
    # 2. Trace Generation Flow
    trace_gen >> Udp("Trace Stream") >> hypervisor_layer
    hypervisor_layer >> Udp("Guest Activity") << guest_os
    guest_os >> Udp("Raw Events") >> trace_input
    
    # 3. Core Engine Processing Flow
    trace_input >> Http("Binary Trace Data") >> reader_engine
    reader_engine >> Udp("Parsed Events") >> cpu_list_mgr
    reader_engine >> Udp("Parsed Events") >> event_parser
    reader_engine >> Tcp("Register Handlers") >> event_handler
    event_handler << Tcp("Handler List") >> reader_engine
    
    # 4. Event Dispatching (Producer-Consumer)
    # The Reader Engine dispatches to all registered plugins
    reader_engine >> Udp("Dispatch Event") >> cpu_util
    reader_engine >> Udp("Dispatch Event") >> cpu_wait
    reader_engine >> Udp("Dispatch Event") >> blk_io
    reader_engine >> Udp("Dispatch Event") >> xen_stats
    reader_engine >> Udp("Dispatch Event") >> lost_records
    reader_engine >> Udp("Dispatch Event") >> trap_example
    
    # 5. Plugin Internal Logic
    cpu_util >> Tcp("Utilize Time") >> cpu_list_mgr
    cpu_wait >> Tcp("Binning Histograms") >> stats_db
    blk_io >> Tcp("State Machine Logic") >> stats_db
    xen_stats >> Tcp("Aggregate Counts") >> stats_db
    lost_records >> Tcp("Detect Gaps") >> lost_records
    
    # 6. Final Output
    stats_db >> Tcp("Write Results") << final_report
    final_report >> Tcp("Final Stats") << supervisor