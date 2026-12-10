from graphviz import Graph, Node, Edge

def build_diagram():
    dot = Graph("EMonitor", format="png")
    dot.attr(rankdir="LR")
    dot.attr("fontname", "Helvetica")

    # --- Device layer ---
    esp32 = Node(
        "ESP32 Firmware\nPlatformIO (Arduino)\nSensors: DHT11, BMP085 SPI, LDR\nStats: mean/SD (15 samples, 30s window)",
        shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="2",
    )
    wifi = Node(
        "WiFi\nblocking connect, retries 20s\nNTP sync +5:30 (Sri Lanka)",
        shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1",
    )
    oled = Node(
        "OLED 128x64 SSD1306 (I2C)\nlive readings + buffer status",
        shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1",
    )
    gmail = Node(
        "Gmail SMTP (TLS :465)\nTemp > 40C, 1 email / 5min",
        shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1",
    )
    sndf = Node(
        "Store-and-Forward\n11 queues FIFO, drain on ack",
        shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1",
    )

    # --- Server layer ---
    flask = Node(
        "Flask Server\napp.py: SQLAlchemy sensor_data\nPOST /data -> parse CAP XML -> DB\nGET / -> Jinja2 dashboard",
        shape="box", style="rounded,filled", fillcolor="#fff9c4", penwidth="2",
    )
    dashboard = Node(
        "Dashboard\nindex.html + Chart.js\n4 card widgets + history",
        shape="box", style="rounded,filled", fillcolor="#fff9c4", penwidth="1",
    )
    postgres = Node(
        "PostgreSQL\nAWS RDS | sensor_data + SD columns",
        shape="cylinder", fillcolor="#c8e6c9", penwidth="2",
    )
    heroku = Node(
        "Heroku\nProcfile: gunicorn app:app\nPython 3.7.8",
        shape="box", style="rounded,filled", fillcolor="#e8f5e9", penwidth="1",
    )

    # --- Hardware / docs ---
    sw = Node(
        "SolidWorks CAD\nEMonitor enclosue.SLDASM\nbase, DHT cover, display cover, LDR cover, top cover",
        shape="box3d", fillcolor="#f3e5f5", penwidth="1",
    )
    pcb = Node(
        "EasyEDA / Gerbers\nEMonitor design.fzz\nproduction pcb.zip",
        shape="component", fillcolor="#f3e5f5", penwidth="1",
    )

    # --- Security annotation ---
    security = Node(
        "SECURITY: hardcoded DB creds in app.py\n-> move to env vars",
        shape="note", fillcolor="#ffebee", fontsize="9",
    )

    dot.node("esp32", esp32)
    dot.node("wifi", wifi)
    dot.node("oled", oled)
    dot.node("gmail", gmail)
    dot.node("sndf", sndf)
    dot.node("flask", flask)
    dot.node("dashboard", dashboard)
    dot.node("postgres", postgres)
    dot.node("heroku", heroku)
    dot.node("sw", sw)
    dot.node("pcb", pcb)
    dot.node("security", security)

    # --- Edges: device -> server pipeline ---
    dot.edge(esp32, wifi, label="connect", style="dashed", color="#1565c0", arrowhead="open")
    dot.edge(wifi, sndf, label="buffer", style="dashed")
    dot.edge(esp32, sndf, label="enqueue", style="dashed", color="#1565c0")
    dot.edge(sndf, esp32, label="drain on ack", style="dashed", color="#1565c0", constraint="false")
    dot.edge(esp32, flask, label="XML POST -> /data", color="#1565c0", penwidth="2")
    dot.edge(flask, postgres, label="SQLAlchemy persist", color="#2e7d32", penwidth="2")
    dot.edge(flask, dashboard, label="GET /", style="dashed", color="#2e7d32", constraint="false")
    dot.edge(dashboard, oled, label="browser", style="dashed", color="#2e7d32", constraint="false")
    dot.edge(heroku, flask, label="deploy", style="dashed", color="#6a1b9a", constraint="false")
    dot.edge(esp32, oled, label="I2C", style="dashed", color="#1565c0", constraint="false")
    dot.edge(esp32, gmail, label="alert", style="dashed", color="#c62828", constraint="false")
    dot.edge(sw, esp32, label="mechanical", style="dashed", color="#6a1b9a", constraint="false")
    dot.edge(pcb, esp32, label="electrical", style="dashed", color="#6a1b9a", constraint="false")
    dot.edge(flask, security, style="dashed", color="#c62828", constraint="false")

    # --- Legend ---
    legend = Node(
        "Legend\n"
        "  blue dashed: device->server flow\n"
        "  green: server->DB / UI\n"
        "  purple: deployment / hardware\n"
        "  red: security issue",
        shape="box", style="rounded,filled", fillcolor="#fafafa", penwidth="1",
    )
    dot.node("legend", legend)
    dot.edge(esp32, legend, style="invis")
    dot.edge(flask, legend, style="invis")
    dot.edge(postgres, legend, style="invis")
    dot.edge(sw, legend, style="invis")

    return dot

if __name__ == "__main__":
    build_diagram().render()