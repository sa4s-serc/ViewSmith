from diagrams.general import OnPrem
from diagrams.programming.flowchart import Action, Decision
from diagrams.onprem.vcs import Github
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.iot import IotDevice, IotBroker

# Define the main clusters representing the hardware and software layers
esp8266_layer = OnPrem("ESP8266 Weather Station", color="#2c3e50", fill_color="#ecf0f1")
openwrt_layer = OnPrem("OpenWRT Host", color="#2980b9", fill_color="#ebf5fb", shape="cylinder")
external_layer = OnPrem("External Services", color="#c0392b", fill_color="#fadbd8")

# Define nodes for sensors on ESP8266
dht22 = IotDevice("DHT22", color="#3498db", shape="circle", label="Temp/Humidity", fill_color="#3498db")
bmp180 = IotDevice("BMP180", color="#9b59b6", shape="circle", label="Pressure/Alt", fill_color="#9b59b6")
uv_ml8511 = IotDevice("ML8511", color="#e67e22", shape="circle", label="UV/Analog", fill_color="#e67e22")
gas_mq135 = IotDevice("MQ135", color="#e67e22", shape="circle", label="Gas/VOC", fill_color="#e67e22", style="dashed")
noise_ky037 = IotDevice("KY-037", color="#e67e22", shape="circle", label="Noise/dB", fill_color="#e67e22", style="dashed")

# Define firmware/software components on ESP8266
wifi_module = IotDevice("Wi-Fi Module", color="#7f8c8d", shape="cylinder", label="WiFi Init", fill_color="#7f8c8d")
mqtt_publisher = IotBroker("MQTT Publisher", color="#2c3e50", shape="cylinder", label="MQTTPublishMosquitto", fill_color="#2c3e50")
http_server = OnPrem("HTTP Server", color="#2c3e50", shape="cylinder", label="SendHTML", fill_color="#2c3e50")
adc_switch = OnPrem("ADC Switch", color="#f39c12", shape="box", label="Future: Hardware Multiplexer", fill_color="#f39c12", style="dashed")

# Define software components on OpenWRT
mosquitto_broker = IotBroker("Mosquitto Broker", color="#16a085", shape="cylinder", label="Local Broker", fill_color="#16a085")
mosquitto_sub = OnPrem("mosquitto_sub", color="#16a085", shape="cylinder", label="Ingest & Buffer", fill_color="#16a085")
collectd_daemon = OnPrem("Collectd Daemon", color="#16a085", shape="cylinder", label="Aggregation", fill_color="#16a085")
rrdtool = OnPrem("RRDTool DB", color="#16a085", shape="database", label="Historical Storage", fill_color="#16a085")
luci_ui = OnPrem("LUCI UI", color="#16a085", shape="cylinder", label="Local Admin UI", fill_color="#16a085")
cron_job = OnPrem("Cron Job", color="#16a085", shape="action", label="Graph Generator", fill_color="#16a085")

# Define external services
thingSpeak = OnPrem("ThingSpeak", color="#2980b9", shape="cylinder", label="Remote Analytics/Broker", fill_color="#2980b9")
github_repo = Github("GitHub Repo", color="#000", shape="cylinder", label="Image Push/Health Check", fill_color="#000")

# Create edges for ESP8266 layer (Sensors to WiFi/ADC)
# Note: Advertising that sensors 3,4,5 share the pin due to current constraints
esp8266_layer.add(
    Edge(dht22, wifi_module, style="solid", label="1-Wire/Digital")
)
esp8266_layer.add(
    Edge(bmp180, wifi_module, style="solid", label="I2C")
)

# ADC Pin Sharing Visualization
esp8266_layer.add(
    Edge(uv_ml8511, wifi_module, style="dotted", label="ADC Pin A0 (Shared)")
)
esp8266_layer.add(
    Edge(gas_mq135, wifi_module, style="dotted", label="ADC Pin A0 (Shared)")
)
esp8266_layer.add(
    Edge(noise_ky037, wifi_module, style="dotted", label="ADC Pin A0 (Shared)")
)

# Future roadmap visualization
esp8266_layer.add(
    Edge(wifi_module, adc_switch, style="dashed", label="Future: Hardware ADC Switch")
)

# ESP8266 Internal Logic
esp8266_layer.add(
    Edge(wifi_module, mqtt_publisher, style="solid", label="MQTT Publish")
)
esp8266_layer.add(
    Edge(wifi_module, http_server, style="solid", label="HTTP Serve")
)

# MQTT Broker Configuration (Local)
openwrt_layer.add(
    Edge(mosquitto_broker, mosquitto_sub, style="solid", label="Subscribe: weather/*")
)
openwrt_layer.add(
    Edge(mosquitto_sub, mosquitto_broker, style="solid", label="Ingest Data")
)

# Add buffer file concept (Intermediate Sink)
buffer_file = OnPrem("Buffer Files (/tmp)", color="#bdc3c7", shape="box", label="Atomic Read Source", fill_color="#bdc3c7")
openwrt_layer.add(Edge(mosquitto_sub, buffer_file, style="dashed", label="Write to Disk"))
openwrt_layer.add(Edge(buffer_file, collectd_daemon, style="solid", label="Read & Process"))

# Data Aggregation and Storage
openwrt_layer.add(
    Edge(collectd_daemon, rrdtool, style="solid", label="PUTVAL")
)
openwrt_layer.add(
    Edge(rrdtool, luci_ui, style="solid", label="Query for Graphing")
)
openwrt_layer.add(
    Edge(rrdtool, cron_job, style="solid", label="Data Source")
)

# CI/CD Pipeline
openwrt_layer.add(
    Edge(cron_job, github_repo, style="solid", label="Daily Graph Push")
)

# MQTT Broker Configuration (External - ThingSpeak)
# Note: ThingSpeak acts as a remote broker.
external_layer.add(
    Edge(thingSpeak, mosquitto_sub, style="dashed", label="Remote MQTT Broker")
)

# Network Connections
G = Graph()
G.add_node(esp8266_layer)
G.add_node(openwrt_layer)
G.add_node(external_layer)

# Connect layers
G.add(Edge(esp8266_layer, openwrt_layer, style="dotted", label="Local Area Network"))
G.add(Edge(openwrt_layer, external_layer, style="dotted", label="Internet"))
G.add(Edge(esp8266_layer, external_layer, style="dashed", label="MQTT Network (Direct)"))

# Render
G.render("ESP8266_Weather_Station_Architecture")