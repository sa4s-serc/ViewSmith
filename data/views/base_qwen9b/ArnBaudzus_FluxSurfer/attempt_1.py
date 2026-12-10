from diagrams import Cluster, Diagram, Edge
from diagrams.programming.language import Cpp, Python
from diagrams.onprem.container import Docker
from diagrams.onprem.database import GraphDb
from diagrams.onprem.compute import Server
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import LoadBalancer, Queue
from diagrams.onprem.monitoring import Prometheus
from diagrams.programming.framework import FastAPI
from diagrams import Direction

with Diagram("FluxSurfer: Quantum System Simulation Architecture", show=False, direction=Direction.TOP_TO_BOTTOM):
    with Cluster("Client & Tools"):
        client = Server("Client/Tools")
        fast_api = FastAPI("FastAPI Service")
        tools = Cluster("Analysis Tools")
        quantities = Python("quantities.py")
        plot = Python("plotChargeCurve.py")
        binary = Python("binaryNumberUtility.py")
        
        client >> fast_api
        fast_api >> tools
        quantities << Docker("GraphML Input")
        plot << Docker("Simulation Data")

    with Cluster("Core C++ Library"):
        experiment = Server("Experiment Manager")
        quantum_sys = Server("QuantumSystem")
        state = Server("State Class")
        edge = Server("Edge Class")
        solver = Server("Solver Interface")
        ode = Server("ODE Solvers")
        wanderer = Server("MonteCarlo Wanderer")
        parallel = Server("Parallel Processing")
        physics = Server("Physics Formulas")
        graphml = GraphDb("GraphML Storage")
        
        experiment >> quantum_sys
        quantum_sys >> state
        quantum_sys >> edge
        edge >> state
        experiment >> solver
        solver >> ode
        solver >> wanderer
        experiment >> parallel
        physics >> edge
        quantum_sys >> graphml
        state << graphml

    with Cluster("Deployment & Infrastructure"):
        load_balancer = LoadBalancer("Load Balancer")
        firewall = Firewall("Firewall")
        queue = Queue("Message Queue")
        prometheus = Prometheus("Prometheus")
        
        load_balancer >> fast_api
        firewall >> load_balancer
        queue << parallel
        prometheus << Server("Simulation Output")

    client << load_balancer
    queue >> experiment
    prometheus >> fast_api