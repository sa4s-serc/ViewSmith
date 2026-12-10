from diagrams import Diagram, Cluster
from diagrams.onprem.container import Docker
from diagrams.onprem.database import Database, MessageBroker
from diagrams.onprem.iot import NodeMCU, Microcontroller
from diagrams.onprem.network import Wifi, Arp
from diagrams.programming.language import Python
from diagrams.programming.framework import Spring
from diagrams.onprem.security import Firewall
from diagrams.aws.security import IAM
from diagrams.k8s.controlplane import APIServer
from diagrams.generic.network import Cloud

with Diagram("GatewayXM IoT Edge Architecture", show_nested=False):

    # External Actors and Cloud
    cloud = Cloud("Thingsboard Cloud")
    user = "IoT Fleet Manager"
    
    # Edge Network Layer
    with Cluster("Edge Network Topology"):
        # Hardware Sources
        with Cluster("Data Acquisition Sources"):
            industrial_meter = NodeMCU("Industrial ModBus Meter")
            sensor_node_ap = Microcontroller("ESP8266/ESP32 (AP Mode)")
            sensor_node_mesh = Microcontroller("ESP8266/ESP32 (Mesh Node)")

        # Internal Networking
        internal_broker = MessageBroker("Artemis MQTT (Local)")
        hotspot_config = "resin-hotspot"
        
        # Connectivity Links
        industrial_meter >> Arp("ModBus Protocol") >> gateway_core
        sensor_node_ap >> Wifi("Access Point") >> gateway_core
        sensor_node_mesh >> Arp("Decentralized Mesh") >> internal_broker >> gateway_core

    # Core Gateway System (Hybrid: Containerized + OSGi)
    with Cluster("GatewayXM Core (ResinOS + Docker + OSGi)"):
        # Microservices/Containers
        agile_stack = Docker("Resin Agile-Stack")
        kura_bundle = Docker("Kura Bundle (OSGi)")
        otaservice = Docker("OTA Service")
        
        # Internal OSGi Components (Mediator Pattern)
        asset_service = "Kura AssetService"
        
        # Component Binding (Hook Pattern)
        with Cluster("OSGi Dynamic Binding"):
            python_code = Python("Custom Bundle Logic")
            bind_hook = "bind/unset (Hook)"
            
        # OTA Logic
        with Cluster("Identity-Based OTA"):
            fw_manager = "Firmware Manager"
            fw_id_filter = "FW_ID Filter"

        # Interactions within Core
        agile_stack >> bind_hook >> asset_service
        kura_bundle >> bind_hook >> asset_service
        kura_bundle >> internal_broker
        otaservice >> fw_manager >> fw_id_filter
        
        # Data Flow Processing
        internal_broker >> kura_bundle
        kura_bundle >> Python("Data Processing") >> asset_service

    # Management & Update Layer
    with Cluster("Management & Orchestration"):
        resin_io = "Resin.io Cloud"
        resin_hotspot = "resin-hotspot Config"
        
        resin_io >> agile_stack
        resin_io >> otaservice
        resin_hotspot >> hotspot_config

    # Cloud Integration
    with Cluster("Cloud Ingestion Pipeline"):
        tb_gateway = "Thingsboard MQTT Gateway"
        tb_provisioner = "Asset Provisioner"
        
        kura_bundle >> tb_gateway
        tb_gateway >> tb_provisioner >> cloud
        cloud >> "Device/Asset/Channel Sync"

    # Cross-Cutting Concerns
    firewall = Firewall("Edge Security Boundary")
    iam = IAM("Cloud IAM")
    
    user >> firewall
    firewall >> gateway_core
    cloud >> iam
    iam >> tb_gateway

    # Annotations for Design Patterns
    note = "Mediator Pattern"
    note2 = "Template/Hook Pattern"
    note3 = "Identity-Based Filtering"
    
    asset_service >> note
    bind_hook >> note2
    fw_id_filter >> note3