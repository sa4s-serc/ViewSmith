import diagrams
from diagrams import Diagram, Edge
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
    tangle = PostgreSQL(
        "Private Tangle (IRI)\nPrivate testnet (ports 14265/14267)"
    )

    flash_coffee = Flask("Coffee Flash Server\nMongoDB + IOTA API, port 3000")
    flash_provider = Flask("Provider Flash Server\nMongoDB + IOTA API, port 3001")

    ha = Nginx("Home Assistant\nMQTT broker :1883, UI cards, weblinks")

    coffee_client = Server("Coffee Client\nMQTT subscriber + 9-state machine")

    mqtt_broker = ActiveMQ("MQTT Broker")

    coffee_pot = IotCoffeePot("Coffee Machine")
    user = User("User")

    deploy = Server("Fabric deploy()")

    # flash servers expose a Flash channel API / bundle hashes to the tangle
    flash_coffee >> tangle
    flash_provider >> tangle

    # home assistant custom components
    state_listener = Flask("coffee_state_listener")
    updater = Flask("coffee_updater")
    iota_comp = Flask("iota sensor")
    ha.add(state_listener)
    ha.add(updater)
    ha.add(iota_comp)

    # user triggers the coffee machine
    user >> coffee_pot
    coffee_pot >> coffee_client

    # MQTT-mediated interaction between client and HA
    coffee_client >> mqtt_broker
    mqtt_broker >> ha
    ha >> coffee_client

    # flash channel payment flow client <-> tangle (bidirectional)
    coffee_client << tangle
    tangle << coffee_client

    # deployment orchestration
    deploy >> ha
    deploy >> coffee_client

    # annotations for key patterns and concerns
    updater.note(
        "Subscribes /coffee/transactions + /coffee/channel_ids\n"
        "Adapter: converts bundle hashes to IRI explorer URLs\n"
        "Uses COFFEE_FLASH_BASE_URL / PROVIDER_FLASH_BASE_URL"
    )
    coffee_client.note(
        "Commands: make/init/fund/close\n"
        "Payment executor: init->fund->transfer->apply->close\n"
        "One thread per MQTT message (concurrency)"
    )
    deploy.note(
        "Sets env vars consumed by coffee_updater\n"
        "Template method: shared pull/up/logs/down logic\n"
        "iro-node/ docker-compose + fabfile reset()"
    )

    print(f"Rendered Coffee Home Automation diagram (nodes: {len(Diagram.nodes)}).")
    Diagram.render("coffee_home_automation", filename=True)