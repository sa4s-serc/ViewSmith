import graphviz
from typing import List, Dict, Any

class ArchitectureDiagramGenerator:
    def __init__(self):
        self.graph = graphviz.Digraph('TypeScriptFlagUpgradeArchitecture', format='png')
        self.graph.attr(rankdir='TB')
        self.graph.attr('node', shape='box', style='rounded', fontname='DejaVu Sans')
        
    def add_component(self, name: str, label: str, color: str = "lightblue"):
        """Adds a component node with optional styling"""
        node_id = name.replace(" ", "_").lower()
        self.graph.node(node_id, label=label, fillcolor=color, style="rounded", fontname="DejaVu Sans")
        return node_id

    def add_subcomponent(self, parent: str, name: str, label: str, color: str = "lightcyan"):
        """Adds a subcomponent under a parent"""
        sub_id = f"{parent}_{name.replace(' ', '_').lower()}"
        self.graph.node(sub_id, label=label, fillcolor=color, style="rounded", fontname="DejaVu Sans")
        return sub_id

    def add_port(self, parent: str, port_name: str, port_label: str = "Port"):
        """Adds a port to a component"""
        port_id = f"{parent}_{port_name}"
        self.graph.node(port_id, label=port_label, shape="circle", fillcolor="lightgreen", style="filled")
        return port_id

    def add_connector(self, source: str, target: str, label: str = "", style: str = "dashed", color: str = "#333333", dir: str = "LR"):
        """Adds a connector between two nodes"""
        edge = self.graph.edge(source, target, label=label, style=style, color=color, dir=dir)
        return edge

    def add_strategy_node(self, name: str, label: str, dependencies: List[str]):
        """Adds a strategy node with dependency visualization"""
        node_id = name.replace(" ", "_").lower()
        self.graph.node(node_id, label=label, shape="diamond", fillcolor="lightyellow", style="filled", fontname="DejaVu Sans")
        for dep in dependencies:
            self.add_connector(dep, node_id, label="implements", style="dotted", color="#333333")
        return node_id

    def add_dependency_graph(self, node: str, dependencies: List[str], label: str = "Dependency Graph"):
        """Adds a dependency graph visualization"""
        self.graph.node(node, label=label, shape="box", fillcolor="lightgreen", style="filled", fontname="DejaVu Sans")
        for dep in dependencies:
            self.add_connector(node, dep, label="depends_on", style="dashed", color="#333333", dir="LR")

    def generate_diagram(self):
        """Generates the complete architecture diagram based on the summary"""
        
        # Create main components
        self.add_component("Runner", "Orchestrator", "lightgreen")
        self.add_component("CLI", "CLI Interface", "lightyellow")
        self.add_component("Parser", "Parsing & Diagnostics", "lightcyan")
        self.add_component("Filtering", "Error Detectors", "lightblue")
        self.add_component("Logic", "Manipulators", "lightgreen")
        self.add_component("IO", "Emitting", "lightyellow")
        self.add_component("Logging", "Loggers", "lightcyan")
        
        # Add orchestrator subcomponents
        self.add_subcomponent("Runner", "Lifecycle", "Execution Lifecycle", "lightgreen")
        self.add_subcomponent("Runner", "Rotation", "Rotate Array Left", "lightgreen")
        self.add_subcomponent("Runner", "Convergence", "Convergence Check", "lightgreen")
        
        # Add CLI subcomponents
        self.add_subcomponent("CLI", "ArgumentParser", "Command-Line Arguments", "lightyellow")
        self.add_subcomponent("CLI", "RunnerInstantiator", "Runner Instantiation", "lightyellow")
        
        # Add parsing subcomponents
        self.add_subcomponent("Parser", "ts-morph", "AST Library", "lightcyan")
        self.add_subcomponent("Parser", "DiagnosticExtractor", "Error/Warning Extraction", "lightcyan")
        
        # Add filtering subcomponents
        self.add_component("ProdErrorDetector", "Production Error Detector", "lightblue")
        
        # Add logic subcomponents
        self.add_strategy_node("NoImplicitAnyManipulator", "No Implicit Any Manipulator", ["Parser", "DependencyGraph"])
        self.add_strategy_node("NoImplicitReturnsManipulator", "No Implicit Returns Manipulator", ["Parser"])
        self.add_strategy_node("StrictNullChecksManipulator", "Strict Null Checks Manipulator", ["Parser"])
        self.add_strategy_node("StrictPropertyInitializationManipulator", "Strict Property Initialization Manipulator", ["Parser"])
        
        # Add dependency graph node
        self.add_dependency_graph("DependencyGraph", ["NoImplicitAnyManipulator"], "Dependency Graph")
        
        # Add IO subcomponents
        self.add_subcomponent("IO", "InPlaceEmitter", "Direct File Writing", "lightyellow")
        self.add_subcomponent("IO", "OutOfPlaceEmitter", "Dry Run Output", "lightyellow")
        
        # Add logging subcomponents
        self.add_subcomponent("Logging", "ConsoleLogger", "Standard Output", "lightcyan")
        self.add_subcomponent("Logging", "StubLogger", "Test Environment", "lightcyan")
        
        # Add utility subcomponents
        self.add_subcomponent("Logic", "CollectionsUtil", "Collection Management", "lightyellow")
        self.add_subcomponent("Logic", "ManipulatorUtil", "Safe AST Manipulation", "lightyellow")
        
        # Add golden file validation (testing)
        self.add_component("Testing", "Golden File Validation", "lightpink")
        self.add_subcomponent("Testing", "SourceFileComparer", "AST Matching", "lightpink")
        
        # Add pre-flight verification
        self.add_subcomponent("Runner", "PreFlight", "Project Verification", "lightgreen")
        
        # Create connections
        # CLI -> Runner
        self.add_connector("CLI", "Runner", "Instantiates Runner", "dashed", "#336699")
        
        # Runner -> Parser
        self.add_connector("Runner", "Parser", "Initializes", "dashed", "#336699")
        
        # Parser -> Filtering
        self.add_connector("Parser", "Filtering", "Extracts Errors", "dashed", "#336699")
        
        # Filtering -> Logic
        self.add_connector("Filtering", "Logic", "Filters to Apply", "dashed", "#336699")
        
        # Logic -> IO
        self.add_connector("Logic", "IO", "Applies Changes", "dashed", "#336699")
        
        # Logic -> Logging
        self.add_connector("Logic", "Logging", "Logs Operations", "dashed", "#336699")
        
        # IO -> Testing
        self.add_connector("IO", "Testing", "Generates Output", "dashed", "#336699")
        
        # Add internal connections within subcomponents
        self.add_connector("Runner", "Lifecycle", "Runs Iterative Loop", "solid", "#336699")
        self.add_connector("Runner", "Rotation", "Rotates Manipulators", "solid", "#336699")
        self.add_connector("Runner", "Convergence", "Checks Stability", "solid", "#336699")
        
        self.add_connector("Parser", "ts-morph", "Uses for AST", "solid", "#336699")
        
        # Add dependency connections
        self.add_connector("DependencyGraph", "NoImplicitAnyManipulator", "Provides Order", "dotted", "#336699")
        self.add_connector("DependencyGraph", "NoImplicitReturnsManipulator", "Provides Order", "dotted", "#336699")
        
        # Add pre-flight verification connection
        self.add_connector("Runner", "PreFlight", "Verifies First", "dashed", "#336699")
        
        # Add golden file validation connection
        self.add_connector("Testing", "SourceFileComparer", "Validates Output", "dashed", "#336699")
        
        # Add legend
        legend = self.graph.subgraph('legend')
        legend.attr('label', 'Legend', style='rounded', fontname='DejaVu Sans')
        legend.attr('node', shape='box', style='rounded', fontname='DejaVu Sans')
        legend.node('legend_box', label='Component', fillcolor='lightgreen', style='filled')
        legend.node('legend_sub', label='Subcomponent', fillcolor='lightcyan', style='filled')
        legend.node('legend_strat', label='Strategy', fillcolor='lightyellow', shape='diamond', style='filled')
        legend.node('legend_dep', label='Dependency', fillcolor='lightpink', style='filled')
        
        # Add title
        self.graph.title("TypeScript Flag Upgrade Architecture", fontsize="20")
        
        return self.graph.source

# Generate the diagram
generator = ArchitectureDiagramGenerator()
diagram_source = generator.generate_diagram()
print(diagram_source)