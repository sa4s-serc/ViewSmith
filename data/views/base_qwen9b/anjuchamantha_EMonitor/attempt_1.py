from diagrams import Diagram, Cluster
from diagrams.onprem.device import Device
from diagrams.onprem.language import Cpp
from diagrams.onprem.network import Http, Wifi, Email
from diagrams.onprem.cloud import Server, Database
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Flask
from diagrams.programming.language import Python
from diagrams.onprem.display import Monitor
from diagrams.onprem.security import Firewall
from diagrams.programming.language import Javascript
from diagrams.onprem.graphics import Chart

with Diagram("EMonitor IoT Architecture", show=False):
    
    # --- Perception Layer (Edge) ---
    with Cluster("Perception Layer (Edge Device - ESP32)":
        esp32 = Device("ESP32 MCU", direction="left")
        sensors = Cpp("Sensors\n(DHT11, BMP085, LDR)")
        stats_logic = Cpp("Edge Stats\n(Mean, SD Calc)")
        oled = Monitor("OLED Display")
        
        esp32 >> sensors >> stats_logic >> oled
    )
    
    # --- Communication Layer ---
    with Cluster("Communication Layer":
        wifi_link = Wifi("Wi-Fi")
        network_bridge = Http("HTTP POST\n(CAP-XML)")
        buffer_queue = Firewall("Buffer Queue\n(Store-and-Forward)")
        
        esp32 >> wifi_link >> network_bridge >> buffer_queue
    )
    
    # --- Application Layer (Cloud) ---
    with Cluster("Application Layer (Cloud/Server)":
        flask_app = Flask("Flask Backend\n(app.py)")
        db = PostgreSQL("PostgreSQL\nDB")
        dashboard = Chart("Dashboard\n(Chart.js + Jinja2)")
        
        flask_app >> db
        flask_app >> dashboard
    )
    
    # --- External Systems ---
    with Cluster("External Services":
        smtp_server = Email("SMTP Server\n(Alerts)")
        # User Client
        user_client = Device("User Client")
    ):
        smtp_server >> user_client
        flask_app >> smtp_server
        
        # Connections to Server
        network_bridge << flask_app
        dashboard << user_client
        
        # Buffer Recovery
        buffer_queue >> network_bridge

    # Styling
    esp32.fillcolor = "lightblue"
    esp32.strokecolor = "blue"
    flask_app.fillcolor = "lightyellow"
    flask_app.strokecolor = "orange"
    db.fillcolor = "lightgreen"
    db.strokecolor = "green"