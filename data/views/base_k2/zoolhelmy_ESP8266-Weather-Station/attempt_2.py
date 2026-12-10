from diagrams import Diagram, Edge
from diagrams.onprem.device import Device
from diagrams.onprem.network import Switch, Nginx
from diagrams.aws.iot import IotCore
from diagrams.saas import ThingSpeak
from diagrams.onprem.analytics import Grafana
from diagrams.onprem.network import Github
from diagrams.aws.database import RDS
from diagrams.onprem.network import Mosquitto
from diagrams.onprem.analytics import RRDtool
from diagrams.aws.network import LocalNetwork
from diagrams.generic.device import Laptop
from diagrams.onprem.compute import Server

with Diagram("ESP8266 Weather Station - Three-Tier Data Pipeline", filename="weather_station_arch.png", direction="LR"):
    # Tier 1: Sensors feeding the ESP8266
    dht22 = Device("DHT22\nTemp/RH")
    bmp180 = Device("BMP180\nTemp/Pres/Alt")
    ml8511 = Device("ML8511\nUVA/UVB/DUV")
    mq135 = Device("MQ135\nGas/VOC")
    ky037 = Device("KY-037\nSound")
    esp = Device("ESP8266 NodeMCU\n80KB RAM Firmware")

    # Tier 2: OpenWRT router local infrastructure
    router = Switch("OpenWRT Router\n192.168.2.1")

    # Tier 3: Cloud
    think = ThingSpeak("ThingSpeak\nCloud IoT")

    # Data pipeline components
    broker = Mosquitto("Mosquitto Broker\nMQTTS :1883")
    collector = Server("collectd\nmosquitto_sub Collector")
    rrd = RRDtool("RRDTool\ndata/*.rrd")
    dashboard = Grafana("LuCI Dashboard\n(exec.js definitions)")
    github = Github("GitHub\nDaily Cron Graphs")

    # Web server + user
    server = Nginx("HTTP Server\nPort 80 SendHTML")
    laptop = Laptop("browsing User")

    # Sensors -> ESP8266
    for s in [dht22, bmp180, ml8511, mq135, ky037]:
        Edge(s, esp, label="read", color="lightgreen")

    # ESP8266 -> destinations
    Edge(esp, broker, label="MQTT publish 30s", color="darkgreen")
    Edge(esp, think, label="MQTT publish 30s", color="darkblue", style="-.-")
    Edge(esp, server, label="HTTP 80 SendHTML", color="lightblue")

    # Router -> local pipeline
    Edge(router, broker, label="local net")
    Edge(router, collector, label="collectd")

    # Collector -> files -> RRDTool -> outputs
    files = LocalNetwork("data/*.txt")
    Edge(collector, files, label="writes")
    Edge(collector, rrd, label="PUTVAL")
    Edge(rrd, dashboard, label="executed graphs")
    Edge(rrd, github, label="daily cron")

    # User access
    Edge(laptop, dashboard, label="browses")
    Edge(laptop, server, label="HTTP 80")

    # Annotations
    notes = LocalNetwork("Critical Issues\n- PublishTopicArr buffer overflow\n  (critical: missing +1 null terminator)\n- 80KB RAM: heap fragile (13 String args)\n- noise/VOC publishing commented out\n- unauthenticated HTTP port 80\n- plain-text MQTT (LAN scope only)")
    Edge(esp, notes, style="invis", label="")