import diagrams
from diagrams import Cluster, Cloud, Node, Edge
from diagrams.generic.application import Application, Library
from diagrams.programming.language import Cpp, Python
from diagrams.programming.framework import Microservice
from diagrams.aws.cloud import Serverless
from diagrams.programming.flowchart import StartEnd, Loop, Decision

# Define Custom Styles for C++ Core
class CppStyle(Node):
    color = "#555555"
    shape = "box"
    fill = "#f5f5f5"
    style = "filled"

    def __init__(self, label, **kwargs):
        super().__init__(label, **kwargs)

    def draw(self, cx, cy, width, height):
        # Custom drawing not supported in standard diagrams library, falling back to standard node styling
        return super().draw(cx, cy, width, height)

# Define Components
# Core Logic (C++)
quantum_system = CppStyle("QuantumSystem", label="QuantumSystem\n(Physics Layer)\n(code/quantum_system_code.cpp)")
solver_interface = CppStyle("Solver Interface", label="Solver Interface\n(Strategy Pattern)\n(code/dataSet_and_Solver.cpp)")
ode_solvers = CppStyle("ODE Solvers", label="ODE Solvers\n(FixedStep, Adaptive)\n(code/ode_solvers.cpp)")
wanderer = CppStyle("Monte Carlo Wanderer", label="Monte Carlo Wanderer\n(code/wanderer_code.cpp)")
parallel_processor = CppStyle("Parallel Processing", label="Experiment Class\n(Workflow Layer)\n(code/parallel_processing_code.cpp)")
physical_constants = CppStyle("Physical Formulas", label="Fermi-Dirac, Constants\n(code/physicalFormulas.cpp)")

# Tools (Python)
plotter = Node("Python Tools", label="Data Visualization & Analysis\n(binaryNumberUtility.py, plotChargeCurve.py)", shape="cylinder")
data_export = Node("Data Persistence", label="GraphML Export & CSV\n(graph topology + time series)")

# Infrastructure/External
cloud = Cloud("Hardware/Environment", label="Linux Environment\n(G++, OpenMP, Armadillo, jsoncpp)", width=80, height=80, style="filled", fill="#e0f7fa")

# Define Relationships
# Core Logic Structure
quantum_system --> solver_interface
ode_solvers --> solver_interface
wanderer --> solver_interface
quantum_system --> physical_constants

# Workflow Structure
parallel_processor --> quantum_system
parallel_processor --> ode_solvers
parallel_processor --> wanderer
parallel_processor --> data_export

# Data Flow
quantum_system --> parallel_processor
ode_solvers --> parallel_processor
wanderer --> parallel_processor

# External Dependencies
quantum_system --> cloud
ode_solvers --> cloud
wanderer --> cloud
parallel_processor --> cloud

# Visualization
diagram = Cloud("ArnBaudzus_FluxSurfer Architecture", height=5)
diagram += cloud
diagram += quantum_system
diagram += solver_interface
diagram += ode_solvers
diagram += wanderer
diagram += parallel_processor
diagram += physical_constants
diagram += plotter
diagram += data_export

diagram += Edge(quantum_system, solver_interface, style="dashed")
diagram += Edge(ode_solvers, solver_interface, label="Implements", style="dashed")
diagram += Edge(wanderer, solver_interface, label="Implements", style="dashed")
diagram += Edge(quantum_system, physical_constants, style="dashed")
diagram += Edge(parallel_processor, quantum_system, label="Instantiates")
diagram += Edge(parallel_processor, ode_solvers, label="Orchestrates")
diagram += Edge(parallel_processor, wanderer, label="Orchestrates")
diagram += Edge(parallel_processor, data_export, label="Exports")
diagram += Edge(quantum_system, parallel_processor, style="dotted")
diagram += Edge(ode_solvers, parallel_processor, style="dotted")
diagram += Edge(wanderer, parallel_processor, style="dotted")
diagram += Edge(quantum_system, cloud, style="dashed")
diagram += Edge(ode_solvers, cloud, style="dashed")
diagram += Edge(wanderer, cloud, style="dashed")
diagram += Edge(parallel_processor, cloud, style="dashed")
diagram += Edge(plotter, data_export, label="Consumes")

diagram.write_png(filename="arnbaudzus_fluxsurfer_architecture_view.png", resolution=120)