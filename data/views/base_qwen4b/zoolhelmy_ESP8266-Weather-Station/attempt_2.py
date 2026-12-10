from diagrams.onprem.iot import IotDevice, IotGateway, IotBroker, IotCloud, IotAnalytics, IotDashboard
from diagrams.programming.flowchart import InputOutput, Decision
from diagrams.gis.data import Datacenter
from diagrams.onprem.vcs import Github

# Define the main clusters representing the hardware and software layers
esp_cluster = IotDevice("ESP8266 Weather Node", color="blue", fill_color="#e3f2fd")
openwrt_cluster = IotGateway("OpenWRT Host", color="green", fill_color="#e8f5e9")
external_cluster = IotCloud("External Services", color="gray", fill_color="#f5f5f5")

# Define nodes for sensors on ESP8266
dht22 = IotDevice("DHT22", color="blue", shape="circle", label="Temp/Humidity")
bmp180 = IotDevice("BMP180", color="blue", shape="circle", label="Pressure/Alt")
uv_ml8511 = IotDevice("ML8511", color="orange", shape="circle", label="UV Intensity")
gas_mq135 = IotDevice("MQ135", color="purple", shape="circle", label="Gas (VOC/CO2)")
noise_ky037 = IotDevice("KY-037", color="red", shape="circle", label="Noise dB")

# Define firmware/software components on ESP8266
wifi_module = IotGateway("Wi-Fi Module", color="gray", shape="cylinder", label="WiFi Init")
mqtt_publisher = IotBroker("MQTT Publisher", color="darkblue", shape="cylinder", label="MQTTPublishMosquitto")
http_server = IotDashboard("HTTP Server", color="darkblue", shape="cylinder", label="SendHTML")

# Define software components on OpenWRT
mosquitto_broker = IotBroker("Mosquitto Broker", color="darkgreen", shape="cylinder", label="Local Broker")
mosquitto_sub = IotGateway("mosquitto_sub", color="darkgreen", shape="cylinder", label="Ingest & Buffer")
collectd_daemon = IotGateway("Collectd Daemon", color="darkgreen", shape="cylinder", label="Aggregation")
rrdtool = IotAnalytics("RRDTool DB", color="darkgreen", shape="cylinder", label="Historical Storage")
luci_ui = IotDashboard("LUCI UI", color="darkgreen", shape="cylinder", label="Local Admin UI")
cron_job = IotGateway("Cron Job", color="darkgreen", shape="cylinder", label="Graph Generator")

# Define external services
thingSpeak = IotCloud("ThingSpeak", color="indigo", shape="cylinder", label="Remote Analytics")
github_repo = Github("GitHub Repo", color="black", shape="cylinder", label="Image Push")

# Create edges for ESP8266 layer (Sensors to WiFi)
esp_cluster.add(
    Edge(dht22, wifi_module, style="dashed", label="1-Wire/Digital")
)
esp_cluster.add(
    Edge(bmp180, wifi_module, style="dashed", label="I2C")
)
esp_cluster.add(
    Edge(uv_ml8511, wifi_module, style="dashed", label="ADC Pin A0")
)
esp_cluster.add(
    Edge(gas_mq135, wifi_module, style="dashed", label="ADC Pin A0 (Multiplexed)")
)
esp_cluster.add(
    Edge(noise_ky037, wifi_module, style="dashed", label="ADC Pin A0 (Multiplexed)")
)

# ESP8266 Internal Logic
esp_cluster.add(
    Edge(wifi_module, mqtt_publisher, style="solid", label="MQTT Publish")
)
esp_cluster.add(
    Edge(wifi_module, http_server, style="solid", label="HTTP Serve")
)

# MQTT Broker Configuration (Local)
openwrt_cluster.add(
    Edge(mosquitto_broker, mosquitto_sub, style="solid", label="Subscribe: weather/*")
)
openwrt_cluster.add(
    Edge(mosquitto_sub, mosquitto_broker, style="solid", label="Ingest Data")
)

# Add buffer file concept
buffer_file = IotAnalytics("/etc/collectd/tmp/*.txt", color="lightgray", shape="box", font_size=8)
openwrt_cluster.add(Edge(mosquitto_sub, buffer_file, style="dashed", label="Write to Disk"))
openwrt_cluster.add(Edge(buffer_file, collectd_daemon, style="solid", label="Read & Process"))

# Data Aggregation and Storage
openwrt_cluster.add(
    Edge(collectd_daemon, rrdtool, style="solid", label="PUTVAL")
)
openwrt_cluster.add(
    Edge(rrdtool, luci_ui, style="solid", label="Query for Graphing")
)
openwrt_cluster.add(
    Edge(rrdtool, cron_job, style="solid", label="Data Source")
)

# CI/CD Pipeline
openwrt_cluster.add(
    Edge(cron_job, github_repo, style="solid", label="Daily Graph Push")
)

# MQTT Broker Configuration (External - ThingSpeak)
# Note: ThingSpeak acts as a remote broker.
external_cluster.add(
    Edge(thingSpeak, mosquitto_sub, style="dashed", label="Remote MQTT Broker")
)

# Network Connections
G = Graph()
G.add_node(esp_cluster)
G.add_node(openwrt_cluster)
G.add_node(external_cluster)

# Connect layers
G.add(Edge(esp_cluster, openwrt_cluster, style="dotted", label="Network"))
G.add(Edge(openwrt_cluster, external_cluster, style="dotted", label="Network"))
G.add(Edge(esp_cluster, external_cluster, style="dashed", label="MQTT Network (Direct)"))

# Render
G.render("ESP8266_Weather_Station_Architecture")