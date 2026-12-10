from diagrams import Diagram, Cluster
from diagrams.onprem.iot import NodeMCU, Microcontroller
from diagrams.onprem.network import Wifi
from diagrams.onprem.database import MessageBroker
from diagrams.onprem.compute import Server
from diagrams.aws.iot import IotMqtt
from diagrams.programming.language import Python
from diagrams.onprem.container import Docker
from diagrams.onprem.security import Firewall
from diagrams.azure.compute import VM
from diagrams.generic.network import Cloud
from diagrams.programming.framework import Spring
from diagrams.onprem.iac import Terraform

with Diagram("GatewayXM IoT Edge Architecture", show_nested=False, direction="RL"):

    # --- Actors ---
    user = Python("Fleet Manager", <<class>>)
    external_devices = Cluster("External Hardware Sources")
    industrial_meter = NodeMCU("Industrial ModBus Meter")
    sensor_ap = Microcontroller("ESP8266/ESP32 (AP)")
    sensor_mesh = Microcontroller("ESP8266/ESP32 (Mesh)")

    # --- Edge Network & Connectivity ---
    with Cluster("Edge Network Topology"):
        internal_broker = MessageBroker("Artemis MQTT (Local)")
        resin_hotspot = "resin-hotspot Config"
        
        # Connectivity Flows
        industrial_meter >> MessageBroker("ModBus Protocol") >> internal_broker
        sensor_ap >> Wifi("Access Point") >> Server("Gateway Wi-Fi Interface")
        sensor_mesh >> internal_broker >> Server("Gateway Wi-Fi Interface")

    # --- Core Gateway (ResinOS + OSGi) ---
    with Cluster("GatewayXM Core (ResinOS + Docker + OSGi)"):
        # Containerized Microservices
        agile_stack = Docker("Resin Agile-Stack")
        kura_bundle = Docker("Kura Bundle (OSGi)")
        otaservice = Docker("OTA Service")
        
        # Internal OSGi Logic
        asset_service = Spring("Kura AssetService (Mediator)")
        python_logic = Python("Custom Bundle Logic")
        bind_hook = "bind/unset (Hook)"
        
        # OTA Logic
        fw_manager = "Firmware Manager"
        fw_filter = "FW_ID Filter"

        # Internal Core Interactions
        kura_bundle >> asset_service
        kura_bundle >> python_logic
        python_logic >> asset_service
        otaservice >> fw_manager >> fw_filter
        internal_broker >> kura_bundle
        resin_hotspot >> Server("Gateway Wi-Fi Interface")

    # --- Management & Orchestration ---
    with Cluster("Management & Orchestration"):
        resin_io = Cloud("Resin.io Cloud")
        terraform = Terraform("Infrastructure as Code")
        
        resin_io >> agile_stack
        resin_io >> otaservice
        terraform >> Server("Gateway Configuration")

    # --- Cloud Ingestion ---
    with Cluster("Cloud Ingestion Pipeline"):
        tb_mqtt = IotMqtt("Thingsboard MQTT")
        tb_provisioner = Server("Asset Provisioner")
        thingsboard = Cloud("Thingsboard Platform")
        
        asset_service >> tb_mqtt
        tb_mqtt >> tb_provisioner >> thingsboard

    # --- Security & Boundaries ---
    edge_firewall = Firewall("Edge Security Boundary")
    cloud_firewall = Firewall("Cloud Security Boundary")
    
    # Connections
    user >> edge_firewall
    edge_firewall >> Server("Gateway Wi-Fi Interface")
    Server("Gateway Wi-Fi Interface") >> internal_broker
    
    tb_provisioner >> cloud_firewall
    cloud_firewall >> thingsboard

    # Annotations for Design Patterns
    note_mediator = "Mediator Pattern (AssetService)"
    note_hook = "Template/Hook Pattern (Binding)"
    note_filter = "Identity-Based Filtering (OTA)"
    
    asset_service >> note_mediator
    bind_hook >> note_hook
    fw_filter >> note_filter