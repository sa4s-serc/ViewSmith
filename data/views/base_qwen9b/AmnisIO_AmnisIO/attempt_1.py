from diagrams import Diagram, Cluster
from diagrams.programming.language import TypeScript, C
from diagrams.onprem.iac import PlatformIO
from diagrams.generic import Computer, Database
from diagrams.programming.framework import Functional
from diagrams.programming.flowchart import StartEnd, InputOutput, Process, Arrow

with Diagram("AmnisIO Architecture View: Reactive IoT Transpilation", show_comments=True, direction="TB"):

    # --- Layer 1: User Layer ---
    with Cluster("User Layer (TypeScript)", fillcolor="#e1f5fe", strokecolor="#01579b"):
        dev = Computer(label="Developer", shape="cylinder")
        logic = Process(label="Logic\n(FRP Pipelines)")
        operators = InputOutput(label="FRP Operators\n(periodic, map, fold)")
        
        dev -> logic
        logic -> operators

    # --- Layer 2: Transpilation Layer ---
    with Cluster("Transpilation Layer (Typewriter)", fillcolor="#fff3e0", strokecolor="#e65100"):
        cli = Process(label="CLI Entry Point\n(bin/index.js)")
        transpiler = Process(label="Typewriter\n(TypeScript -> C)")
        config = Database(label="Config Registry\n(configs/)")
        
        operators -> cli
        cli -> transpiler
        transpiler -> config

    # --- Layer 3: Runtime Layer ---
    with Cluster("Runtime Layer (C / Rivulet)", fillcolor="#e8f5e9", strokecolor="#1b5e20"):
        runtime_lib = Database(label="Rivulet\n(C Stream Lib)")
        hardware = Computer(label="Hardware\n(Arduino UNO)")
        
        transpiler -> runtime_lib
        runtime_lib -> hardware

    # --- External Ecosystem ---
    with Cluster("Ecosystem & Dependencies", fillcolor="#f3e5f5", strokecolor="#4a148c"):
        platformio = PlatformIO(label="PlatformIO")
        github = InputOutput(label="GitHub\n(Libraries)")
        
        cli -> platformio
        platformio -> hardware
        config -> github
        runtime_lib -> github

    # --- Cross-Cutting Concerns / Metadata ---
    # Representing Functional Data Flow and Composition
    flow_annotation = Process(label="Functional Data Flow\n(Sources -> Sinks)", shape="hexagon", fillcolor="#ffffff", strokecolor="#666666")
    
    # Connecting the flow concept through the stack
    dev -.-> flow_annotation
    flow_annotation -.-> hardware

    # Styling
    dev = dev.update(shape="person")
    cli = cli.update(shape="console")
    transpiler = transpiler.update(shape="code")
    platformio = platformio.update(shape="database")