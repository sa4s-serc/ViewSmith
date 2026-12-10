from diagrams import Cluster, Diagram, Edge
from diagrams.programming.language import Cpp
from diagrams.onprem.compute import Container
from diagrams.onprem.database import Graphml
from diagrams.onprem.network import LoadBalancing
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.database import Sqlite
from diagrams.programming import Python
from diagrams.onprem.queue import Rabbitmq

with Diagram("FluxSurfer: Quantum System Simulation Architecture", show=False, direction=Direction.TOP_TO_BOTTOM):
    # Client & Analysis Tools Layer
    with Cluster("Client & Analysis Tools"):
        python_scripts = Python("Analysis Scripts")
        script_json = Sqlite("JSON Metadata Reader")
        script_graphml = Graphml("GraphML Parser")
        plotting_tools = Python("Visualization Tools")

    # Core Simulation Engine Layer
    with Cluster("Core Simulation Engine"):
        experiment_mgr = Container("Experiment Manager")
        solver_interface = Container("Solver Interface")
        quantum_system = Container("QuantumSystem")
        state_class = Container("State Class")
        edge_class = Container("Edge Class")
        physics_formulas = Container("Physics Formulas")

    # Numerical Methods Layer
    with Cluster("Numerical Methods"):
        ode_fixed = Container("Euler Forward")
        ode_adaptive = Container("Richardson Solver")
        monte_carlo = Container("Monte-Carlo Wanderer")

    # Data Persistence Layer
    with Cluster("Data Persistence"):
        graphml_storage = Graphml("GraphML Output")
        lazy_cache = Sqlite("Lazy Evaluation Cache")

    # Infrastructure Layer
    with Cluster("Infrastructure"):
        compute_server = Container("Compute Server")
        threading_pool = Rabbitmq("Thread Pool / Mutex Queue")

    # Client to Core Connections
    python_scripts >> experiment_mgr
    script_graphml >> plotting_tools

    # Core Logic Connections
    experiment_mgr >> solver_interface
    experiment_mgr >> quantum_system
    experiment_mgr >> threading_pool  # Parallel Processing

    solver_interface >> ode_fixed
    solver_interface >> ode_adaptive
    solver_interface >> monte_carlo

    # Quantum System Internals
    quantum_system >> state_class
    quantum_system >> edge_class
    quantum_system >> physics_formulas
    edge_class >> state_class

    # Physics & State Logic (Lazy Evaluation)
    physics_formulas >> edge_class
    edge_class >> lazy_cache  # Cache probability weights
    state_class << lazy_cache  # State depends on cached weights

    # Data Persistence
    quantum_system >> graphml_storage
    graphml_storage >> script_graphml  # Read back for tools
    experiment_mgr >> script_json

    # Infrastructure & Monitoring
    compute_server >> experiment_mgr
    threading_pool >> experiment_mgr
    Prometheus("Prometheus") << experiment_mgr  # Monitoring Metrics
    plotting_tools << Python("Visualization Output")