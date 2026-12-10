from diagrams import Diagram, Cluster
from diagrams.programming.web import React, MonacoEditor
from diagrams.onprem.general import Worker, Computer, Database
from diagrams.programming.web import Javascript, Typescript
from diagrams.onprem.cloud import Browser
from diagrams.generic import Text
from diagrams.programming import Python
from diagrams.onprem import Storage

with Diagram("Visual Fiha: Worker-Centric Creative Coding Platform", show_nested=False):
    
    # --- User Context ---
    user_ctx = Cluster("User / Browser Context", dir="TB", style="filled", fillcolor="#f9f9f9", strokecolor="#333")
    with user_ctx:
        browser = Browser() >> Text("User Input / Interaction")
        react_app = React() >> Text("React UI (Controls)")
        monaco = MonacoEditor() >> Text("TypeScript Editor")
        ai_assistant = Text("AI Assistant (LLM)") >> Text("Chat / Tools")
        
        # UI State Management (Fast Context)
        fast_store = Text("Fast Context (Hooks)") >> Text("useSyncExternalStore")

    # --- Communication Layer ---
    comm_layer = Cluster("Inter-Context Communication", dir="TB", style="filled", fillcolor="#e1f5fe", strokecolor="#0277bd")
    with comm_layer:
        broadcast_channel = Text("BroadcastChannel API") >> Text("Broadcasts Runtime Data")
        com_util = Text("com.ts (Utils)") >> Text("Message Wrappers")
        offscreen_canvas = Text("Offscreen Canvas") >> Text("Context Transfer")

    # --- Main Thread (UI) ---
    main_thread = Cluster("Main Thread (UI)", dir="TB", style="filled", fillcolor="#fff9c4", strokecolor="#fbc02d")
    with main_thread:
        state_manager = Text("AppState Config") >> Text("localStorage")
        script_editor = Text("Editor Wrapper") >> Text("Monaco Integration")
        ai_manager = Text("AI Manager") >> Text("Tool Execution")

    # --- Worker Coordination / Brain ---
    brain_worker = Cluster("Controls Worker (The Brain)", dir="TB", style="filled", fillcolor="#e8f5e9", strokecolor="#2e7d32")
    with brain_worker:
        controls_worker = Worker("Controls.worker.ts")
        app_state = Text("AppState Source of Truth")
        runtime_logic = Text("Runtime Data Logic")
        
        # AI Integration in Controls
        ai_tools = Text("AI Tools Interface") >> Text("getScript, setScript, screenshot")

    # --- Execution & Rendering Workers ---
    render_workers = Cluster("Display Workers (Sensors/Actuators)", dir="TB", style="filled", fillcolor="#ffebee", strokecolor="#c62828")
    with render_workers:
        display_worker = Worker("Display.worker.ts")
        canvas_2d = Text("Canvas 2D Layer")
        threejs = Text("Three.js Layer")
        p5js = Text("P5.js / WebGPU Layer")
        
        # Asset Handling
        asset_cache = Text("Asset Cache") >> Text("Data URIs / Blobs")

    # --- Compilation Worker ---
    compile_worker = Cluster("Transpiler Worker", dir="TB", style="filled", fillcolor="#f3e5f5", strokecolor="#7b1fa2")
    with compile_worker:
        transpile_worker = Worker("tsTranspile.worker.ts")
        syntax_checker = Text("Syntax Error Handler")

    # --- Scripting Engine Core ---
    engine_core = Cluster("Scripting Engine Core", dir="TB", style="filled", fillcolor="#e0f7fa", strokecolor="#006064")
    with engine_core:
        script_runner = Text("ScriptRunner.ts") >> Text("Sandboxed Execution")
        scriptable = Text("Scriptable.ts") >> Text("Setup vs Update Logic")
        read_api = Text("make-read.ts") >> Text("Asset Fetching")
        math_tools = Text("mathTools.ts") >> Text("Injected Utilities")
        security_sandbox = Text("Security Sandbox") >> Text("Blocked Globals")

    # --- Data Flow Connections ---
    
    # User to UI
    browser >> react_app
    react_app >> monaco
    monaco >> ai_assistant
    react_app >> ai_assistant

    # UI to Main Thread
    react_app >> main_thread
    
    # Main Thread to Workers
    main_thread >> broadcast_channel
    main_thread >> compile_worker
    main_thread >> render_workers

    # Communication Layer
    broadcast_channel >> com_util
    com_util >> brain_worker
    com_util >> render_workers

    # Controls Worker (Brain) Logic
    app_state >> runtime_logic
    runtime_logic >> broadcast_channel
    
    # Brain to Transpiler
    app_state >> transpile_worker
    transpile_worker >> syntax_checker
    syntax_checker >> app_state  # Error feedback loop

    # Transpiler to Display
    syntax_checker >> display_worker

    # Display Worker Rendering
    display_worker >> canvas_2d
    display_worker >> threejs
    display_worker >> p5js
    
    # Display Worker Assets
    display_worker >> asset_cache
    asset_cache >> display_worker

    # Scripting Engine (in Workers)
    script_runner >> scriptable
    scriptable >> math_tools
    read_api >> asset_cache
    security_sandbox >> script_runner

    # Runtime Data Flow (The Loop)
    broadcast_channel >> display_worker
    display_worker >> Text("Render Frame") >> Text("Visual Output")