from diagrams import Diagram, Cluster
from diagrams.generic.os import Linux, IoTDevice
from diagrams.onprem.network import Network, Switch, Router
from diagrams.onprem.container import Docker, Container
from diagrams.onprem.vcs import Git
from diagrams.onprem.messaging import MessageBroker, Kafka
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.security import OAuth2Proxy
from diagrams.onprem.monitoring import Grafana
from diagrams.generic.network import Internet
from diagrams.generic.blank import Blank
from diagrams.programming.language import Java, C, Python
from diagrams.programming.framework import Spring
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.groupware import Nextcloud
from diagrams.onprem.auth import Boundary

with Diagram("GatewayXM IoT Architecture", filename="gatewayxm_architecture", direction="LR", outformat="png"):
    # Operating System Layer
    linux = Linux("ResinOS (Yocto Linux)")

    # Docker containerization managed by Resin.io
    docker = Docker("Docker Containers")
    linux --> docker

    with Cluster("Eclipse Kura Middleware (OSGi Services)") as kura:
        # Kura provides Asset, Channel, Driver services
        kura_bundle = Container("Kura Bundle\n(GatewayXM-Kura-Tb-Bundle)")
        kura_bundle.style.filled = True
        kura_bundle.style.color = "#00A8E8"
        # Kura built-in Artemis MQTT broker
        mqtt_broker = MessageBroker("Artemis MQTT Broker")
        mqtt_broker.style.color = "#FF00FF"
        # Kura web UI on port 1234
        kura_webui = Container("Kura Web UI\n(port 1234)")
        kura_webui.style.color = "#00FF00"
        kura_bundle --> mqtt_broker
        kura_bundle --> kura_webui

    # Sensor Sources
    modbus = Container("ModBus Smart Meter\n(TCP/RTU)")
    modbus.style.color = "#FF9933"
    esp8266 = Container("ESP8266/ESP32 Sensor Node\n(Arduino)")
    esp8266.style.color = "#FF9933"

    # Wireless mesh network topology
    with Cluster("Wireless Mesh Network") as mesh:
        esp8266b = Container("ESP8266/ESP32 Mesh Node")
        esp8266b.style.color = "#FF9933"
        esp8266 --> esp8266b
        esp8266b --> esp8266b  # self-healing mesh loop

    # Gateway XM bundle via Docker
    gateway_bundle = Container("GatewayXM-Kura-Tb-Bundle\n(OSGi Component Services)")
    gateway_bundle.style.color = "#0066CC"
    docker --> gateway_bundle

    # Repository orchestration
    with Cluster("GatewayXM Meta-Repository") as repo:
        git = Git("Git Submodules\n(GitSubmodules)")
        gateway_bundle --> git
        # Submodules
        stack = Container("GatewayXM-Agile-Stack\n(Resin.io Containers)")
        stack.style.color = "#333333"
        bundle = Container("GatewayXM-Kura-Tb-Bundle\n(Kura Bundle)")
        sensor = Container("GatewayXM-Sensor-Node\n(Arduino Firmware)")
        stack --> git
        bundle --> git
        sensor --> git

    # Thingsboard Cloud Platform
    tb = Container("Thingsboard IoT Platform")
    tb.style.color = "#00FF00"
    gateway_bundle --> tb

    # Communication flows
    mqtt_broker --> gateway_bundle
    modbus --> mqtt_broker
    esp8266 --> mqtt_broker
    gateway_bundle --> tb

    # Security: device access tokens
    auth = OAuth2Proxy("Device Access Tokens")
    auth.style.color = "#FF0000"
    gateway_bundle --> auth
    auth --> tb

    # Web UI access
    kura_webui --> "Port 1234"

    # Cloud management (Resin.io / Balena)
    resin_cloud = Container("Resin.io / Balena Cloud")
    resin_cloud.style.color = "#FF00FF"
    docker --> resin_cloud
    resin_cloud --> gateway_bundle

    # OTA updates
    ota = Container("OTA Updates")
    ota.style.color = "#FF00FF"
    gateway_bundle --> ota
    sensor --> ota

    # Telemetry data flows to cloud
    tb --> Internet("Telemetry Data\nto Thingsboard")

    # Visualization
    viz = Container("Telemetry Visualization\n(Dashboards)")
    tb --> viz

    # Monitoring
    grafana = Grafana("Monitoring")
    gateway_bundle --> grafana

    # Tooling / meta
    airflow = Airflow("CI/CD Pipeline")
    github = GithubActions("Github Actions")
    airflow --> github
    github --> repo

    # Repository README documentation
    readme = Blank("README.md")
    readme --> repo