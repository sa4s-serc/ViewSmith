from diagrams import Diagram, Cluster, SubGraph
from diagrams.onprem.device import Device, GenericDevice
from diagrams.onprem.network import Wifi, Http, Email, Internet
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Flask
from diagrams.programming.language import Python, Cpp
from diagrams.onprem.graphics import Chart
from diagrams.onprem.display import Monitor
from diagrams.onprem.security import Firewall
from diagrams.onprem.queue import Queue
from diagrams.k8s.controlplane import API

with Diagram("EMonitor IoT Architecture: Tiered Edge-to-Cloud System", show=False, direction="TB", ratio="compress"):
    
    # --- Perception Layer (Edge Device) ---
    with Cluster("Perception Layer (Edge Device - ESP32)", fillcolor="#e1f5fe", strokecolor="#01579b"):
        esp32_device = Device("ESP32 MCU", width=2.0)
        sensors = Cpp("Sensors\n(DHT11, BMP085, LDR)")
        edge_logic = Cpp("Edge Processing\n(Mean, SD Calc)")
        oled = Monitor("OLED Display\n(SSD1306)")
        alert_logic = Cpp("Alert Logic\n(Temp > 40°C)")
        
        esp32_device >> sensors >> edge_logic >> oled
        edge_logic >> alert_logic

    # --- Communication Layer ---
    with Cluster("Communication Layer", fillcolor="#fff3e0", strokecolor="#e65100"):
        wifi = Wifi("Wi-Fi")
        http_conn = Http("HTTP POST\n(CAP-XML)")
        buffer = Queue("Buffer Queue\n(Store-and-Forward)")
        
        esp32_device >> wifi >> http_conn >> buffer

    # --- Application Layer (Cloud/Server) ---
    with Cluster("Application Layer (Cloud/Server)", fillcolor="#e8f5e9", strokecolor="#1b5e20"):
        flask_app = Flask("Flask Backend\n(app.py)")
        db = PostgreSQL("PostgreSQL\nDB")
        
        flask_app >> db
        
        # Visualization Component (Conceptual)
        user_client = GenericDevice("User Dashboard\n(Chart.js + Jinja2)")
        flask_app >> user_client

    # --- External Systems ---
    with Cluster("External Services", fillcolor="#f3e5f5", strokecolor="#4a148c"):
        smtp_server = Email("SMTP Server\n(Alerts)")
        
        flask_app >> smtp_server

    # --- Connections & Flows ---
    # Server Connection
    http_conn << flask_app
    
    # Buffer Recovery (Store-and-Forward)
    buffer >> http_conn
    
    # User Interaction
    user_client >> flask_app

    # --- Legend/Annotations ---
    with Cluster("Design Patterns", fillcolor="#eeeeee", strokecolor="#333333", tooltip="Key Architectural Patterns"):
        pattern1 = API("Producer-Consumer\n(Buffering)")
        pattern2 = API("Edge Computing\n(Local Stats)")
        pattern3 = API("MVC\n(Frontend/Backend)")
        
        pattern1 >> pattern2 >> pattern3