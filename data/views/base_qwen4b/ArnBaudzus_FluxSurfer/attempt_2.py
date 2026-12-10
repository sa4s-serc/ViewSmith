import diagrams
from diagrams import Cluster, Cloud, Node, Edge
from diagrams.generic.application import Application, Library
from diagrams.programming.language import Cpp, Python
from diagrams.programming.framework import Microservice
from diagrams.programming.flowchart import StartEnd, Loop, Decision

# Define Custom Node Styles
class CppNode(Node):
    color = "#555555"
    shape = "box"
    fill = "#f5f5f5"
    style = "filled"
    font_color = "black"

class PythonNode(Node):
    color = "#3776AB"
    shape = "cylinder"
    fill = "#e1f5fe"
    style = "filled"

# Define Components based on Metadata
# Core Logic (C++)
quantum_system = CppNode("QuantumSystem", 
    label="QuantumSystem\n(Physics Layer)\n(code/quantum_system_code.cpp)", 
    shape="box", 
    fill="#f5f5f5", 
    style="filled",
    font_color="black")

solver_interface = CppNode("Solver Interface", 
    label="Solver Interface\n(Strategy Pattern)\n(code/dataSet_and_Solver.cpp)", 
    shape="box", 
    fill="#f5f5f5", 
    style="filled",
    font_color="black")

ode_solvers = CppNode("ODE Solvers", 
    label="ODE Solvers\n(FixedStep, Adaptive)\n(code/ode_solvers.cpp)", 
    shape="box", 
    fill="#f5f5f5", 
    style="filled",
    font_color="black")

wanderer = CppNode("Monte Carlo Wanderer", 
    label="Monte Carlo Wanderer\n(code/wanderer_code.cpp)", 
    shape="box", 
    fill="#f5f5f5", 
    style="filled",
    font_color="black")

parallel_processor = CppNode("Parallel Processing", 
    label="Experiment Class\n(Workflow Layer)\n(code/parallel_processing_code.cpp)", 
    shape="box", 
    fill="#f5f5f5", 
    style="filled",
    font_color="black")

physical_constants = CppNode("Physical Formulas", 
    label="Fermi-Dirac, Constants\n(code/physicalFormulas.cpp)", 
    shape="box", 
    fill="#f5f5f5", 
    style="filled",
    font_color="black")

# Tools (Python)
plotter = PythonNode("Python Tools", 
    label="Data Visualization & Analysis\n(binaryNumberUtility.py, plotChargeCurve.py)", 
    shape="cylinder")

data_export = Node("Data Persistence", 
    label="GraphML Export & CSV\n(graph topology + time series)", 
    shape="database", 
    fill="#fff3cd", 
    style="filled")

# Infrastructure/External
linux_env = Cloud("Hardware/Environment", 
    label="Linux Environment\n(G++, OpenMP, Armadillo, jsoncpp)", 
    width=100, 
    height=50, 
    style="filled", 
    fill="#e0f7fa")

# Define Relationships
# Core Logic Structure
# ODE Solvers and Wanderer implement the Solver Interface (Strategy Pattern)
Edge(ode_solvers, solver_interface, label="Implements", style="dashed", direction="OR")
Edge(wanderer, solver_interface, label="Implements", style="dashed", direction="OR")

# Quantum System defines the abstract base and manages state (Factory)
Edge(quantum_system, solver_interface, label="Invokes", style="dotted", direction="OR")

# Physical constants are used by the Quantum System
Edge(quantum_system, physical_constants, label="Uses", style="dashed")

# Workflow Structure
# Experiment (Parallel Processor) orchestrates solvers and interfaces quantum system
Edge(parallel_processor, quantum_system, label="Instantiates")
Edge(parallel_processor, ode_solvers, label="Orchestrates", style="dashed", direction="OR")
Edge(parallel_processor, wanderer, label="Orchestrates", style="dashed", direction="OR")
Edge(parallel_processor, solver_interface, label="Uses", style="dashed")

# Execution Flow
# Quantum System and Solvers are fed into the Parallel Processor
# Data flows from simulation to export
Edge(quantum_system, parallel_processor, style="dotted", label="Data")
Edge(ode_solvers, parallel_processor, style="dotted", label="Results")
Edge(wanderer, parallel_processor, style="dotted", label="Results")

# Data Flow
Edge(parallel_processor, data_export, label="Exports", style="dashed")

# External Dependencies (Runtime Environment)
Edge(quantum_system, linux_env, style="dashed", label="Requires")
Edge(ode_solvers, linux_env, style="dashed", label="Requires")
Edge(wanderer, linux_env, style="dashed", label="Requires")
Edge(parallel_processor, linux_env, style="dashed", label="Requires")

# Visualization
diagram = Diagram("ArnBaudzus_FluxSurfer Architecture", show_labels=True)
diagram += linux_env
diagram += quantum_system
diagram += solver_interface
diagram += ode_solvers
diagram += wanderer
diagram += parallel_processor
diagram += physical_constants
diagram += plotter
diagram += data_export

diagram.write_png(filename="arnbaudzus_fluxsurfer_architecture_view.png", resolution=120)