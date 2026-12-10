from graphviz import Digraph

dot = Digraph(name="Visual Fiha Architecture", format="png", comment="Visual Fiha (v3) - Browser-based creative coding platform")
# Box-and-arrows style diagram: boxes for components, arrows for interactions
dot.attr(rankdir="LR", splines="true", nodesep=0.6, ranksep=1.1)

# Helper to style boxes
def box(name, label, shape="box", style="", fill="", fontcolor="black", fontsize=11):
    dot.node(name, label=label, shape=shape, style=style, fill=fill, fontcolor=fontcolor, fontsize=fontsize)

# ===== Top layer: Browser Context =====
box("Browser", "Browser\n(Visual Fiha v3)\nJS / WebGL / MIDI", shape="box3d", fill="lightblue")

# ===== Scriptable Runtime System (sandboxed scripting core) =====
box("ScriptRunner", "ScriptRunner.ts\nCompiles TS/JS into sandboxed function\nBlocks forbidden globals\nEvent emitter: compilationsuccess, executionerror, log\nVersioning via fn.toString()")
box("Scriptable", "Scriptable.ts\nTwo ScriptRunner instances (setup + animation)\nUnified read/write interfaces, caching, event role tagging")
box("make-read", "make-read.ts\nPath-based read resolution\ntime.elapsed, asset.png, stage.x")
box("mathTools", "mathTools.ts\nglobal namespace augmentation:\nabs, beatPrct, arraySmooth (beat() deprecated)")
box("miscTools", "miscTools.ts\nrgba, hsla, toggle, inOut, stepper, merge\nAsset helpers: blob2DataURI, dataURI2Blob")

# ===== Worker Architecture =====
box("ControlsWorker", "Controls.worker.ts\nCentral state management\nBroadcasts runtime data every 16ms", shape="box3d", fill="lightyellow")
box("DisplayWorker", "Display.worker.ts\nRenders layers per display window\nCanvas composition", shape="box3d", fill="lightyellow")
box("TranspileWorker", "tsTranspile.worker.ts\nTypeScript transpiler worker\ntypescript.js library", shape="box3d", fill="lightyellow")

# ===== UI Components =====
ui_nodes = ["Button", "Input", "Textarea", "Select", "Markdown", "AdvancedMarkdown", "SidebarTabs"]
for name in ui_nodes:
    dot.node(name, label=name, shape="component")

# ===== Messaging infrastructure =====
dot.node("BroadcastChannel", label="BroadcastChannel\n(updateconfig, runtimedata,\ntranspiled, registerdisplay)", shape="cylinder", fill="lightgreen")
dot.node("postMessage", label="postMessage\n(worker <-> main thread)", shape="cylinder", fill="lightgreen")

# ===== Data sources =====
dot.node("MIDI", label="MIDI\n(microphone, file playback,\nBPM detection)", shape="cylinder", fill="lightcoral")
dot.node("AudioStats", label="AudioStats\ntime/frequency domain\nstatistics", shape="cylinder", fill="lightcoral")

# ===== Rendering layers =====
dot.node("Canvas2D", label="Canvas 2D Rendering\nfillStyle, fillRect, circle, plot\nglobal functions", shape="box", fill="lightorange")
dot.node("ThreeJS", label="Three.js Rendering\nscene, camera, renderer, GLTFLoader\nEffectComposer, bloom", shape="box", fill="lightorange")

# ===== Data source feeds to make-read =====
dot.node("Time", label="Time\nelapsed, duration, isRunning", shape="cylinder", fill="lightcoral")
dot.node("BPM", label="BPM\nbpm, elapsed", shape="cylinder", fill="lightcoral")

# ===== Edges: Scriptable runtime =====
dot.edge("Scriptable", "ScriptRunner", label="two instances", style="dashed")
dot.edge("ScriptRunner", "make-read", label="read()", style="dotted")
dot.edge("make-read", "Time", style="dotted", label="time.elapsed")
dot.edge("make-read", "BPM", style="dotted", label="bpm.bpm")
dot.edge("Scriptable", "mathTools", style="dotted", label="global augmentation")
dot.edge("Scriptable", "miscTools", style="dotted", label="global augmentation")
dot.edge("Scriptable", "Canvas2D", style="dotted", label="render calls")
dot.edge("Scriptable", "ThreeJS", style="dotted", label="render calls")
dot.edge("ScriptRunner", "AudioStats", style="dotted", label="audio.0.0.*")

# ===== Workers =====
dot.edge("ControlsWorker", "BroadcastChannel", label="broadcast", style="dashed")
dot.edge("DisplayWorker", "BroadcastChannel", label="registerdisplay", style="dashed")
dot.edge("TranspileWorker", "BroadcastChannel", label="transpiled", style="dashed")
dot.edge("ControlsWorker", "postMessage", label="runtimedata", style="dashed")
dot.edge("DisplayWorker", "postMessage", label="draw", style="dashed")
dot.edge("TranspileWorker", "postMessage", label="transpiled code", style="dashed")

# ===== Browser context contains and drives =====
dot.edge("Browser", "ControlsWorker", label="spawn", style="dashed", constraint=false)
dot.edge("Browser", "DisplayWorker", label="spawn", style="dashed", constraint=false)
dot.edge("Browser", "TranspileWorker", label="spawn", style="dashed", constraint=false)
dot.edge("Browser", "Scriptable", label="instantiate", style="dashed")
dot.edge("Browser", "MIDI", label="attach device", style="dashed")
dot.edge("DisplayWorker", "Canvas2D", label="renders", style="dashed")
dot.edge("DisplayWorker", "ThreeJS", label="renders", style="dashed")

# ===== UI components =====
dot.edge("Browser", "Button", label="", style="dotted", constraint=false)
dot.edge("Browser", "Input", label="", style="dotted", constraint=false)
dot.edge("Browser", "Textarea", label="", style="dotted", constraint=false)
dot.edge("Browser", "Select", label="", style="dotted", constraint=false)
dot.edge("Browser", "Markdown", label="", style="dotted", constraint=false)
dot.edge("Browser", "AdvancedMarkdown", label="", style="dotted", constraint=false)
dot.edge("Browser", "SidebarTabs", label="", style="dotted", constraint=false)
dot.edge("Markdown", "AdvancedMarkdown", label="extends", style="dotted", constraint=false)

# ===== Runtime data flow: MIDI/Audio -> Controls -> Display =====
dot.edge("MIDI", "ControlsWorker", label="data", style="dotted")
dot.edge("AudioStats", "ControlsWorker", label="stats", style="dotted")

# ===== Legend =====
dot.node("legend",
    label=<"Legend:\n"
          "  box3d    = Worker process\n"
          "  cylinder= Data source / messaging channel\n"
          "  solid    = control flow\n"
          "  dashed   = messaging / broadcasting\n"
          "  dotted   = API calls / augmentation\n"
          "  global namespace augmented via declare global">,
    shape="note", fill="white", fontsize=10, fontname="Helvetica")

dot.render(filename="visual_fiha_architecture", cleanup=True)