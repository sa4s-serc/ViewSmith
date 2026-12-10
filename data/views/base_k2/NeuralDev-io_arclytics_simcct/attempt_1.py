from diagrams import Diagram, Edge
from diagrams.custom import Custom
from diagrams.onprem.container import Docker
from diagrams.onprem.database import MongoDB
from diagrams.onprem.queue import Celery
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.logging import Fluentd
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.elastic.beats import APM
from diagrams.elastic.saas import Kibana
from diagrams.gcp.compute import GKE
from diagrams.k8s.others import Namespace
from diagrams.k8s.compute import StatefulSet
from diagrams.k8s.compute import Deployment
from diagrams.k8s.podconfig import Secret
from diagrams.k8s.network import Service
from diagrams.onprem.network import Internet
from diagrams.generic.network import Subnet
from diagrams.custom import Custom
from diagrams.onprem import Client as WebBrowser


def main():
    with Diagram(
        name="Arclytics SimCCT - Integrated Architecture",
        direction="LR",
        out="/tmp/arclytics_simcct_architecture",
    ):
        # --- Client Layer ---
        browser = WebBrowser("Arclytics Web Client (React SPA)", [Internet])

        # --- Web / API Tier ---
        ingress = Service("GKE Ingress / NGINX")
        simcct = Deployment("SimCCT API Service (Flask REST / /v1/sim)")
        arclytics = Deployment("Arclytics API Service (Flask REST /v1/arc)")

        # --- Background Processing ---
        celery_worker = Deployment("Celery Worker (Redis broker + Dask)")
        dask = Custom("Dask Distributed\n(Parallel Simulation Compute)")

        # --- Data / Storage Tier ---
        mongo = StatefulSet("MongoDB Replica Set (3-node, SSD)")
        redis = StatefulSet("Redis (Broker /1, Result /2, Cache, Sessions)")
        elasticsearch = StatefulSet("Elasticsearch 7.3.2 (2-node)")
        fluentd = Docker("Fluentd Logging Daemon")
        apm = APM()
        kibana = Kibana()
        swagger = Service("Swagger UI Service (OpenAPI Docs)")

        # --- K8s / DevOps Metadata ---
        namespace = Namespace("arc-simcct-ns")
        secret = Secret("efk-secrets / API keys (base64)")

        # --- Relationships / Connectors ---
        browser >> Edge(label="HTTPS", color="#1f77b4") >> ingress
        ingress >> Edge(label="REST") >> simcct
        ingress >> Edge(label="REST") >> arclytics
        ingress >> Edge(label="Docs") >> swagger

        simcct >> Edge(label="MongoEngine ODM") >> mongo
        arclytics >> Edge(label="MongoDB wrappers") >> mongo
        celery_worker >> Edge(label="Async tasks") >> mongo
        simcct >> Edge(label="Broker /1", style="dashed") >> redis
        arclytics >> Edge(label="Cache / Sessions", style="dashed") >> redis
        celery_worker >> Edge(label="Result /2", style="dashed") >> redis

        # Simulation flow: API -> Celery -> Dask -> results back to Mongo
        simcct >> Edge(label="POST /v1/sim/", style="bold") >> celery_worker
        celery_worker >> Edge(label="Dask tasks") >> dask
        dask >> Edge(label="Results", style="bold") >> mongo
        mongo >> Edge(label="SavedSimulation", style="dashed") >> simcct

        # Auth flow
        browser >> Edge(label="JWT cookie / sid", style="dashed") >> ingress
        ingress >> Edge(label="JWT verify", style="dashed") >> simcct

        # Logging stack (EFK)
        simcct >> Edge(label="Fluentd logs", style="dotted") >> fluentd
        arclytics >> Edge(label="Fluentd logs", style="dotted") >> fluentd
        celery_worker >> Edge(label="Fluentd logs", style="dotted") >> fluentd
        fluentd >> Edge(label="TLS", style="dotted") >> elasticsearch
        apm >> Edge(label="APM agent", style="dotted") >> elasticsearch
        kibana >> Edge(label="Query UI") >> elasticsearch

        # Infrastructure / DevOps
        namespace >> Edge(label="hosts", style="dotted") >> ingress
        namespace >> Edge(label="hosts", style="dotted") >> simcct
        namespace >> Edge(label="hosts", style="dotted") >> arclytics
        namespace >> Edge(label="hosts", style="dotted") >> celery_worker
        namespace >> Edge(label="hosts", style="dotted") >> mongo
        namespace >> Edge(label="hosts", style="dotted") >> redis
        namespace >> Edge(label="hosts", style="dotted") >> fluentd
        namespace >> Edge(label="hosts", style="dotted") >> elasticsearch
        namespace >> Edge(label="hosts", style="dotted") >> apm
        namespace >> Edge(label="hosts", style="dotted") >> kibana
        namespace >> Edge(label="hosts", style="dotted") >> swagger

        # Secrets / Security
        secret >> Edge(label="env injection", style="dotted") >> namespace


if __name__ == "__main__":
    main()