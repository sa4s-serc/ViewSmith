from diagrams import Diagram, Edge
from diagrams.onprem.device import Device
from diagrams.onprem.network import Switch, Nginx
from diagrams.aws.iot import IotCore
from diagrams.saas import ThingSpeak
from diagrams.onprem.database import MariaDB
from diagrams.onprem.analytics import Grafana
from diagrams.onprem.network import Github
from diagrams.onprem.analytics import RRDtool
from diagrams.onprem.network import Mosquitto
from diagrams.database import Postgresql
from diagrams.generic.device import Laptop
from diagrams.onprem.network import LocalNetwork

with Diagram("IoT Weather Station Architecture", filename="weather_station_arch.png", direction="LR"):
    # Sensors feeding the ESP8266
    dht22 = Device("DHT22\nTemp/RH")
    bmp180 = Device("BMP180\nTemp/Pressure/Alt")
    ml8511 = Device("ML8511\nUVA/UVB/DUV")
    mq135 = Device("MQ135\nGas/VOC")
    ky037 = Device("KY-037\nSound")
    esp = Device("ESP8266\nNodeMCU Firmware", direction="down")
    sensors = [dht22, bmp180, ml8511, mq135, ky037]

    # Local LAN infrastructure
    router = Switch("OpenWRT Router\n192.168.2.1")
    broker = Mosquitto("Mosquitto Broker\nMQTT :1883")

    # Cloud destinations
    think = ThingSpeak("ThingSpeak\nCloud IoT")

    # Data pipeline components
    collector = LocalNetwork("collectd\nmosquitto_sub Collector")
    rrd = RRDtool("RRDTool\ndata/*.rrd")
    dashboard = Grafana("Grafana\nLuCI Dashboard")
    github = Github("GitHub\nDaily Cron Graphs")

    # Web/Server components
    server = Nginx("HTTP Server\nPort 80 / SendHTML")
    laptop = Laptop("browsing User")

    # Connections: sensors -> ESP8266
    for s in sensors:
        Edge(s, esp, label="read", color="lightgreen")

    # ESP8266 -> OpenWRT broker (MQTT)
    Edge(esp, broker, label="MQTT publish\n30s interval", color="darkgreen")
    Edge(esp, think, label="MQTT publish\n30s interval", style="-.-", color="darkblue")
    Edge(esp, server, label="HTTP 80\nSendHTML", color="lightblue")

    # OpenWRT router connects to broker and collector
    Edge(router, broker, label="local network")
    Edge(router, collector, label="collectd")

    # Collector -> files -> RRDTool
    files = LocalNetwork("data/*.txt\nsample snapshots")
    Edge(collector, files, label="writes")
    Edge(broker, files, label="MQTT storage", style="-.-")

    # RRDTool pipeline
    Edge(collector, rrd, label="PUTVAL")
    Edge(rrd, dashboard, label="executed graphs")
    Edge(rrd, github, label="daily cron")

    # User and dashboard access
    Edge(laptop, dashboard, label="browses")
    Edge(laptop, server, label="HTTP 80")

    # Metadata annotations
    Edge(esp, LocalNetwork("Notes:\n\n- 80KB RAM: fix\n  PublishTopicArr overflow\n- noise/VOC commented out\n- unauthenticated HTTP\n- plain-text MQTT"),
         style="invis")