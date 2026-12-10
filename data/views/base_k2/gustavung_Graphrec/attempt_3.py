from graphviz import Digraph

dot = Digraph(
    comment="Graphrec: Mobile graph classifier architecture",
    format="png",
    graph_attr={
        "rankdir": "TB",
        "bgcolor": "#FAFAFA",
        "fontname": "Helvetica",
        "node_attr": {"shape": "box", "style": "rounded,filled", "fontcolor": "#1A237E"},
    },
    node_attr={"fillcolor": "#BBDEFB"},
    edge_attr={
        "fontname": "Helvetica",
        "fontsize": "10",
        "color": "#546E7A",
    },
)

# Android Mobile Client subgraph
android = dot.subgraph(name="cluster_android")
android.attr(
    label="Android Mobile Client (Gradle Project)",
    color="#3F51B5",
    bgcolor="#E8EAF6",
    style="rounded,filled",
    fontcolor="#1A237E",
)
android.node_attr["fillcolor"] = "#BBDEFB"
android.node_attr["color"] = "#3F51B5"

camera = android.node(
    "CameraActivity",
    label="CameraActivity\nCaptures graph photos via legacy android.hardware.Camera API*",
)
main = android.node(
    "MainActivity",
    label="MainActivity\nLaunches camera; handles image intent results between activities",
)
result = android.node(
    "ResultActivity",
    label="ResultActivity\nDisplays classification result; retake-photo flow",
)
upload_task = android.node(
    "ImageUploadTask",
    label="ImageUploadTask\nAsyncTask (deprecated); OkHttp multipart POST to /upload",
)
overlay = android.node(
    "SurfaceOverlay",
    label="SurfaceOverlay\nCustom View: fixed-size axis-line overlay guiding photo composition",
)
provider = android.node(
    "FileProvider",
    label="FileProvider\nSecure content-URI sharing of temporary images",
)

# Activity flows
main.edge(camera, label="launches")
camera.edge(main, label="returns intent", style="dashed")
main.edge(result, label="navigates to")
result.edge(main, label="retake flow", style="dashed")

# Upload responsibilities
camera.edge(upload_task, label="cropped photo", style="dashed")
overlay.edge(upload_task, label="guides framing", style="dotted")
provider.edge(upload_task, label="shares URI", style="dashed")

# Python Backend Server subgraph
server = dot.subgraph(name="cluster_server")
server.attr(
    label="Python Backend (Flask Server)",
    color="#37474F",
    bgcolor="#ECEFF1",
    style="rounded,filled",
    fontcolor="#263238",
)
server.node_attr["fillcolor"] = "#CFD8DC"
server.node_attr["color"] = "#37474F"

server_py = server.node(
    "server.py",
    label="server.py\nFlask endpoints: /upload (file) and /upload_stream (chunked)\nhost 192.168.0.114 (hardcoded in strings.xml)",
)
pipeline = server.node(
    "graph_images.py",
    label="graph_images.py\nData pipeline 'Data' class: TF queue loading, decode, resize",
)
cnn = server.node(
    "cn.py",
    label="cn.py\nCNN classifier: 2 convolutional layers + 2 dense layers, Adam optimizer",
)
linear_cls = server.node(
    "graph_classifier.py",
    label="graph_classifier.py\nLinear fallback classifier\n3 classes: ascending / descending / constant",
)
data_gen = server.node(
    "generate_data.py",
    label="generate_data.py\nProcedural data generation: renders y = ax + b as images into images/",
)

# Server internals
server_py.edge(pipeline, label="loads image via")
pipeline.edge(cnn, label="feeds", style="dashed")
server_py.edge(cnn, label="runs", style="dashed")
server_py.edge(linear_cls, label="fallback", style="dashed")
data_gen.edge(pipeline, label="produces", style="dotted")

# Network boundary
net = dot.subgraph(name="cluster_network")
net.attr(label="Network (Wi-Fi / LAN)", color="#616161", style="rounded,filled", bgcolor="#F5F5F5")
net.node_attr["shape"] = "ellipse"
net.node_attr["fillcolor"] = "#E0E0E0"
net.node_attr["color"] = "#616161"

server_ip = net.node("192.168.0.114", label="Server IP")

upload_task.edge(server_ip, label="/upload\nmultipart POST", color="#D32F2F", penwidth="2")
server_ip.edge(server_py, label="serves", style="dotted", color="#757575")

# Legend
legend = dot.subgraph(name="cluster_legend")
legend.attr(label="Legend", color="#616161", style="rounded")
legend.node("legend_primary", label="Primary data flow (photo upload)", color="#D32F2F", penwidth="2")
legend.node("legend_internal", label="Internal call / navigation", color="#546E7A", style="dashed")
legend.node("legend_aux", label="Data pipeline / auxiliary", color="#546E7A", style="dotted")

dot.render("graphrec_architecture", cleanup=True)