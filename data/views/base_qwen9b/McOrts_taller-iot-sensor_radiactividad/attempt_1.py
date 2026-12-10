from diagrams import Diagram, User
from diagrams.onprem.device import RaspberryPi
from diagrams.onprem.iot import Sensor
from diagrams.onprem.network import Wifi
from diagrams.onprem.iot import PubSub
from diagrams.onprem.database import MemoryDB
from diagrams.onprem.monitoring import Grafana
from diagrams.programming.language import Cpp
from diagrams.programming.language import Python
from diagrams.programming.framework import NodeRed
from diagrams.k8s.compute import Pod
from diagrams.aws.iot import IoT
from diagrams import Container

with Diagram("IoT Nuclear Radiation Sensor Architecture", show_owner=True, orientations="LR"):
    with SubDiagramWrapper("Edge Layer"):
        esp = RaspberryPi("WEMOS D1 Mini Pro")
        gm_sensor = Sensor("GM Tube Sensor")
        spi_logger = Pod("SPI Rad Logger Module")
        
        gm_sensor >> esp
        esp >> spi_logger
        esp & Wifi("Wi-Fi Interface")
        
        esp & Cpp("Firmware: IoT_nuclear_radiation_sensor.ino")
        esp & Cpp("Config: settings.h")
        
    with SubDiagramWrapper("Network Layer"):
        mqtt_broker = PubSub("MQTT Broker (HiveMQ)")
        esp >> mqtt_broker
        
    with SubDiagramWrapper("Middleware Layer"):
        nodered = NodeRed("Node-RED Flow")
        mqtt_broker >> nodered
        
        nodered >> Grafana("Grafana Dashboard")
        nodered >> Grafana("GMC.MAP GIS Integration")
        
    User("Developer/Admin") >> esp
    User("Developer/Admin") >> nodered

show_info()