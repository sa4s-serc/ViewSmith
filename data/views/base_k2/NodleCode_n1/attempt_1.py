from diagrams.aws.compute import EC2
from diagrams.aws.network import APIGateway
from diagrams.aws.iot import IotCore
from diagrams.aws.iot import IotShadow
from diagrams.aws.iot import IotRule
from diagrams.aws.db.storage import DynamoDB
from diagrams.onprem.network import Internet
from diagrams.generic.device import MobilePhone


with diagrams.aws.aws.Aws([Internet, MobilePhone], filename='nodle_node_diagram.png'):
    beacon = IotCore("Nodle SL Beacon (DA14531 iBeacon)")
    beacon_shadow = IotShadow("Beacon Shadow / Discovered Beacons")
    backend = EC2("Nodle Cloud Backend")
    api = APIGateway("Beacon API Gateway")
    db = DynamoDB("Beacon State DB")
    mobile = MobilePhone("User Phone App")

    beacon >> IotCore.IotShadow("shadow state sync")
    beacon >> IotRule("iBeacon detection rule")
    beacon << IotCore.IotCore("telemetry/poi")
    api << EC2("backend services")
    api << DynamoDB("state store")
    mobile << APIGateway("API calls")
    mobile << Internet("BLE interaction")