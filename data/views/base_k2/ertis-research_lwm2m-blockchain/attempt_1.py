from diagrams import Diagram, Edge
from diagrams.programming.framework import Angular, Spring, Java
from diagrams.onprem.client import User
from diagrams.onprem.analytics import Kafka
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.database import MySQL
from diagrams.onprem.iac import Ansible
from diagrams.onprem.network import Nginx
from diagrams.onprem.security import Vault
from diagrams.onprem.assets import Jira
from diagrams.onprem.vcs import Github
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.iac import Terraform
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.network import Kong
from diagrams.onprem.groupware import Nextcloud
from diagrams.onprem.analytics import Kibana
from diagrams.onprem.ci import TravisCI
from diagrams.onprem.network import Caddy
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.network import HAProxy
from diagrams.onprem.inmemory import Memcached
from diagrams.onprem.tracing import Jaeger
from diagrams.onprem.iac import Pulumi
from diagrams.onprem.groupware import Mattermost
from diagrams.onprem.groupware import RocketChat
from diagrams.onprem.groupware import Slack
from diagrams.onprem.network import Envoy
from diagrams.onprem.network import Traefik
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import Gunicorn
from diagrams.onprem.assets import Grafana
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import HAProxy
from diagrams.onprem.network import Envoy
from diagrams.onprem.network import Traefik
from diagrams.onprem.network import Kong
from diagrams.onprem.network import Wireguard


class LwM2MClient:
    pass


def main():
    with Diagram("LwM2M-Blockchain Integrated Architecture", direction="LR", filename="architecture", outformat="png"):
        # Clients
        client = LwM2MClient("Temperature Sensor LwM2M Client\n(ID 3303 / resource 5700)")
        user = User("End User")

        # Frontend
        frontend = Angular("Angular 9 Frontend\nAnomaly Detection App")

        # Backend
        backend = Spring("Spring Boot REST API (MainApp)\nLoginController / JwtUtility / BlockchainService")
        server = Server("Leshan LwM2M Server\n(Spring Boot 2.2.7, port 8081)")

        # Bootstrap
        bootstrap = Server("Leshan Bootstrap Server\nEditableBootstrapConfigStore / BootstrapSecurityStore")

        # Blockchain
        blockchain = Server("Ethereum Blockchain\nRopsten Network")
        clientstore = User("ClientStore Contract\nendpoint -> bootstrap URL, ID, PSK")
        userstore = User("UserStore Contract\nusername -> email, password, role")
        anomalystore = User("AnomalyStore Contract\n(timestamp, endpoint, level, data)")

        # Security / infra
        vault = Vault("JWT Secret / Ethereum Credentials")
        ngnix = Nginx("Nginx Proxy")
        grafana = Grafana("Grafana Monitoring")
        jira = Jira("Jira / Risk Tracking")

        # User interactions
        user >> Edge(label="login", color="lightblue") >> frontend
        user << Edge(label="JWT in cookie", color="lightblue") << frontend

        # Frontend -> Backend
        frontend >> Edge(label="HTTPS / REST\nGET /api/server/\nPOST /api/anomalies/add", color="green") >> backend
        frontend << Edge(label="JWT in cookie", color="lightblue") << backend

        # Backend -> Blockchain
        backend >> Edge(label="Web3j RPC\nsmart contract calls", color="orange") >> blockchain
        backend << Edge(label="UserStore.existsUser\nvalidateLogin\naddUser / updateUser", color="lightblue") << userstore
        backend << Edge(label="ClientStore\naddClient / getClient", color="lightblue") << clientstore
        backend << Edge(label="AnomalyStore\naddAnomaly / getAnomalies", color="lightblue") << anomalystore

        # Blockchain contracts -> senses
        blockchain >> Edge(color="lightblue") >> clientstore
        blockchain >> Edge(color="lightblue") >> userstore
        blockchain >> Edge(color="lightblue") >> anomalystore

        # LwM2M flow
        client >> Edge(label="DTLS/CoAP bootstrap\nPSK from ClientStore", color="purple") >> bootstrap
        bootstrap >> Edge(label="bootstrap response", color="purple") >> client

        # Server relationships
        backend >> Edge(label="JWT-validated users\nroles 1/2 allowed", color="green") >> server
        client >> Edge(label="CoAP/DTLS LwM2M\ntemperature readings", color="purple") >> server
        server << Edge(label="REST endpoints\nGET /api/server/\nGET /api/server/{endpoint}", color="green") << backend

        # Bootstrap reads PSK
        bootstrap << Edge(label="pulls PSK credentials", color="orange") << blockchain
        blockchain >> Edge(color="orange") >> clientstore

        # Security annotations
        vault << Edge(label="hardcoded secret", color="red") << backend
        vault << Edge(label="hardcoded URL/secret", color="red") << blockchain

        # Deployment and ops
        jira >> Edge(label="traceability", color="grey") >> backend
        grafana << Edge(label="latency metrics", color="grey") << backend
        grafana << Edge(label="latency metrics", color="grey") << blockchain
        grafana << Edge(label="latency metrics", color="grey") << server
        ngnix >> Edge(label="reverse proxy", color="grey") >> backend
        grafana << Edge(label="monitoring", color="grey") << ngnix

        # Evaluation / legacy
        gitlab << Edge(label="legacy artifacts", color="grey") << backend
        travis << Edge(label="CI", color="grey") << backend
        jenkins << Edge(label="CI/CD pipeline", color="grey") << backend

        # Anomaly classification note
        frontend << Edge(label="classify 0-3 (1>40C, 2>45C, 3>50C)", color="red") << client


if __name__ == "__main__":
    main()