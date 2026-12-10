from diagrams import Diagram, Cluster
from diagrams.onprem.network import MQTTBroker
from diagrams.onprem.iot import ESP8266
from diagrams.onprem.device import Microcontroller
from diagrams.onprem.security import StaticIP
from diagrams.onprem.database import TimeSeriesDB
from diagrams.onprem.container import DockerContainer
from diagrams.onprem.web import WebServer
from diagrams.onprem.client import Browser
from diagrams.onprem.filestore import FileStore
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.devops import Github
from diagrams.onprem.network import LAN
from diagrams.onprem.network import WAN
from diagrams.programming.language import Bash
from diagrams.programming.framework import Python
from diagrams.generic.os import Linux
from diagrams.onprem.iac import Cron
from diagrams.generic.network import Cloud
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Arrows
from diagrams.programming.flowchart import Sequence

with Diagram("ESP8266 Weather Station Architecture", show=False):
    with Cluster("Firmware Layer (ESP8266/NodeMCU)"):
        microcontroller = Microcontroller("ESP8266\nNodeMCU")
        sensors = Cluster("Sensors")
        dht22 = Process("DHT22\n(Temp/Hum)")
        bmp180 = Process("BMP180\n(Pressure/Alt)")
        ml8511 = Process("ML8511\n(UV Index)")
        sensors >> [dht22, bmp180, ml8511]
        microcontroller << sensors
        
        with Cluster("Firmware Services"):
            mqtt_client = Process("MQTT Client")
            http_server = WebServer("HTTP 80\nDashboard")
            ntp_sync = Process("NTP Sync\n(Google/IST)")
            
            microcontroller >> mqtt_client
            microcontroller >> http_server
            ntp_sync >> microcontroller

    with Cluster("Local Network (OpenWRT Router @ 192.168.2.1)"):
        router = Cloud("OpenWRT Router")
        mosquitto = MQTTBroker("Mosquitto\nBroker")
        
        with Cluster("Automation Scripts"):
            subscriber = Bash("mosquitto-subscribe.sh\n(MQTT -> Files)")
            processor = Bash("collectd-rrdtool.sh\n(File -> RRD)")
            visualizer = Bash("rrdtool-graph.sh\n(RRD -> PNG)")
            
            subscriber << mosquitto
            processor << subscriber
            visualizer >> Github("GitHub\n/images/graph")
            visualizer << processor
        
        with Cluster("Storage & Visualization"):
            rrd_db = TimeSeriesDB("RRDTool\nDB")
            temp_files = FileStore("/etc/collectd/tmp")
            
            processor >> rrd_db
            subscriber >> temp_files
            
            grafana = Grafana("LuCI Dashboard\n& Grafana")
            rrd_db >> grafana
            mosquitto >> grafana

    # Connections
    microcontroller >> mosquitto
    microcontroller >> http_server
    
    lan = Cluster("Network Connectivity")
    lan << router
    lan << Github
    
    # LAN Connections
    http_server >> Browser("Local Browser")
    
    # WAN/Cloud Connections
    with Cluster("Cloud Integration"):
        thingSpeak = Cloud("ThingSpeak\nChannel 1927021")
        
        # The microcontroller connects directly to the cloud for critical data
        mqtt_client >> thingSpeak

    # Styling
    microcontroller = microcontroller.fill("#2ecc71").stroke("#27ae60", 2)
    router = router.fill("#3498db").stroke("#2980b9", 2)
    mosquitto = mosquitto.fill("#f1c40f").stroke("#f39c12", 2)
    thingSpeak = thingSpeak.fill("#e74c3c").stroke("#c0392b", 2)
    github = Github().fill("#f6f8fa").stroke("#333", 2)
    sensors = sensors.fill("#9b59b6").stroke("#8e44ad", 2)
    automation = Cluster().fill("#95a5a6").stroke("#7f8c8d", 2)