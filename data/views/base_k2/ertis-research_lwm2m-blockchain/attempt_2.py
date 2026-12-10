from diagrams import Diagram, Edge
from diagrams.programming.framework import Angular
from diagrams.programming.framework import Spring
from diagrams.programming.language import Java
from diagrams.programming.language import TypeScript
from diagrams.onprem.compute import Server
from diagrams.onprem.database import MongoDB
from diagrams.onprem.client import User
from diagrams.aws.blockchain import Blockchain
from diagrams.onprem.network import Internet
from diagrams.onprem.security import Vault
from diagrams.onprem.analytics import Prometheus
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.vcs import Github
from diagrams.onprem.network import Nginx


class LwM2MClientNode:
    pass


def main():
    with Diagram(
        "LwM²M-Blockchain Integrated Architecture",
        direction="LR",
        filename="architecture",
        outformat="png",
    ):
        # Clients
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
        server = Server(
            "Leshan LwM2M Server\n(Spring Boot 2.2.7, port 8081)"
        )

        # Bootstrap
        bootstrap = Server(
            "Leshan Bootstrap Server\nEditableBootstrapConfigStore / BootstrapSecurityStore"
        )

        # Blockchain
        blockchain = Blockchain("Ethereum Blockchain\nRopsten Network")
        clientstore = User("ClientStore Contract\n(endpoint -> bootstrap URL, ID, PSK)")
        userstore = User(
            "UserStore Contract\n(username -> email, password, role)"
        )
        anomalystore = User(
            "AnomalyStore Contract\n(timestamp, endpoint, level, data)"
        )

        # Security / infra
        vault = Vault("JWT Secret / Ethereum Credentials")
        ngnix = Nginx("Nginx Reverse Proxy")
        prometheus = Prometheus("Prometheus Monitoring")
        git = Github("CI/CD Repository\ncharts.py / evaluations")

        # LwM2M Client interactions
        user >> Edge(label="device access", color="lightblue") >> client

        # Frontend <-> Backend
        user >> Edge(label="login (email/password)", color="lightblue") >> frontend
        frontend << Edge(label="JWT in cookie", color="lightblue") << frontend
        frontend >> Edge(
            label="HTTPS/REST\nGET /api/server/\nPOST /api/anomalies/add",
            color="green",
        ) >> backend
        frontend << Edge(label="JWT (validateLogin)", color="lightblue") << backend

        # Backend <-> Blockchain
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

        # Blockchain contracts relationship
        blockchain >> Edge(color="lightblue") >> clientstore
        blockchain >> Edge(color="lightblue") >> userstore
        blockchain >> Edge(color="lightblue") >> anomalystore

        # LwM2M flow
        client >> Edge(
            label="DTLS/CoAP bootstrap\nPSK from ClientStore",
            color="purple",
        ) >> bootstrap
        bootstrap >> Edge(label="bootstrap response", color="purple") >> client

        # Server relationships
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

        # Security annotations
        vault << Edge(label="hardcoded secret", color="red") << backend
        vault << Edge(label="hardcoded URL/secret", color="red") << blockchain

        # Deployment and ops
        git >> Edge(label="traceability", color="grey") >> backend
        prometheus << Edge(label="latency metrics", color="grey") << backend
        prometheus << Edge(label="latency metrics", color="grey") << blockchain
        prometheus << Edge(label="latency metrics", color="grey") << server
        ngnix >> Edge(label="reverse proxy", color="grey") >> backend
        prometheus << Edge(label="monitoring", color="grey") << ngnix

        # Anomaly classification note
        frontend << Edge(
            label="classify 0-3\n(1>40C, 2>45C, 3>50C)",
            color="red",
        ) << client

        # Internet / external context
        internet = Internet("Internet / Ropsten RPC Endpoint")
        backend << Edge(label="RPC connection", color="orange") << internet
        blockchain << Edge(color="orange") << internet


if __name__ == "__main__":
    main()