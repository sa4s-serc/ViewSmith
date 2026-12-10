from diagrams import Block, Container, Entity, Relationship, Diagram
from diagrams.onprem.language import TypeScript
from diagrams.programming.framework import NodeJS
from diagrams.onprem.devops import Git
from diagrams.onprem.devops import Docker
from diagrams.onprem.devops import Kubernetes
from diagrams.onprem.devops import NPM
from diagrams.onprem.database import SQLite
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.security import Firewall
from diagrams.programming.framework import FastAPI
from diagrams.onprem.app import CLI
from diagrams.onprem.app import Console
from diagrams.onprem.storage import FileStorage
from diagrams.onprem.network import LocalAreaNetwork
from diagrams.generic.blank import Generic

# Define Blocks for logical grouping
orchestrator_block = Block("Orchestrator", "Runner", "Parser", "ErrorDetector", "Emitter")
strategy_block = Block("Strategies", "NoImplicitReturns", "StrictNullChecks", "StrictPropertyInit", "NoImplicitAny")
utils_block = Block("Utilities", "CollectionsUtil", "ManipulatorUtil", "TopologicalSort")
cli_block = Block("CLI", "yargs", "CLI")

# Define Containers/Entities for implementation details
runner_container = Container("src/runner.ts", "Orchestrator")
parser_container = Container("src/parser.ts", "Parser")
detector_container = Container("src/error_detectors", "ErrorDetector", "ProdErrorDetector")
emitter_container = Container("src/emitters", "InPlaceEmitter", "OutOfPlaceEmitter")
manipulator_container = Container("src/manipulators", "NoImplicitReturnsManipulator", "StrictNullChecksManipulator", "NoImplicitAnyManipulator")
util_container = Container("src/util", "CollectionsUtil", "ManipulatorUtil")
cli_container = Container("src/index.ts", "CLI")

# Define the diagram
with Diagram("TypeScript Flag Upgrade Architecture", show=False):
    # Top Level: CLI Interface
    cli_container >> Generic("CLI Arguments") >> cli_block
    
    # Core Orchestrator
    runner_container >> Generic("Dependency Injection") >> orchestrator_block
    
    # Dependencies of Orchestrator
    parser_container >> Generic("ts-morph Project") >> orchestrator_block
    detector_container >> Generic("Diagnostics Filter") >> orchestrator_block
    emitter_container >> Generic("File Output") >> orchestrator_block
    
    # Strategies (Strategy Pattern)
    strategy_block >> Generic("Fix Errors") >> manipulator_container
    
    # Utilities (Topological Sort, etc.)
    util_container >> Generic("Dependency Graph") >> manipulator_container[0]  # Specifically for NoImplicitAny
    
    # Interactions
    runner_container >> Generic("Parse & Detect") >> parser_container
    parser_container >> Generic("Identify Errors") >> detector_container
    detector_container >> Generic("Filter by Code") >> strategy_block
    strategy_block >> Generic("Apply Fix") >> manipulator_container
    manipulator_container >> Generic("Write Output") >> emitter_container
    
    # Iterative Loop (Observer Pattern)
    runner_container >> Generic("Re-verify & Loop") >> parser_container
    
    # Safety Mechanisms
    Generic("Pre-Validation") >> parser_container
    Generic("Test File Exclusion") >> strategy_block
    Generic("Type Pollution Check") >> manipulator_container[3]  # NoImplicitAny specific
    
    # External Dependencies
    cli_container >> Generic("ts-morph") >> SQLite("AST Representation")
    manipulator_container[3] >> Generic("DAG Logic") >> Generic("Topological Sort")