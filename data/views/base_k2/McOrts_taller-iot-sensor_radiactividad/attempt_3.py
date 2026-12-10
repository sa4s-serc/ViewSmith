from diagrams import Diagram, Edge
from diagrams.generic.blank import Blank
from diagrams.programming.language import C
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.container import Docker
from diagrams.onprem.network import Router


with Diagram("IoT Nuclear Radiation Monitoring System - Architecture", direction="LR"):
    # Hardware layer
    gm = Blank()
    gm.set_label("Geiger-Müller Tube\n(380V)\nABS Enclosure 125x125mm")
    esp = Blank()
    esp.set_label("Wemos D1 Mini Pro\nESP8266EX\nInterrupt-driven counting\nWi-Fi + SPI")
    spi = Blank()
    spi.set_label("SPI Logger\n(Uno benchtop)\nSD card storage")

    internet = Internet()
    mqtt_broker = Blank()
    mqtt_broker.set_label("MQTT Broker\nHiveMQ (public)")

    nodered = Blank()
    nodered.set_label("Node-RED\n3-tier flows:\nBASIC | GMC | FULL")

    gmc = Blank()
    gmc.set_label("GMC.MAP\nCloud Storage\nnCPM / ACPM / nuSv\nhttp://gmcmap.com")

    local_dash = Blank()
    local_dash.set_label("Local Dashboard\nhttp://radiacion.mooo.com:48059/ui")

    # Firmware components
    firmware = Blank()
    firmware.set_label("Firmware:\nIoT_nuclear_radiation_sensor.ino\nsettings.h")
    logger = Blank()
    logger.set_label("spi_rad_logger.ino\n(Uno debug)")

    # Hardware interactions
    gm >> Edge(color="red") >> esp  # Geiger tube -> ESP8266
    esp >> Edge(color="blue", label="SPI") >> spi  # Optional secondary logging
    esp >> Edge(color="green") >> internet  # Wi-Fi
    internet >> mqtt_broker  # Internet -> MQTT broker

    # Software pipeline
    esp >> Edge(color="orange", label="MQTT\n/canamunt/meteo/radiation_sensor/{cpm,ip,healthcheck}") >> mqtt_broker
    mqtt_broker >> Edge(color="purple") >> nodered  # MQTT -> Node-RED
    nodered >> Edge(color="teal", label="HTTP POST") >> gmc  # Node-RED -> GMC.MAP
    nodered >> Edge(color="teal", style="dashed") >> local_dash  # Node-RED -> local dashboard

    # Firmware detail edges
    firmware >> Edge(color="gray", style="dotted") >> esp
    logger >> Edge(color="gray", style="dotted") >> esp

    # Data model annotation
    blank1 = Blank()
    blank1.set_label("Data Model:\nCPM = MAX_PERIOD/LOG_PERIOD\nnuSv = CMP x 0.0065")
    gmc >> Edge(color="gray", style="dotted") >> blank1
    nodered >> Edge(color="gray", style="dotted") >> blank1

    # Legend
    legend = Blank()
    legend.set_label("Legend:\n[red]Hardware signal\n[blue]SPI logging\n[green]Wi-Fi\n[orange]MQTT publish\n[teal]HTTP/API\n[gray]Configuration" )