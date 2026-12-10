from diagrams import Diagram, Container, Cloud, Edge
from diagrams.onprem import server, queue, database, monitoring, container
from diagrams.programming import framework
from diagrams.programming import language
from diagrams.aws import iot
from diagrams import Direction

with Diagram("IOTA Flash Home Automation Architecture", show_legend=True, direction=Direction.TOP_DOWN):

    # --- Cloud & External Services ---
    cloud_mqtt = Cloud("MQTT Broker", Cloud.AWS)
    cloud_iota = Cloud("IOTA Tangle", Cloud.AWS)
    cloud_explorer = Cloud("Tangle Explorer", Cloud.AWS)

    # --- Control Plane: Home Automation ---
    with Container("Home Automation (Control Plane)", Cloud.AWS):
        ha_instance = server.VM("Home Assistant Instance", color="yellow")
        ha_config = server.VM("Config (configuration.yaml & scripts.yaml)", color="yellow")
        ha_custom = server.VM("Custom Components", color="yellow")
        
        # Specific Custom Components
        state_listener = framework.Python("coffee_state_listener.py", "blue")
        updater = framework.Python("coffee_updater.py", "blue")
        iota_sensor = framework.Python("iota.py / sensor/iota.py", "green")

    # --- Business Logic: Coffee Client ---
    with Container("Business Logic (Coffee Client)", Cloud.AWS):
        client_logic = server.VM("client.py (Brain)", "blue")
        mqtt_client = framework.Python("paho-mqtt", "blue")
        
        with Container("Flash Client Management"):
            coffee_flash = framework.Python("FlashClient (Machine)", "purple")
            provider_flash = framework.Python("FlashClient (Provider)", "purple")

    # --- Blockchain Infrastructure ---
    with Container("Blockchain Infrastructure", Cloud.AWS):
        iota_node = server.VM("IRI Node (Private Testnet)", "green")
        coordinator = server.VM("Coordinator", "green")
        spammer = server.VM("Spammer", "green")
        
        # Flash Servers (Dual Instance)
        with Container("Flash Servers (Dual-Channel Model)"):
            flash_server_1 = server.VM("Flash Server (User One)", "purple")
            flash_server_2 = server.VM("Flash Server (User Two)", "purple")

    # --- Storage ---
    with Container("Storage & State", Cloud.AWS):
        mongo_db = database.MongoDB("MongoDB Cluster", "orange")
        snapshot_info = server.VM("Snapshot.info Config", "orange")

    # --- Orchestration ---
    with Container("Orchestration & Deployment", Cloud.AWS):
        docker_compose = framework.Python("docker-compose.yml", "cyan")
        fabfile = framework.Python("fabfile.py", "cyan")

    # --- Connections & Data Flow ---

    # 1. Orchestration Layer
    docker_compose >> cloud_iota |r| "Bootstraps" <<- iota_node
    docker_compose >> mongo_db |r| "Manages" <<- mongo_db
    docker_compose >> ha_instance |r| "Deploys" <<- ha_instance
    docker_compose >> flash_server_1
    docker_compose >> flash_server_2
    
    fabfile >> ha_instance |r| "Deploys" <<- ha_instance
    fabfile >> iota_node |r| "Deploys" <<- iota_node

    # 2. Infrastructure Layer Connections
    iota_node >> cloud_explorer |r| "Serves" <<- cloud_explorer
    mongo_db >> flash_server_1 |l| "Stores State"
    mongo_db >> flash_server_2 |l| "Stores State"
    flash_server_1 --- flash_server_2 |l| "Linked Channels"

    # 3. Control Plane Internal
    ha_config >> ha_instance |l| "Configures"
    ha_custom >> ha_instance |l| "Extends"
    state_listener >> ha_instance |l| "Subscribes/Updates UI"
    updater >> ha_instance |l| "Subscribes/Updates UI"
    iota_sensor >> ha_instance |l| "Subscribes/Updates UI"

    # 4. Event-Driven Communication (MQTT)
    ha_instance >> cloud_mqtt |r| "Publishes Commands (coffee_make, init)"
    cloud_mqtt >> ha_instance |l| "Subscribes to States"
    
    client_logic >> cloud_mqtt |r| "Publishes Transactions/Hashes"
    cloud_mqtt >> client_logic |l| "Subscribes to Commands"

    # 5. Business Logic to Blockchain
    client_logic >> flash_server_1 |r| "Init/Fund/Transfer"
    client_logic >> flash_server_2 |r| "Init/Fund/Transfer"
    flash_server_1 >> cloud_iota |r| "Executes on Tangle"
    flash_server_2 >> cloud_iota |r| "Executes on Tangle"

    # 6. Data Flow to UI
    flash_server_1 >> cloud_mqtt |r| "Publishes Channel ID"
    flash_server_2 >> cloud_mqtt |r| "Publishes Channel ID"
    cloud_mqtt >> updater |l| "Triggers UI Update"
    cloud_mqtt >> state_listener |l| "Triggers UI State Change"

    # 7. Snapshot Distribution
    snapshot_info >> mongo_db |l| "Seeds Wallets"
    snapshot_info >> flash_server_1 |l| "Seeds Wallets"
    snapshot_info >> flash_server_2 |l| "Seeds Wallets"

    # Styling
    ha_instance.outline("box")
    client_logic.outline("box")
    iota_node.outline("box")
    flash_server_1.outline("box")
    flash_server_2.outline("box")
    docker_compose.outline("box")
    fabfile.outline("box")