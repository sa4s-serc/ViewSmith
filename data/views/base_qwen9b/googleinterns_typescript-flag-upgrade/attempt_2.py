from diagrams import Application, Database, Cluster, Cloud, Microservice, Edge, Diagram, Entity, Service
from diagrams.onprem.devops import Git
from diagrams.programming.language import TypeScript
from diagrams.programming.framework import NodeJS
from diagrams.onprem.compiler import TypeScriptCompiler
from diagrams.onprem.devops import Docker
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.analytics import SonarQube
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.security import Firewall
from diagrams.onprem.database import SQLite
from diagrams.generic.blank import Generic
from diagrams.programming.flowchart import Merge, Decision

# Define the Diagram
with Diagram("TypeScript Flag Upgrade Architecture - Strategy & Iterative Pipeline", show=False, direction="TB"):
    
    # --- Entry Point & CLI ---
    cli_node = Edge("CLI", "yargs", "Entry Point")
    with Cluster("src/index.ts (Entry)", "CLI Orchestrator"):
        cli_service = Service("Runner") 
        cli_service <<= Service("yargs") 
        
    # --- Core Components (Dependency Injection) ---
    with Cluster("src/runner.ts (Orchestrator)", "Central Pipeline"):
        # The Runner handles the iterative loop
        orchestrator = Microservice("Runner", "Orchestrator")
        orchestrator << Microservice("ts-morph Project")
        
        # Safety Mechanisms
        safety_check = Microservice("Pre-Validation", "Safety")
        safety_check << Microservice("Compile Check")
        
        # Testing Logic
        test_filter = Microservice("Test File Exclusion", "Safety")
        test_filter << Microservice("Regex Match *test.ts")

    # --- Parsing & Detection ---
    with Cluster("src/parser.ts & error_detectors", "Static Analysis"):
        parser = Microservice("Parser", "ts-morph Adapter")
        parser << Microservice("getPreEmitDiagnostics")
        
        detectors = Microservice("ErrorDetector", "Filter Logic")
        prod_detectors = Microservice("ProdErrorDetector", "Production Filter")
        detectors << prod_detectors
        
        # External AST Representation
        ast_db = Database("SQLite", "AST Representation")
        parser >> ast_db

    # --- Strategy Pattern (Manipulators) ---
    with Cluster("src/manipulators", "Strategies (Strategy Pattern)"):
        # Generic Strategy Base
        strategy_base = Microservice("Manipulator", "Base Interface")
        
        # Concrete Strategies
        no_implicit_returns = Microservice("NoImplicitReturns", "--noImplicitReturns")
        strict_null = Microservice("StrictNullChecks", "--strictNullChecks")
        strict_init = Microservice("StrictPropertyInit", "--strictPropertyInitialization")
        no_implicit_any = Microservice("NoImplicitAny", "--noImplicitAny")
        
        # Specialized Logic for NoImplicitAny (Topological Sort)
        dag_logic = Microservice("NoImplicitAnyManipulator", "DAG Logic")
        topo_sort = Microservice("TopologicalSort", "Dependency Graph")
        dag_logic << Microservice("Dependency Graph")
        dag_logic >> topo_sort

    # --- Emission & Output ---
    with Cluster("src/emitters", "Output Handling"):
        in_place = Microservice("InPlaceEmitter", "In-Place")
        out_place = Microservice("OutOfPlaceEmitter", "New Output")
        
        # File System
        fs = Generic("File System")

    # --- External Tools ---
    with Cluster("External Ecosystem"):
        git = Git("Git", "Source Control")
        ts_compiler = TypeScriptCompiler("TypeScript Compiler", "Strict Flags")
        ts_lang = TypeScript("TypeScript", "Language")
        node_framework = NodeJS("Node.js", "Runtime")
        docker = Docker("Docker", "Containerization")
        github = GitHubActions("GitHub Actions", "CI/CD")
        prometheus = Prometheus("Prometheus", "Monitoring")
        firewall = Firewall("Firewall", "Security")
        
        # Test Frameworks (Excluded from aggressive refactoring)
        test_framework = Generic("Test Frameworks", "*_test.ts, *.spec.ts")

    # --- Connections & Flow ---
    
    # 1. CLI to Core
    cli_service >> orchestrator
    safety_check >> orchestrator
    test_filter >> orchestrator
    
    # 2. Iterative Pipeline
    orchestrator >> parser
    parser >> detectors
    detectors >> strategy_base
    
    # 3. Strategy Execution
    strategy_base >> no_implicit_returns
    strategy_base >> strict_null
    strategy_base >> strict_init
    strategy_base >> no_implicit_any
    
    # 4. Specialized Logic (NoImplicitAny)
    no_implicit_any >> dag_logic
    dag_logic >> topo_sort
    
    # 5. Emission
    strategy_base >> in_place
    strategy_base >> out_place
    in_place >> fs
    out_place >> fs
    
    # 6. Feedback Loop (Observer Pattern)
    fs >> orchestrator
    orchestrator >> parser
    
    # 7. Safety Constraints
    fs >> safety_check
    test_framework >> test_filter
    
    # 8. Ecosystem Context
    fs >> git
    fs >> ts_compiler
    ts_compiler >> ts_lang
    ts_lang >> node_framework
    node_framework >> docker
    docker >> github
    github >> orchestrator
    orchestrator >> prometheus
    prometheus >> firewall