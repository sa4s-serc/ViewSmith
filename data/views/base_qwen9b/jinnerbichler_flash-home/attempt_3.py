from diagrams import Diagram, Node, Edge
from diagrams.onprem import server, database, network
from diagrams.programming import framework as fw
from diagrams.aws import iot
from diagrams import Direction

with Diagram("IOTA Flash Home Automation Architecture", show_legend=True, direction=Direction.TOP_BOTTOM, rankdir="TB"):
    # --- External / Cloud Infrastructure ---
    iota_cloud = Cloud("IOTA Private Testnet", style="filled", fillcolor="#007bff")
    with Cloud("IOTA Cloud", style="filled", fillcolor="#007bff"):
        iota_node = server.VM("IRI Node (Full Stack)")
        coordinator = server.VM("Coordinator")
        spammer = server.VM("Spammer")
        explorer = server.Web("Tangle Explorer")

    # --- Blockchain Layer (Dual-Channel Model) ---
    with Subgraph("Blockchain Layer (Dual-Channel Model)", style="filled", fillcolor="#f0f0f0"):
        flash_server_machine = server.VM("Flash Server (Coffee Machine)", shape="cylinder", fillcolor="#ff9999")
        flash_server_provider = server.VM("Flash Server (Provider)", shape="cylinder", fillcolor="#ff9999")
        mongo_db = database.MongoDB("MongoDB Cluster", fillcolor="#ffff99")

    # --- Application Layer ---
    app_layer = Subgraph("Application Layer", style="filled", fillcolor="#f9f9f9")
    with app_layer:
        # Orchestration
        orchestration = Subgraph("Orchestration & Deployment", style="filled", fillcolor="#e0e0e0")
        with orchestration:
            docker_compose = fw.Python("docker-compose.yml")
            fabfile = fw.Python("fabfile.py")
        
        # Coffee Client (Business Logic)
        client = Subgraph("Coffee Client (Business Logic)", style="filled", fillcolor="#e6f7ff")
        with client:
            main_client = server.VM("client.py (Brain)", shape="card", fillcolor="#000080")
            mqtt_lib = fw.Python("paho-mqtt", fillcolor="#000080")
            flash_client_mgmt = server.VM("Flash Client Management", shape="card", fillcolor="#000080")
            flash_client_mgmt |= flash_server_machine
            flash_client_mgmt |= flash_server_provider

        # Home Automation (Control Plane)
        ha = Subgraph("Home Automation (Control Plane)", style="filled", fillcolor="#fff2cc")
        with ha:
            ha_instance = server.VM("Home Assistant Instance", shape="card", fillcolor="#d4a017")
            ha_config = fw.Python("config.yaml/scripts.yaml", fillcolor="#d4a017")
            ha_custom = server.VM("Custom Components", shape="card", fillcolor="#d4a017")
            
            # Specific Custom Components
            state_listener = fw.Python("coffee_state_listener.py", fillcolor="#d4a017")
            updater = fw.Python("coffee_updater.py", fillcolor="#d4a017")
            iota_sensor = fw.Python("iota.py/sensor/iota.py", fillcolor="#d4a017")

    # --- Networking ---
    mqtt_broker = iot.MQTT("MQTT Broker", fillcolor="#99ccff")

    # --- Configuration & State ---
    snapshot_config = server.File("Snapshot.info", fillcolor="#ffff99")

    # --- Connections: Infrastructure & Blockchain ---
    docker_compose >> mongo_db
    docker_compose >> iota_node
    fabfile >> ha_instance
    fabfile >> iota_node
    
    iota_node >> coordinator
    iota_node >> spammer
    explorer >> iota_node

    mongo_db >> flash_server_machine
    mongo_db >> flash_server_provider
    flash_server_machine -- flash_server_provider

    # --- Connections: Orchestration to App ---
    docker_compose >> flash_server_machine
    docker_compose >> flash_server_provider
    fabfile >> mongo_db

    # --- Connections: Internal App Layer ---
    ha_config >> ha_instance
    ha_custom >> ha_instance
    
    # Custom Components interacting with HA
    state_listener >> ha_instance
    updater >> ha_instance
    iota_sensor >> ha_instance

    # --- Connections: Event-Driven (MQTT) ---
    # Control Plane -> Broker
    ha_instance >> mqtt_broker
    # Broker -> Business Logic (Commands)
    mqtt_broker >> main_client
    
    # Business Logic -> Broker (Transaction Status)
    main_client >> mqtt_broker
    # Broker -> Custom Components (State Updates)
    mqtt_broker >> state_listener
    mqtt_broker >> updater
    
    # --- Connections: Client to Blockchain ---
    main_client >> mqtt_lib
    mqtt_lib >> flash_client_mgmt
    flash_client_mgmt >> flash_server_machine
    flash_client_mgmt >> flash_server_provider
    
    # Flash Servers -> Blockchain
    flash_server_machine >> iota_node
    flash_server_provider >> iota_node

    # --- Connections: Initialization ---
    snapshot_config >> mongo_db
    snapshot_config >> flash_server_machine
    snapshot_config >> flash_server_provider

    # --- Styling ---
    ha_instance.outline("box")
    main_client.outline("box")
    flash_server_machine.outline("box")
    flash_server_provider.outline("box")
    iota_node.outline("box")
    docker_compose.outline("box")
    fabfile.outline("box")
    mongo_db.outline("box")
    mqtt_broker.outline("box")
    snapshot_config.outline("box")