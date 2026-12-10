from diagrams import Diagram, Cluster, SubGraph
from diagrams.onprem.iot import ESP8266
from diagrams.onprem.device import Sensor
from diagrams.onprem.network import MQTTBroker, HTTP
from diagrams.generic.network import Cloud
from diagrams.programming.language import Bash
from diagrams.onprem.database import TimeSeriesDB
from diagrams.onprem.filestore import FileStore
from diagrams.onprem.vcs import GitHub
from diagrams.onprem.client import Browser
from diagrams.generic.os import Linux
from diagrams.onprem.security import StaticIP

with Diagram("Zoolhelmy ESP8266 Weather Station Architecture", show=False, direction="TB"):
    
    # --- Firmware Layer ---
    with Cluster("Firmware Layer (ESP8266/NodeMCU)", fill="#e8f8f5", stroke="#1abc9c"):
        microcontroller = ESP8266("NodeMCU\n(Static IP)")
        
        with Cluster("Sensor Array"):
            dht22 = Sensor("DHT22\n(Temp/Hum)")
            bmp180 = Sensor("BMP180\n(Pressure/Alt)")
            ml8511 = Sensor("ML8511\n(UV Index)")
            # mq135 = Sensor("MQ135\n(VOC - Pending)") # Deferred
            # ky037 = Sensor("KY037\n(Ambient Noise - Pending)") # Deferred
            
            sensors = [dht22, bmp180, ml8511]
            microcontroller >> sensors
        
        with Cluster("Microcontroller Services"):
            mqtt_publisher = HTTP("MQTT Publisher\n(30s Interval)")
            http_server = HTTP("Embedded HTTP\n(Dashboard on Port 80)")
            ntp_client = HTTP("NTP Client\n(Google/IST)")
            
            microcontroller >> mqtt_publisher
            microcontroller >> http_server
            ntp_client >> microcontroller

    # --- Network Layer ---
    with Cluster("Local Network (OpenWRT Router)", fill="#eaf2f8", stroke="#3498db"):
        router = Linux("OpenWRT Router\n(192.168.2.1)")
        
        with Cluster("MQTT Infrastructure"):
            mosquitto = MQTTBroker("Mosquitto Broker")
            router >> mosquitto
            
            # Data Flow: Device -> Router -> Broker
            mqtt_publisher >> mosquitto
        
        with Cluster("Automation Pipeline"):
            subscriber = Bash("mosquitto-subscribe.sh")
            processor = Bash("collectd-rrdtool.sh")
            visualizer = Bash("rrdtool-graph-github.sh")
            cron = Bash("Cron Job")
            
            # Pipeline: Subscribe -> Process -> Visualize
            mosquitto >> subscriber
            subscriber >> processor
            processor >> visualizer
            visualizer >> github
            
            # Scheduling
            cron << visualizer
        
        with Cluster("Data Storage & Dashboard"):
            temp_files = FileStore("/etc/collectd/tmp")
            rrd_db = TimeSeriesDB("RRDTool Database")
            
            subscriber >> temp_files
            temp_files >> processor
            processor >> rrd_db
            
            # Visualization
            github = GitHub("GitHub\n/images/graph\n(GitOps)")
            
            # Dashboard Options
            luci_dashboard = HTTP("LuCI Dashboard\n(Widget)")
            embedded_ui = HTTP("Embedded UI")
            
            rrd_db >> luci_dashboard
            mqtt_publisher >> embedded_ui

    # --- External / Cloud Layer ---
    with Cluster("Cloud Integration", fill="#fdedec", stroke="#e74c3c"):
        thingSpeak = Cloud("ThingSpeak\nChannel 1927021")
        
        # Direct connection from device for critical data
        mqtt_publisher >> thingSpeak
        
        # Remote Dashboard (Implicit via ThingSpeak)
        browser = Browser("Remote Browser\n(MATLAB/Web)")
        thingSpeak >> browser

    # --- Styling ---
    microcontroller = microcontroller.fill("#27ae60").stroke("#219150")
    sensors = [s.fill("#f39c12").stroke("#d35400") for s in sensors]
    router = router.fill("#2980b9").stroke("#1f618d")
    mosquitto = mosquitto.fill("#f1c40f").stroke("#f39c12")
    thingSpeak = thingSpeak.fill("#c0392b").stroke("#a93226")
    github = github.fill("#333333").stroke("#000000")
    automation = [s.fill("#95a5a6").stroke("#7f8c8d") for s in [subscriber, processor, visualizer, cron]]