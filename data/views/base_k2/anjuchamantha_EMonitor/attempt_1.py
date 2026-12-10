import graphviz
from graphviz.graph import Graph
from graphviz.node import Node
from graphviz.edge import Edge


def build_diagram():
    dot = Graph("EMonitor", format="png")
    dot.attr(rankdir="LR")
    dot.attr("fontname", "Helvetica")

    # --- Legend ---
    legend = Node("Legend", shape="box", style="rounded,filled", fillcolor="#f0f0f0", size="7,1.2")
    dot.node("legend", legend)

    # --- Device layer ---
    esp32 = Node("ESP32 Firmware\nPlatformIO (Arduino) | Sensors: DHT11, BMP085 SPI, LDR\nState machine: collect -> CAP XML -> buffer -> drain",
                 shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="2")
    wifi = Node("WiFi\n2.4 GHz / blocking connect\nNTP sync (+5:30 Sri Lanka)",
                shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1")
    oled = Node("OLED 128x64\nSSD1306 I2C display\nlive readings + buffer status",
                shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1")
    gmail = Node("Gmail SMTP\nimplicit TLS :465\ntemp > 40 C, 1 email / 5 min",
                 shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1")
    storeandforward = Node("Store-and-Forward\n11 queues: msg_id, identifier, timestamp,\n4 means + 4 SDs (FIFO drain on ack)",
                            shape="box", style="rounded,filled", fillcolor="#e3f2fd", penwidth="1")

    # --- Server layer ---
    flask = Node("Flask Server\napp.py | SQLAlchemy: sensor_data table\nPOST /data -> parse CAP XML -> DB",
                 shape="box", style="rounded,filled", fillcolor="#fff9c4", penwidth="2")
    dashboard = Node("Dashboard\nindex.html (Jinja2) + Chart.js\n4 card widgets + 20-row history table",
                     shape="box", style="rounded,filled", fillcolor="#fff9c4", penwidth="1")
    postgres = Node("PostgreSQL\nAWS RDS | sensor_data + SD columns",
                    shape="cylinder", fillcolor="#c8e6c9", penwidth="2")
    heroku = Node("Heroku Deployment\ngunicorn | Python 3.7.8 (runtime.txt)",
                  shape="box", style="rounded,filled", fillcolor="#e8f5e9", penwidth="1")

    # --- Hardware / docs ---
    sw = Node("SolidWorks CAD\nEMonitor enclosure SLDASM\nbase, DHT cover, display cover, LDR cover, top cover",
              shape="box3d", fillcolor="#f3e5f5", penwidth="1")
    pcb = Node("EasyEDA / Gerbers\nEMonitor design.fzz\nproduction PCB zip",
               shape="component", fillcolor="#f3e5f5", penwidth="1")

    # --- Security annotation ---
    security = Node("SECURITY: hardcoded DB credentials in app.py -> move to env vars",
                    shape="note", fillcolor="#ffebee", fontsize="9")

    # --- Edges (device -> server) ---
    dot.edge(esp32, wifi, label="connect", style="dashed", color="#1565c0", arrowhead="open")
    dot.edge(wifi, storeandforward, label="buffer", style="dashed")
    dot.edge(storeandforward, esp32, label="drain on ack", style="dashed", constraint="false")
    dot.edge(esp32, flask, label="POST XML -> /data", color="#1565c0", penwidth="2")
    dot.edge(flask, postgres, label="SQLAlchemy persist", color="#2e7d32", penwidth="2")
    dot.edge(flask, dashboard, label="GET /", style="dashed", color="#2e7d32", constraint="false")
    dot.edge(dashboard, server_user := Node("User", shape="user", fillcolor="#e0f7fa"),
             label="browser", style="dashed", constraint="false")
    dot.edge(heroku, flask, label="deploy", style="dashed", color="#6a1b9a", constraint="false")
    dot.edge(esp32, oled, label="I2C", style="dashed", constraint="false")
    dot.edge(esp32, gmail, label="alert", style="dashed", color="#c62828", constraint="false")
    dot.edge(sw, esp32, label="mechanical", style="dashed", color="#6a1b9a", constraint="false")
    dot.edge(pcb, esp32, label="electrical", style="dashed", color="#6a1b9a", constraint="false")
    dot.edge(flask, security, style="dashed", color="#c62828", constraint="false")

    # Legend entries
    dot.edge(esp32, legend, style="invis")
    dot.edge(wifi, legend, style="invis")
    dot.edge(flask, legend, style="invis")
    dot.edge(postgres, legend, style="invis")

    return dot
