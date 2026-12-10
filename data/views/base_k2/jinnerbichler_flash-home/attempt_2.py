import diagrams
from diagrams import Diagram
from diagrams.onprem.compute import Server
from diagrams.onprem.queue import ActiveMQ
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.network import Nginx
from diagrams.programming.framework import Flask
from diagrams.aws.iot import IotCoffeePot
from diagrams.aws.general import User

notice = "\n".join([
    "PRIVACY RISK: Hardcoded IOTA seeds in docker-compose.yml and Snapshot.info",
    "LEGACY DEPENDENCIES: pyota==2.0.3, Python 3.6, HA 0.61.1, old Fabric",
    "MSG-DRIVEN ARCHITECTURE: /coffee/ MQTT topics decouple all components",
    "FLASH CHANNELS: Multisig payments require both coffee machine + provider signatures",
])
with Diagram(
    "Coffee Home Automation - IOTA Flash Channels",
    outformat="png",
    direction="TB",
):
    tangle = PostgreSQL("Private Tangle (IRI)")
    tangle_note = tangle.note(
        "Private testnet (ports 14265/14267)\nSeed snapshots for two wallets\n"
        "IOTA Flash Channel ledger (consensus/coordination)"
    )

    flash_coffee = Flask("Coffee Flash Server")
    flash_coffee_note = flash_coffee.note("MongoDB + IOTA API\nPort 3000\nFlash channel API / bundle hashes")

    flash_provider = Flask("Provider Flash Server")
    flash_provider_note = flash_provider.note(
        "MongoDB + IOTA API\nPort 3001\nProvider-side channel management"
    )

    ha = Nginx("Home Assistant")
    ha_note = ha.note("MQTT broker (:1883)\nUI cards, weblinks\nHidden-entity UI state pattern")

    coffee_client = Server("Coffee Client")
    coffee_client_note = coffee_client.note(
        "MQTT subscriber + 9-state machine\nCommands: make/init/fund/close\n"
        "Payment executor: init->fund->transfer->apply->close\n"
        "One thread per MQTT message (concurrency)"
    )

    mqtt_broker = ActiveMQ("MQTT Broker")
    coffee_pot = IotCoffeePot("Coffee Machine")
    user = User("User")
    deploy = Server("Fabric deploy()")

    # --- Top layer: ledger + flash infrastructure ---
    tangle_note << flash_coffee
    tangle_note << flash_provider
    flash_coffee >> tangle
    flash_provider >> tangle

    # --- Home Assistant custom components (children of HA) ---
    state_listener = Flask("coffee_state_listener")
    updater = Flask("coffee_updater")
    iota_comp = Flask("iota sensor")
    ha.add(state_listener)
    ha.add(updater)
    ha.add(iota_comp)
    updater_note = updater.note(
        "Subscribes /coffee/transactions + /coffee/channel_ids\n"
        "Adapter: converts bundle hashes to IRI explorer URLs\n"
        "Uses COFFEE_FLASH_BASE_URL / PROVIDER_FLASH_BASE_URL"
    )

    # --- MQTT pub/sub layer ---
    user >> coffee_pot
    coffee_pot >> coffee_client
    coffee_client >> mqtt_broker
    mqtt_broker >> ha
    ha >> coffee_client
    coffee_client_note << mqtt_broker

    # --- Flash channel payment flows (bidirectional) ---
    coffee_client << tangle
    tangle << coffee_client
    tangle_note << coffee_client
    coffee_client_note >> tangle

    # --- Deployment orchestration ---
    deploy >> ha
    deploy >> coffee_client
    deploy_note = deploy.note(
        "Sets env vars consumed by coffee_updater\n"
        "Template method: shared pull/up/logs/down logic\n"
        "iro-node/ docker-compose + fabfile reset()"
    )

    # --- Security & maintenance concerns annotation ---
    tangle_note.note(
        "Hardcoded seeds in docker-compose.yml + Snapshot.info\n"
        "Testnet-first: IRI host configurable via env vars\n"
        "Secrets: config.ini defaults + env override"
    ) if hasattr(tangle_note, "note") else None

    print(f"Rendered Coffee Home Automation diagram (nodes: {len(Diagram.nodes)}).")
    Diagram.render("coffee_home_automation", filename=True)