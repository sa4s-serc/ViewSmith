from diagrams.aws.compute import EC2
from diagrams.aws.network import APIGateway
from diagrams.aws.iot import IotCore, IotShadow, IotRule
from diagrams.onprem.network import Internet
from diagrams.generic.device import MobilePhone
from diagrams.aws.database import DynamoDB


with diagrams.aws.aws.Aws([Internet, MobilePhone], filename="nodle_node_diagram.png"):
    beacon = IotCore("Nodle SL Beacon\n(DA14531 iBeacon)")
    beacon_shadow = IotShadow("Beacon Shadow\n/ Discovered Beacons")
    backend = EC2("Nodle Cloud\nBackend Services")
    api = APIGateway("Beacon API Gateway")
    db = DynamoDB("Beacon State DB")
    mobile = MobilePhone("User Phone App")

    beacon >> IotShadow("shadow state sync")
    beacon >> IotRule("iBeacon detection rule")
    beacon_shadow << IotCore("telemetry / poi")
    api << EC2("backend services")
    api << DynamoDB("state store")
    mobile << APIGateway("API calls")
    mobile << Internet("BLE interaction")