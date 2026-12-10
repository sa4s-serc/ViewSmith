from diagrams import Cluster, Diagram, Edge
from diagrams.programming.language import Cpp
from diagrams.onprem.compute import Container
from diagrams.onprem.database import Graphml
from diagrams.onprem.network import LoadBalancing
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.database import Sqlite

with Diagram("FluxSurfer: Quantum System Simulation Architecture", show=False, direction=Direction.TOP_TO_BOTTOM):
    with Cluster("Client Layer"):
        client = Container("Client Tools")
        analysis = Container("Analysis Scripts")
        quantities = Sqlite("Data Parsing")
        plotting = Sqlite("Visualization")
        binary_util = Sqlite("State Decoding")

    with Cluster("Core Simulation Engine"):
        experiment = Container("Experiment Manager")
        solver_abstraction = Container("Solver Interface")
        quantum_system = Container("QuantumSystem")
        state = Container("State Class")
        edge = Container("Edge Class")
        physics = Container("Physics Formulas")

    with Cluster("Numerical Methods"):
        ode_fixed = Container("Euler Forward")
        ode_adaptive = Container("Richardson Solver")
        wanderer = Container("Monte-Carlo Wanderer")

    with Cluster("Data Persistence"):
        graphml_storage = Graphml("GraphML Output")
        json_meta = Sqlite("JSON Metadata")

    with Cluster("Infrastructure"):
        server = Container("Compute Server")
        load_balancer = LoadBalancing("Load Balancer")
        cache = Sqlite("Lazy Cache")

    # Client to Core
    client >> experiment
    analysis << client

    # Core Logic Connections
    experiment >> solver_abstraction
    experiment >> quantum_system
    experiment >> parallelization = Container("Parallel Pool")
    
    solver_abstraction >> ode_fixed
    solver_abstraction >> ode_adaptive
    solver_abstraction >> wanderer

    # Quantum System Internals
    quantum_system >> state
    quantum_system >> edge
    quantum_system >> physics
    edge >> state
    
    # Physics & State Logic
    physics >> edge
    cache << edge  # Lazy Evaluation Cache
    state << cache

    # Data Persistence
    quantum_system >> graphml_storage
    graphml_storage >> analysis  # Read back for tools
    experiment >> json_meta

    # Infrastructure
    client << load_balancer
    load_balancer >> server
    server >> experiment
    prometheus << experiment
    prometheus >> client

    from diagrams import Direction