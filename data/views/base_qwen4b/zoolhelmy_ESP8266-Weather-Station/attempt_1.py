from diagrams import Cluster, Cloud, Node, Edge, EdgeStyle, Graph, Box, GraphStyle
from diagrams.onprem.iot import IotDevice, IotGateway, IotBroker, IotCloud, IotAnalytics, IotDashboard

# Define the main clusters representing the hardware and software layers
esp_cluster = Cluster("ESP8266 Microcontroller", ["ESP8266"])
openwrt_cluster = Cluster("OpenWRT Host", ["OpenWRT"])
external_cluster = Cluster("External Services", ["ThingSpeak", "GitHub"])

# Define nodes for sensors
dht22 = Node("DHT22", shape="circle", color="blue")
bmp180 = Node("BMP180", shape="circle", color="green")
uv_ml8511 = Node("ML8511 (UV)", shape="circle", color="orange")
gas_mq135 = Node("MQ135 (Gas)", shape="circle", color="purple")
noise_ky037 = Node("KY-037 (Noise)", shape="circle", color="red")

# Define software components on ESP8266
wifi_module = Node("Wi-Fi Module", shape="cloud", color="gray")
mqtt_publisher = Node("MQTT Publisher", shape="cylinder", color="darkblue")
http_server = Node("HTTP Server", shape="cylinder", color="darkblue")

# Define software components on OpenWRT
mosquitto_broker = Node("Mosquitto Broker", shape="cylinder", color="darkgreen")
mosquitto_sub = Node("mosquitto_sub", shape="cylinder", color="darkgreen")
collectd_daemon = Node("Collectd Daemon", shape="cylinder", color="darkgreen")
rrdtool = Node("RRDTool DB", shape="cylinder", color="darkgreen")
luci_ui = Node("LUCI UI", shape="cylinder", color="darkgreen")
cron_job = Node("Cron Job", shape="cylinder", color="darkgreen")

# Define external services
thingSpeak = Node("ThingSpeak", shape="cylinder", color="indigo")
github_repo = Node("GitHub Repo", shape="cylinder", color="black")

# Create edges for ESP8266 layer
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
    Edge(gas_mq135, wifi_module, style="dashed", label="ADC Pin A0")
)
esp_cluster.add(
    Edge(noise_ky037, wifi_module, style="dashed", label="ADC Pin A0 (Multiplexed)")
)

esp_cluster.add(
    Edge(wifi_module, mqtt_publisher, style="solid", color="darkblue")
)
esp_cluster.add(
    Edge(mqtt_publisher, mqtt_publisher, style="self", label="Publish Loop")
)
esp_cluster.add(
    Edge(wifi_module, http_server, style="solid", color="darkblue")
)
esp_cluster.add(
    Edge(http_server, wifi_module, style="solid", color="darkblue")
)

# Create edges for OpenWRT layer
openwrt_cluster.add(
    Edge(mosquitto_broker, mosquitto_sub, style="solid", label="Subscribe: weather/*")
)
openwrt_cluster.add(
    Edge(mosquitto_sub, mosquitto_broker, style="solid", label="Ingest Data")
)

# Add buffer file concept as a node or implicit flow
buffer_file = Node("/etc/collectd/tmp/*.txt", shape="box", color="lightgray", font_size=8)
openwrt_cluster.add(Edge(mosquitto_sub, buffer_file, style="dashed", label="Write to Disk"))
openwrt_cluster.add(Edge(buffer_file, collectd_daemon, style="solid", label="Read & Process"))

openwrt_cluster.add(
    Edge(collectd_daemon, rrdtool, style="solid", label="PUTVAL")
)
openwrt_cluster.add(
    Edge(rrdtool, luci_ui, style="solid", label="Query for Graphing")
)
openwrt_cluster.add(
    Edge(rrdtool, cron_job, style="solid", label="Data Source")
)
openwrt_cluster.add(
    Edge(cron_job, github_repo, style="solid", label="Daily Graph Push")
)

# Create edges for External Services
external_cluster.add(
    Edge(thingSpeak, wifi_module, style="dashed", label="MQTT Broker (Remote)")
)
external_cluster.add(
    Edge(thingSpeak, mosquitto_broker, style="dashed", label="MQTT Broker (Local Relay)")
)

# Connect OpenWRT to External
openwrt_cluster.add(
    Edge(external_cluster, mosquitto_broker, style="solid", color="gray", label="Network")
)

# Finalization
G = Graph()
G.add_node(esp_cluster)
G.add_node(openwrt_cluster)
G.add_node(external_cluster)

# Connect clusters
G.add(Edge(esp_cluster, openwrt_cluster, style="dotted", label="Network"))
G.add(Edge(openwrt_cluster, external_cluster, style="dotted", label="Network"))

# Render
G.render("ESP8266_Weather_Station_Architecture")