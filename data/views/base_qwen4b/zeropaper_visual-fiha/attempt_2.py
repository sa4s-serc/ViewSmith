import diagrams.general as gen
import diagrams.programming.flowchart as flowchart
import diagrams.programming.language as lang
import diagrams.programming.runtime as runtime
import diagrams.programming.framework as framework
import diagrams.programming.flowchart as fc
from diagrams.general import Client, Server, Database, Process
from diagrams.programming.flowchart import StartEnd, Decision, Action
from diagrams.programming.language import TypeScript, JavaScript
from diagrams.programming.runtime import Worker

# Define Colors
DARK_BG = "#1e1e1e"
BORDER_COLOR = "#444"
TEXT_COLOR = "#f0f0f0"
EDGE_COLOR = "#888"

# Define Node Styles
node_style = "filled"
node_font = "fill=white"

# Main Thread (UI Layer)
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
    label="Sidebar Tabs",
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

# Worker Layer (Background Processing)
worker_layer = Client(
    label="Worker Threads",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

controls_worker = Client(
    label="ControlsWorker",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

ts_transpile = Client(
    label="tsTranspile.worker",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# Display Workers (Rendering)
display_worker = Client(
    label="DisplayWorker (OffscreenCanvas)",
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

# Layer System
canvas_2d = Client(
    label="Canvas2DLayer",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

three_js = Client(
    label="ThreeJSLayer",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# Scripting Engine
script_runner = Client(
    label="ScriptRunner (Sandboxed)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

ts_code = Client(
    label="TS Script (Setup/Animation)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

# Data Sources & Context
audio_midi = Client(
    label="Audio/MIDI Input",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

time_system = Client(
    label="Time System (BPM)",
    shape="process",
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    node_style=node_style
)

local_storage = Client(
    label="localStorage",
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

# Define Connections

# UI Internal Flow
react_app -> monaco
react_app -> sidebar
react_app -> timeline
react_app -> ai_assistant
monaco -> ts_transpile

# UI to Controls Worker
react_app -> controls_worker
sidebar -> controls_worker
timeline -> controls_worker
ai_assistant -> controls_worker

# Controls Worker to Transpile Worker
controls_worker -> ts_transpile

# Transpile to Display/Script
ts_transpile -> display_worker
ts_transpile -> script_runner

# Display Worker Internal
display_worker -> offscreen_canvas
display_worker -> script_runner

# Script Runner & Layers
script_runner -> canvas_2d
script_runner -> three_js
script_runner -> audio_midi
script_runner -> time_system

# Layers to Rendering
canvas_2d -> offscreen_canvas
three_js -> offscreen_canvas

# Broadcast Channel Logic
controls_worker -> broadcast_channel
display_worker <- broadcast_channel
audio_midi <- broadcast_channel
time_system <- broadcast_channel
local_storage <- broadcast_channel

# AI Tools Schema
ai_assistant -> ai_tools_schema
ai_tools_schema -> controls_worker

# Define Styles
fc.edge_style("orthogonal", label_distance=1.5)
fc.edge_style("solid", arrowhead="closed", arrowtail="none", color=EDGE_COLOR)

# Title and Legend
gen.title("Visual Fiha - Modular Worker-Message Architecture")

# Draw Diagram
gen.flowchart(
    "Visual Fiha - Modular Worker-Message Architecture",
    node_style=node_style,
    node_font=node_font,
    fill_color=DARK_BG,
    border_color=BORDER_COLOR,
    font_color=TEXT_COLOR,
    edge_color=EDGE_COLOR,
    link_style="orthogonal"
)