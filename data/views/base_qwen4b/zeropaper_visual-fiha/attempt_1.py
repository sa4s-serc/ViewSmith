import diagrams.general as gen
import diagrams.programming.flowchart as flowchart
import diagrams.programming.language as lang
import diagrams.programming.runtime as runtime
import diagrams.programming.framework as framework
from diagrams.general import Client, Server, Database
from diagrams.programming.flowchart import StartEnd, Decision
from diagrams.programming.language import TypeScript, JavaScript, Python
from diagrams.programming.runtime import Worker
from diagrams.programming.framework import React, Monaco

# Define Styles
node_style = "filled"
font_color = "white"
fill_color = "#1e1e1e" # Dark gray for containers
border_color = "#444"
edge_color = "#666"
label_distance = 1.5

# Define Nodes

# 1. Main Thread (UI) Layer
ui_main_thread = gen.Client(
    label="Main Thread (React UI)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# UI Components within Main Thread
react_ui = framework.React(
    label="React UI (ControlsApp.tsx)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

monaco_editor = framework.Monaco(
    label="Monaco Editor",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

sidebar_tabs = gen.Client(
    label="Sidebar Tabs (Layers, Audio, Assets)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

timeline = gen.Client(
    label="Timeline & Playback",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

ai_assistant = gen.Client(
    label="AI Assistant (Chat/Tools)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# 2. Worker Layer (Background Processing)
worker_thread = gen.Client(
    label="Worker Threads (Web Workers/Async)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# Worker Components
controls_worker = gen.Client(
    label="ControlsWorker",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

ts_transpile = gen.Client(
    label="tsTranspile.worker",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# 3. Display Workers (Rendering)
display_worker = gen.Client(
    label="DisplayWorker(s)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

offscreen_canvas = gen.Client(
    label="OffscreenCanvas",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# 4. Layer System (Subsystems in Workers)
canvas_2d_layer = gen.Client(
    label="Canvas2DLayer (2D)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

three_js_layer = gen.Client(
    label="ThreeJSLayer (3D)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# 5. Scripting & Execution Engine (Subsystems in Workers)
script_runner = gen.Client(
    label="ScriptRunner (Sandboxed)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

ts_code = lang.TypeScript(
    label="User TS Code",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# 6. Data Sources / Inputs
audio_input = gen.Client(
    label="Audio/MIDI Input",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

time_system = gen.Client(
    label="Time System (BPM)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# 7. Storage / AI Context
local_storage = gen.Client(
    label="localStorage (State/History)",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)

# Define Connectivity

# Main Thread Internal Connections
react_ui..>monaco_editor
react_ui..>sidebar_tabs
react_ui..>timeline
react_ui..>ai_assistant
monaco_editor..>sidebar_tabs
timeline..>ai_assistant

# Main Thread to Workers
react_ui..>controls_worker
sidebar_tabs..>controls_worker
timeline..>controls_worker
ai_assistant..>controls_worker

# Controls Worker to Transpile Worker
controls_worker..>ts_transpile

# Transpile Worker to Display Workers
ts_transpile..>display_worker
controls_worker..>display_worker

# Display Workers Internal Connections
display_worker..>offscreen_canvas
display_worker..>script_runner

# Script Runner to Layers
script_runner..>canvas_2d_layer
script_runner..>three_js_layer

# Script Runner to Code
ts_code..>script_runner

# Script Runner to Data Sources
script_runner..>audio_input
script_runner..>time_system

# Layers to Rendering
canvas_2d_layer..>offscreen_canvas
three_js_layer..>offscreen_canvas

# Communication Backbone (BroadcastChannel)
# Represented as bidirectional communication nodes
broadcast_channel = gen.Client(
    label="BroadcastChannel API",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)
controls_worker..BroadcastChannel..>display_worker
broadcast_channel..>audio_input
broadcast_channel..>time_system
broadcast_channel..>local_storage

# AI Tools Schema
ai_tools_schema = gen.Client(
    label="AI_TOOLS Schema",
    fill_color=fill_color,
    border_color=border_color,
    node_style=node_style
)
ai_assistant..>ai_tools_schema
ai_tools_schema..>controls_worker

# Local Storage Persistence
local_storage..>controls_worker
local_storage..>ai_assistant

# Style edges
flowchart.edge_style("orthogonal", label_distance=1.5)
flowchart.edge_style("solid", arrowhead="closed", arrowtail="none", color=edge_color)

# Draw the diagram
gen.flowchart("Visual Fiha - Modular Worker-Message Architecture",
              node_style=node_style,
              font_color=font_color,
              fill_color=fill_color,
              label_distance=label_distance,
              edge_color=edge_color,
              link_style="orthogonal")