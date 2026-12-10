import diagrams
from diagrams import Diagram, EdgeStyle, EdgeColor
from diagrams.k8s.controlplane import APIServer
from diagrams.k8s.compute import Deployment
from diagrams.k8s.network import Service
from diagrams.k8s.rbac import ClusterRole, RoleBinding, ServiceAccount
from diagrams.onprem.vcs import Git, Github
from diagrams.onprem.container import Docker
from diagrams.onprem.registry import Harbor
from diagrams.programming.language import Ruby
from diagrams.programming.framework import Rails
from diagrams.aws.compute import EC2
from diagrams.aws.network import NLB
from diagrams.aws.storage import S3
from diagrams.aws.management import Cloudwatch
from diagrams.aws.security import SecretsManager
from diagrams.azure.compute import VM
from diagrams.azure.network import LB
from diagrams.azure.storage import BlobStorage
from diagrams.gcp.compute import GCE
from diagrams.gcp.network import GCLB
from diagrams.gcp.storage import GCS
from diagrams.alibabacloud.compute import ECS
from diagrams.alibabacloud.network import SLB
from diagrams.oci.compute import OKE
from diagrams.oci.storage import ObjectStorage
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.logging import Fluentd
from diagrams.generic.blank import Blank

with Diagram("gapfish_deployer_architecture", filename="gapfish_deployer_architecture.png", direction=diagrams.TopDown, outformat="png"):
    # Configuration layer
    config_layer = Blank("Configuration Layer")
    config_loader = Ruby("Config Loader")
    dotenv = Docker("Dotenv")
    sample_config = Blank("Sample Config (YAML)")
    d_registry = Docker("Docker Hub Registry")
    q_registry = Docker("Quay.io Registry")

    config_layer.connect(config_loader, EdgeStyle.Dotted, color=EdgeColor.Grey)
    config_loader.connect(dotenv, EdgeStyle.Solid, color=EdgeColor.Grey)
    dotenv.connect(sample_config, EdgeStyle.Dotted, color=EdgeColor.Grey)
    config_loader.connect(d_registry, EdgeStyle.Dashed, color=EdgeColor.Blue)
    config_loader.connect(q_registry, EdgeStyle.Dashed, color=EdgeColor.Blue)

    # Service layer
    deployer = Deployment("Deployer Orchestrator")
    git_commander = Service("Git Commander")
    kube_fetcher = Service("Kube Resource Fetcher")
    resource_modifier = Service("Resource Modifier")
    tags = Service("Git Tags Manager")
    event_logger = Service("Event Stream Logger")
    plugins = Service("Pluggable Plugins (Bugsnag)")

    deployer.connect(git_commander, EdgeStyle.Solid, color=EdgeColor.Blue)
    deployer.connect(kube_fetcher, EdgeStyle.Solid, color=EdgeColor.Blue)
    kube_fetcher.connect(resource_modifier, EdgeStyle.Solid, color=EdgeColor.Blue)
    git_commander.connect(tags, EdgeStyle.Dashed, color=EdgeColor.Grey)
    deployer.connect(event_logger, EdgeStyle.Solid, color=EdgeColor.Green)
    plugins.connect(event_logger, EdgeStyle.Dotted, color=EdgeColor.Grey)

    # Web & CLI layer
    web_api = Service("Sinatra REST API")
    puma = Docker("Puma Server")
    cli = Service("depctl CLI")
    auth_token = Blank("Shared Auth Token")

    web_api.connect(puma, EdgeStyle.Solid, color=EdgeColor.Green)
    auth_token.connect(web_api, EdgeStyle.Dotted, color=EdgeColor.Grey)
    cli.connect(deployer, EdgeStyle.Solid, color=EdgeColor.Grey)

    # Infrastructure layer
    infra_layer = Blank("Infrastructure Layer")
    dockerfile = Blank("Dockerfile / Compose")
    k8s_manifest = Blank("K8s Deploy/Service Manifests")
    ci_pipeline = Blank("CodeShip CI Pipeline")
    secrets = SecretsManager("Encrypted Docker Credentials")
    registry = Docker("Docker Registry (Harbor)")
    cloud_ec2 = EC2("AWS EC2")
    cloud_vm = VM("Azure VM")
    cloud_gce = GCE("GCP GCE")
    cloud_ecs = ECS("Alibaba ECS")
    cloud_oke = OKE("OCI OKE")
    storage_s3 = S3("AWS S3")
    storage_blob = BlobStorage("Azure Blob Storage")
    storage_gcs = GCS("GCP GCS")
    storage_oss = ObjectStorage("Alibaba OSS")
    storage_oci = ObjectStorage("OCI Object Storage")
    load_balancer = NLB("AWS NLB")
    azure_lb = LB("Azure LB")
    gcp_gclb = GCLB("GCP GCLB")
    alibaba_slb = SLB("Alibaba SLB")
    postgres = PostgreSQL("PostgreSQL")
    fluentd = Fluentd("Fluentd Logging")
    cloudwatch = Cloudwatch("CloudWatch Monitoring")

    infra_layer.connect(dockerfile, EdgeStyle.Dotted, color=EdgeColor.Grey)
    infra_layer.connect(k8s_manifest, EdgeStyle.Dotted, color=EdgeColor.Grey)
    infra_layer.connect(ci_pipeline, EdgeStyle.Dotted, color=EdgeColor.Grey)
    secrets.connect(registry, EdgeStyle.Dashed, color=EdgeColor.Red)
    registry.connect(dockerfile, EdgeStyle.Dashed, color=EdgeColor.Grey)
    k8s_manifest.connect(cloud_ec2, EdgeStyle.Dashed, color=EdgeColor.Grey)
    k8s_manifest.connect(cloud_vm, EdgeStyle.Dashed, color=EdgeColor.Grey)
    k8s_manifest.connect(cloud_gce, EdgeStyle.Dashed, color=EdgeColor.Grey)
    k8s_manifest.connect(cloud_ecs, EdgeStyle.Dashed, color=EdgeColor.Grey)
    k8s_manifest.connect(cloud_oke, EdgeStyle.Dashed, color=EdgeColor.Grey)
    deployer.connect(cloud_ec2, EdgeStyle.Dashed, color=EdgeColor.Grey)
    deployer.connect(cloud_vm, EdgeStyle.Dashed, color=EdgeColor.Grey)
    deployer.connect(cloud_gce, EdgeStyle.Dashed, color=EdgeColor.Grey)
    deployer.connect(cloud_ecs, EdgeStyle.Dashed, color=EdgeColor.Grey)
    deployer.connect(cloud_oke, EdgeStyle.Dashed, color=EdgeColor.Grey)
    storage_s3.connect(cloud_ec2, EdgeStyle.Dashed, color=EdgeColor.Grey)
    storage_blob.connect(cloud_vm, EdgeStyle.Dashed, color=EdgeColor.Grey)
    storage_gcs.connect(cloud_gce, EdgeStyle.Dashed, color=EdgeColor.Grey)
    load_balancer.connect(cloud_ec2, EdgeStyle.Dashed, color=EdgeColor.Grey)
    azure_lb.connect(cloud_vm, EdgeStyle.Dashed, color=EdgeColor.Grey)
    gcp_gclb.connect(cloud_gce, EdgeStyle.Dashed, color=EdgeColor.Grey)
    postgres.connect(deployer, EdgeStyle.Dashed, color=EdgeColor.Grey)
    fluentd.connect(deployer, EdgeStyle.Dashed, color=EdgeColor.Grey)
    cloudwatch.connect(web_api, EdgeStyle.Dashed, color=EdgeColor.Grey)

    # Deployment flow: Web/API request -> Deployer -> Git ops -> Build/Push -> K8s apply
    web_api.connect(deployer, EdgeStyle.Solid, color=EdgeColor.Green)
    git_commander.connect(docker, EdgeStyle.Dashed, color=EdgeColor.Grey) if False else None
    d_registry.connect(registry, EdgeStyle.Dashed, color=EdgeColor.Grey)
    q_registry.connect(registry, EdgeStyle.Dashed, color=EdgeColor.Grey)
    dockerfile.connect(registry, EdgeStyle.Dashed, color=EdgeColor.Grey)
    kube_fetcher.connect(k8s_manifest, EdgeStyle.Dashed, color=EdgeColor.Grey)
    resource_modifier.connect(k8s_manifest, EdgeStyle.Dashed, color=EdgeColor.Grey)
    event_logger.connect(web_api, EdgeStyle.Dotted, color=EdgeColor.Green)