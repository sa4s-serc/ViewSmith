from graphviz import Digraph

with Digraph("graphrec_architecture", format="png") as dot:
    # Subgraph: Android Mobile Client (GRADLE project)
    with dot.subgraph(name="cluster_android", style="rounded") as android:
        android.attr.label = "Android Mobile Client (Gradle)"
        android.attr.color = "#3F51B5"
        android.attr.fillcolor = "#E8EAF6"
        android.attr.style = "rounded,filled"
        android.node_attr["shape"] = "box"
        android.node_attr["style"] = "rounded,filled"
        android.node_attr["fillcolor"] = "#BBDEFB"
        android.node_attr["fontcolor"] = "#1A237E"

        camera = android.node("CameraActivity", label="CameraActivity\\nCaptures graph photos\\n(legacy android.hardware.Camera API)")
        main = android.node("MainActivity", label="MainActivity\\nLaunches camera, handles intents")
        result = android.node("ResultActivity", label="ResultActivity\\nDisplays classification result")
        upload = android.node("ImageUploadTask", label="ImageUploadTask\\nAsyncTask (deprecated);\\nOkHttp multipart POST")
        overlay = android.node("SurfaceOverlay", label="SurfaceOverlay\\nCustom View: axis-line overlay guide")
        provider = android.node("FileProvider", label="FileProvider\\nSecure content-URI sharing")

        # Activity delegation
        main.edge(camera, label="launches")
        camera.edge(main, label="returns intent", style="dashed")
        main.edge(result, label="navigates to")
        result.edge(main, label="retake flow", style="dashed")

        # Upload task responsibilities
        camera.edge(upload, label="cropped photo", style="dashed")
        overlay.edge(upload, label="guides framing", style="dotted")
        upload.node_attr["color"] = "#B71C1C"
        provider.edge(upload, label="shares URI", style="dashed")

    # Subgraph: Python Server (Flask)
    with dot.subgraph(name="cluster_server", style="rounded") as server:
        server.attr.label = "Python Backend Server (Flask)"
        server.attr.color = "#37474F"
        server.attr.fillcolor = "#ECEFF1"
        server.attr.style = "rounded,filled"
        server.node_attr["shape"] = "box"
        server.node_attr["style"] = "rounded,filled"
        server.node_attr["fillcolor"] = "#CFD8DC"
        server.node_attr["fontcolor"] = "#263238"

        s_server = server.node("server.py", label="server.py\\nFlask app: /upload, /upload_stream\\nhost 192.168.0.114")
        pipeline = server.node("graph_images.py", label="graph_images.py\\nData pipeline: TF queue load, decode, resize")
        cnn = server.node("cn.py", label="cn.py\\nCNN classifier: 2 conv + 2 dense, Adam")
        linear = server.node("graph_classifier.py", label="graph_classifier.py\\nLinear fallback classifier\\n(ascending / descending / constant)")
        data_gen = server.node("generate_data.py", label="generate_data.py\\nProcedural data generation\\n(y = ax + b) -> images/")

        # Server internals
        s_server.edge(pipeline, label="loads via")
        pipeline.edge(cnn, label="feeds", style="dashed")
        s_server.edge(cnn, label="runs", style="dashed")
        s_server.edge(linear, label="fallback", style="dashed")
        data_gen.edge(pipeline, label="produces", style="dotted")

    # Cross-boundary flows
    with dot.subgraph(name="cluster_network", style="rounded", color="#616161") as net:
        net.attr.label = "Network (Wi-Fi / LAN)"
        net.node_attr["shape"] = "ellipse"
        net.node_attr["style"] = "filled"
        net.node_attr["fillcolor"] = "#E0E0E0"
        net.node_attr["fontcolor"] = "#424242"

        server_ip = net.node("192.168.0.114", label="Server IP (hardcoded in strings.xml)")

    upload.edge(server_ip, label="/upload\\nmultipart POST", color="#D32F2F", fontcolor="#B71C1C", penwidth="2")
    s_server.edge(server_ip, label="bound to", style="dotted", color="#757575")
    server_ip.edge(s_server, label="serves", style="dotted", color="#757575")

    # Legend / notes
    with dot.subgraph(name="cluster_legend", style="rounded") as legend:
        legend.attr.label = "Legend & Notes"
        legend.attr.color = "#616161"
        legend.node_attr["shape"] = "note"
        red_arrow = legend.node("", label="Primary data flow (photo upload)")
        red_arrow.attr.color = "#D32F2F"
        dashed_arrow = legend.node("", label="Internal call within server / activity navigation")
        dashed_arrow.attr.color = "#283593"
        dotted_arrow = legend.node("", label="Data pipeline / auxiliary relationship")
        dotted_arrow.attr.color = "#546E7A"

dot.render("graphrec_architecture", cleanup=True)