from diagrams import Diagram, Node
from diagrams.onprem.iot import Sensor
from diagrams.onprem.device import RaspberryPi
from diagrams.onprem.iot import PubSub
from diagrams.onprem.database import MemoryDB
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.network import Wifi
from diagrams.programming.language import Cpp
from diagrams.programming.language import Python
from diagrams.programming.framework import NodeRed
from diagrams.gis.server import GeoServer
from diagrams.onprem.aggregator import FluentBit
from diagrams.onprem.inmemory import Redis
from diagrams.generics import Box, Text

with Diagram("IoT Nuclear Radiation Sensor Architecture", show_owner=True, orientations="LR", direction="TB"):
    
    # --- Physical Layer / Hardware ---
    with SubGraph("Hardware Layer"):
        esp = RaspberryPi("WEMOS D1 Mini Pro", "ESP8266EX")
        gm_sensor = Sensor("Geiger-Müller Tube", "380V DC")
        spi_logger = Box("SPI Rad Logger", "SPI Flash / EEPROM")
        dc_dc = Box("DC-DC Converter", "12V -> 5V")
        enclosure = Box("Enclosure", "Waterproof ABS")
        
        gm_sensor >> esp
        dc_dc >> esp
        spi_logger >> esp
    
    # --- Edge Layer (Firmware) ---
    with SubGraph("Edge Firmware Logic"):
        app_core = Node("IoT_nuclear_radiation_sensor.ino", "Main Loop")
        conf_header = Node("settings.h", "Config: WiFi/MQTT")
        interrupt_handler = Node("attachInterrupt", "ICACHE_RAM_ATTR")
        
        esp & interrupt_handler
        interrupt_handler >> app_core
        app_core >> conf_header
        esp & app_core
        
        # Local Debugging Path
        serial_debug = Node("Serial Monitor", "PC Bridge")
        esp >> serial_debug
        
        # Local Storage Path
        esp >> spi_logger
    
    # --- Network Layer ---
    with SubGraph("Network Transport"):
        wifi_module = Wifi("Wi-Fi Interface", "2.4GHz")
        mqtt_broker = PubSub("MQTT Broker", "HiveMQ / Private")
        
        wifi_module >> esp
        esp >> mqtt_broker
        mqtt_broker & PubSub("Topic: /canamunt/meteo/radiation_sensor/cpm")
    
    # --- Middleware & Processing ---
    with SubGraph("Middleware & Visualization"):
        nodered_basic = NodeRed("Node-RED Flow", "BASIC Mode")
        nodered_full = NodeRed("Node-RED Flow", "FULL Mode")
        
        mqtt_broker >> nodered_basic
        mqtt_broker >> nodered_full
        
        # Data Processing
        cpm_calc = Node("CPM Calculation", "Counts Per Minute")
        dose_conv = Node("Dose Conversion", "nSv = CPM * 0.0065")
        
        nodered_basic >> cpm_calc >> dose_conv
        
        # Visualization Destinations
        grafana = Grafana("Grafana Dashboard", "Historical Graphs")
        gis_map = GeoServer("GMC.MAP GIS", "Real-time Map Plotting")
        
        dose_conv >> grafana
        dose_conv >> gis_map
        
        # Alerting & Logging
        alerting = Node("Alerts", "Threshold Checks")
        log_agg = FluentBit("Log Aggregator", "Enrichment")
        
        nodered_full >> alerting
        nodered_full >> log_agg
    
    # --- Users & External Systems ---
    user = Node("Developer/Admin", "Human Operator")
    
    user >> esp
    user >> nodered_basic
    user >> nodered_full

show_info()