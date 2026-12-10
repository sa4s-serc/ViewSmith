import diagrams.aws.general as Gen
import diagrams.programming.flowchart as Flowchart
import diagrams.programming.runtime as Runtime
import diagrams.programming.language as Lang
from diagrams.aws.general import Client, Server, Database
from diagrams.programming.flowchart import StartEnd, Decision, Action
from diagrams.programming.runtime import Worker, Process
from diagrams.programming.language import TypeScript, JavaScript
from diagrams.programming.framework import Context

# Define Colors
DARK_BG = "#1e1e1e"
BORDER_COLOR = "#555"
TEXT_COLOR = "#f0f0f0"
EDGE_COLOR = "#888"

# Define Node Styles
node_style = "filled"
node_font = "fill=white"

# ==========================================
# 1. MAIN THREAD (UI) COMPONENTS
# ==========================================
main_thread = Client(
    label="Main Thread (React UI)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

react_app = Client(
    label="React App (ControlsApp.tsx)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

monaco = Client(
    label="Monaco Editor",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

sidebar = Client(
    label="Sidebar Tabs (Layers, Audio, AI)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

timeline = Client(
    label="Timeline & Playback",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

ai_assistant = Client(
    label="AI Assistant",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# ==========================================
# 2. WORKER LAYER (Background Processing)
# ==========================================
# 2.1 Controls Worker (Dispatcher & State)
controls_worker = Worker(
    label="ControlsWorker",
    shape="worker",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# 2.2 Transpile Worker (TS to JS)
ts_transpile = Worker(
    label="tsTranspile.worker",
    shape="worker",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# 2.3 Display Worker(s) (Rendering Core)
display_worker = Worker(
    label="DisplayWorker",
    shape="worker",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# 2.4 Script Runner (Execution Engine)
script_runner = Worker(
    label="ScriptRunner (Sandbox)",
    shape="worker",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# ==========================================
# 3. RENDERING & SCRIPTING SUBSYSTEMS
# ==========================================
# 3.1 Layer Implementations
canvas_2d_layer = Client(
    label="Canvas2DLayer (2D)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

three_js_layer = Client(
    label="ThreeJSLayer (3D)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# 3.2 Script Content
user_script = Client(
    label="User Script (setup/animation)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

offscreen_canvas = Client(
    label="OffscreenCanvas",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# ==========================================
# 4. DATA & CONTEXT SOURCES
# ==========================================
data_sources = Client(
    label="Data Sources (Audio/MIDI)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

time_system = Client(
    label="Time System (BPM/Loop)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

local_storage = Client(
    label="localStorage (Persistence)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

ai_tools_schema = Client(
    label="AI Tools Schema",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

broadcast_channel = Client(
    label="BroadcastChannel API",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# ==========================================
# 5. ARCHITECTURAL FLOW DEFINITION
# ==========================================

# --- UI Internal Flow ---
react_app -> monaco
react_app -> sidebar
react_app -> timeline
react_app -> ai_assistant
monaco -> ts_transpile  # Editor sends code to transpile

# --- UI to Controls Worker ---
react_app -> controls_worker
sidebar -> controls_worker
timeline -> controls_worker
ai_assistant -> controls_worker

# --- Controls Worker -> Transpile Worker ---
controls_worker -> ts_transpile

# --- Transpile Worker -> Display Worker ---
ts_transpile -> display_worker

# --- Display Worker Internal ---
display_worker -> offscreen_canvas
display_worker -> script_runner

# --- Script Runner & Layers ---
script_runner -> canvas_2d_layer
script_runner -> three_js_layer
script_runner -> data_sources  # Reads data for script
script_runner -> time_system    # Reads time for script

# --- Layers to Rendering ---
canvas_2d_layer -> offscreen_canvas
three_js_layer -> offscreen_canvas

# --- Broadcast Channel Communication ---
controls_worker -> broadcast_channel
display_worker <- broadcast_channel
data_sources <- broadcast_channel
time_system <- broadcast_channel
local_storage <- broadcast_channel

# --- AI Tool Execution ---
ai_assistant -> ai_tools_schema
ai_tools_schema -> controls_worker

# --- Context Injection (Implicit) ---
# Visual representation of Context injecting types/libs into Monaco
monaco ..> ai_assistant  # Context shared for AI

# Define Styles
fc.edge_style("orthogonal", label_distance=1.5)
fc.edge_style("solid", arrowhead="closed", arrowtail="none", color=EDGE_COLOR)

# Title
Gen.title("Visual Fiha - Browser-based Visual Programming Architecture")

# Draw Diagram
Gen.flowchart(
    "Visual Fiha - Browser-based Visual Programming Architecture",
    node_style=node_style,
    node_font=node_font,
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    font_color=TEXT_COLOR,
    edge_color=EDGE_COLOR,
    link_style="orthogonal"
)