from diagrams import Diagram, Edge
from diagrams.programming.framework import Angular, Spring
from diagrams.programming.language import Java, TypeScript
from diagrams.onprem.client import User
from diagrams.aws.blockchain import Blockchain
from diagrams.onprem.network import Internet
from diagrams.onprem.security import Vault
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.vcs import Github


class TemperatureSensor(LwM2MClientNode):
    pass


class LwM2MClientNode:
    pass


def main():
    with Diagram(
        "LwM²M-Blockchain Integrated Architecture",
        direction="LR",
        filename="architecture",
        outformat="png",
    ):
        client = LwM2MClientNode(
            "Temperature Sensor LwM2M Client\n(ID 3303 / resource 5700)"
        )
        user = User("End User / Device Operator")

        # Frontend
        frontend = Angular("Angular 9 Frontend\nAnomaly Detection App")

        # Backend
        backend = Spring(
            "Spring Boot REST API (MainApp)\nLoginController / LoginService / JwtUtility / BlockchainService"
        )
        server = Spring(
            "Leshan LwM2M Server\n(Spring Boot 2.2.7, port 8081)"
        )

        # Bootstrap
        bootstrap = Spring(
            "Leshan Bootstrap Server\nEditableBootstrapConfigStore / BootstrapSecurityStore"
        )

        # Blockchain contracts
        blockchain = Blockchain("Ethereum Blockchain\nRopsten Network")
        clientstore = User("ClientStore Contract\n(endpoint -> bootstrap URL, ID, PSK)")
        userstore = User(
            "UserStore Contract\n(username -> email, password, role)"
        )
        anomalystore = User(
            "AnomalyStore Contract\n(timestamp, endpoint, level, data)"
        )

        # Security / ops
        vault = Vault("JWT Secret / Ethereum Credentials")
        git = Github("CI/CD Repository\ncharts.py / evaluations")

        # LwM2M client device access
        user >> Edge(label="device access", color="lightblue") >> client

        # Frontend <-> Backend
        user >> Edge(label="login (email/password)", color="lightblue") >> frontend
        frontend >> Edge(
            label="HTTPS/REST\nGET /api/server/\nPOST /api/anomalies/add",
            color="green",
        ) >> backend
        backend << Edge(label="JWT (validate role)", color="lightblue") << frontend

        # Backend <-> Blockchain contracts
        backend >> Edge(label="Web3j RPC\ncontract calls", color="orange") >> blockchain
        backend << Edge(
            label="UserStore.existsUser\nvalidateLogin\naddUser / updateUser",
            color="lightblue",
        ) << userstore
        backend << Edge(
            label="ClientStore\naddClient / getClient",
            color="lightblue",
        ) << clientstore
        backend << Edge(
            label="AnomalyStore\naddAnomaly / getAnomalies",
            color="lightblue",
        ) << anomalystore

        # Blockchain contracts hosted on chain
        blockchain >> Edge(color="lightblue") >> clientstore
        blockchain >> Edge(color="lightblue") >> userstore
        blockchain >> Edge(color="lightblue") >> anomalystore

        # LwM2M flow (client <-> bootstrap server)
        client >> Edge(
            label="DTLS/CoAP bootstrap\nPSK from ClientStore",
            color="purple",
        ) >> bootstrap
        bootstrap << Edge(label="bootstrap response", color="purple") << client

        # Server relationship
        backend >> Edge(
            label="JWT-validated users\nroles 1/2 allowed",
            color="green",
        ) >> server
        client >> Edge(
            label="CoAP/DTLS LwM2M\ntemperature readings",
            color="purple",
        ) >> server
        server << Edge(
            label="REST endpoints\nGET /api/server/\nGET /api/server/{endpoint}",
            color="green",
        ) << backend

        # Bootstrap reads PSK from blockchain
        bootstrap << Edge(label="pulls PSK credentials", color="orange") << blockchain

        # Anomaly classification
        frontend << Edge(
            label="classify 0-3\n(1>40C, 2>45C, 3>50C)",
            color="red",
        ) << client

        # Security annotations
        vault << Edge(label="hardcoded secret", color="red") << backend
        vault << Edge(label="hardcoded URL/secret", color="red") << blockchain

        # Ops
        git >> Edge(label="traceability", color="grey") >> backend

        # Internet / external context
        internet = Internet("Internet / Ropsten RPC Endpoint")
        backend << Edge(label="RPC connection", color="orange") << internet
        blockchain << Edge(color="orange") << internet


if __name__ == "__main__":
    main()