from diagrams import Application, Database, Cluster, Cloud, Edge, Diagram, Microservice, Service
from diagrams.onprem.devops import Git
from diagrams.programming.language import TypeScript
from diagrams.programming.framework import NodeJS
from diagrams.generic.blank import Generic

with Diagram("TypeScript Flag Upgrade - Strategy & Iterative View", show=False, direction="TB"):
    
    # --- Entry Point ---
    with Cluster("Entry Point", shape="box"):
        cli = Microservice("CLI", "yargs")
        runner = Microservice("Runner", "Orchestrator")
        cli >> runner
        
        # --- Core Pipeline (Orchestrator) ---
        with Cluster("src/runner.ts (Orchestrator)", shape="box"):
            parser = Microservice("Parser", "ts-morph Adapter")
            detect = Microservice("ErrorDetector", "Filter Logic")
            
            # Dependencies
            ts_project = Microservice("ts-morph Project", "Context")
            diagnostics = Microservice("Diagnostics", "Raw Errors")
            
            ts_project >> parser
            parser >> detect
            detect >> diagnostics
            
            # Safety Mechanisms (Pre-Validation & Exclusions)
            safety = Microservice("Safety Checks", "Pre-Validation")
            test_filter = Microservice("Test Exclusion", "*_test.ts")
            
            safety >> runner
            test_filter >> detect
            
            # --- Strategy Pattern (Manipulators) ---
            with Cluster("src/manipulators (Strategies)", shape="box"):
                strategy_base = Microservice("Manipulator", "Base Interface")
                
                # Concrete Strategies
                fix_returns = Microservice("NoImplicitReturns", "Fix Returns")
                fix_null = Microservice("StrictNullChecks", "Fix Nulls")
                fix_init = Microservice("StrictPropertyInit", "Fix Init")
                fix_any = Microservice("NoImplicitAny", "Fix Any")
                
                # Topological Sort Logic (Specific to NoImplicitAny)
                dag = Microservice("Dependency Graph", "DAG")
                topo_sort = Microservice("TopologicalSort", "Resolve Order")
                
                # Relationships
                strategy_base >> fix_returns
                strategy_base >> fix_null
                strategy_base >> fix_init
                strategy_base >> fix_any
                
                # Specialized Logic Flow
                fix_any >> dag
                dag >> topo_sort
                topo_sort >> fix_any
                
                # Iterative Loop (Observer Pattern)
                # The Runner iterates until convergence
                runner >> strategy_base
                strategy_base >> runner
                
    # --- Emission ---
    with Cluster("src/emitters (Output)", shape="box"):
        in_place = Microservice("InPlaceEmitter", "Modify Files")
        out_place = Microservice("OutOfPlaceEmitter", "New Dir")
        fs = Generic("File System", "Disk I/O")
        
        strategy_base >> in_place
        strategy_base >> out_place
        in_place >> fs
        out_place >> fs
        
        # Feedback Loop for Re-verification
        fs >> runner
        
    # --- External Context ---
    with Cluster("External Ecosystem", shape="box"):
        git = Git("Git", "Source Control")
        ts = TypeScript("TypeScript", "Language")
        node = NodeJS("Node.js", "Runtime")
        ci = Generic("CI/CD", "Pipeline Trigger")
        
        git >> runner
        ci >> runner
        
        # Language Context
        ts >> node
        node >> runner

    # --- Connections ---
    runner >> parser
    parser >> diagnostics
    diagnostics >> strategy_base