import diagrams

from diagrams.k8s.controlplane import API, APIServer
from diagrams.k8s.compute import Cronjob, Deployment
from diagrams.k8s.network import Service
from diagrams.k8s.rbac import ClusterRole, ClusterRoleBinding, RoleBinding, ServiceAccount
from diagrams.onprem.vcs import Git, Github
from diagrams.onprem.network import Nginx, Consul
from diagrams.onprem.container import Containerd, Docker
from diagrams.onprem.ci import CircleCI
from diagrams.onprem.logging import Fluentd, Loki
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.registry import Harbor
from diagrams.programming.language import Ruby
from diagrams.programming.framework import Rails
from diagrams programming.flowchart import Action, StartEnd, Decision, Document
from diagrams.generic.blank import Blank
from diagrams.aws.compute import EC2
from diagrams.aws.network import NLB
from diagrams.aws.storage import S3
from diagrams.aws.management import Cloudwatch
from diagrams.azure.compute import VM
from diagrams.azure.network import LB
from diagrams.azure.storage import BlobStorage
from diagrams.gcp.compute import GCE
from diagrams.gcp.network import GCLB
from diagrams.gcp.storage import GCS
from diagrams.alibabacloud.compute import ECS
from diagrams.alibabacloud.network import SLB
from diagrams.oci.compute import OKE
from diagrams.oci.network import VCN
from diagrams.oci.storage import ObjectStorage

# Create a new diagram
with diagrams.k8s.Cluster("gapfish_deployer") as k8s_cluster:
    # Kubernetes control plane
    k8s_api = API("Kubernetes API Server") \
        .connect(k8s_cluster, EdgeStyle.Solid, color=EdgeColor.Blue)

    # Deployments
    app_deployment = Deployment("gapfish-app") \
        .connect(k8s_api, EdgeStyle.Solid, color=EdgeColor.Blue)

    # Services
    app_service = Service("gapfish-service") \
        .connect(app_deployment, EdgeStyle.Solid, color=EdgeColor.Green)

    # CronJob for scheduled tasks
    scheduler = Cronjob("gapfish-scheduler") \
        .connect(k8s_api, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Cluster roles and bindings
    admin_role = ClusterRole("admin") \
        .connect(k8s_api, EdgeStyle.Dotted, color=EdgeColor.Purple)

    admin_binding = ClusterRoleBinding("admin-binding") \
        .connect(admin_role, EdgeStyle.Dotted, color=EdgeColor.Purple)

    # RBAC for applications
    app_role = RoleBinding("app-role") \
        .connect(app_service, EdgeStyle.Dotted, color=EdgeColor.Orange)

    # Service account
    app_sa = ServiceAccount("app-sa") \
        .connect(app_role, EdgeStyle.Dotted, color=EdgeColor.Orange)

    # Node components
    node = Blank("Node") \
        .connect(k8s_cluster, EdgeStyle.Dotted, color=EdgeColor.Gray)

    # Container runtime
    containerd = Containerd("containerd") \
        .connect(node, EdgeStyle.Solid, color=EdgeColor.Gray)

    docker = Docker("Docker") \
        .connect(containerd, EdgeStyle.Solid, color=EdgeColor.Gray)

    # Registry
    harbor = Harbor("Harbor Registry") \
        .connect(docker, EdgeStyle.Solid, color=EdgeColor.Teal)

    # External registries
    docker_hub = Docker("Docker Hub") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Red)

    # Cloud providers
    aws_ec2 = EC2("AWS EC2") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Green)

    azure_vm = VM("Azure VM") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Orange)

    gcp_gce = GCE("GCP GCE") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Purple)

    alibaba_ecs = ECS("Alibaba ECS") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Cyan)

    oci_oke = OKE("OCI OKE") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Blue)

    # Storage
    aws_s3 = S3("AWS S3") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    azure_blob = BlobStorage("Azure Blob") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    gcp_gcs = GCS("GCP GCS") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    alibaba_oss = ObjectStorage("Alibaba OSS") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    oci_object = ObjectStorage("OCI Object Storage") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Networking
    aws_nlb = NLB("AWS NLB") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Green)

    azure_lb = LB("Azure LB") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Orange)

    gcp_gclb = GCLB("GCP GCLB") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Purple)

    alibaba_slb = SLB("Alibaba SLB") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Cyan)

    # Load balancers and ingress
    nginx = Nginx("Nginx Ingress") \
        .connect(aws_nlb, EdgeStyle.Dashed, color=EdgeColor.Gray)

    consul = Consul("Consul Service Mesh") \
        .connect(nginx, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Data layer
    postgres = PostgreSQL("PostgreSQL") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Gray)

    rabbitmq = RabbitMQ("RabbitMQ") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Logging and monitoring
    fluentd = Fluentd("Fluentd Logging") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    loki = Loki("Loki Logging") \
        .connect(fluentd, EdgeStyle.Dashed, color=EdgeColor.Gray)

    cloudwatch = Cloudwatch("CloudWatch Monitoring") \
        .connect(app_service, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Git/CD
    git = Git("Git Repository") \
        .connect(app_deployment, EdgeStyle.Dashed, color=EdgeColor.Gray)

    github = Github("GitHub") \
        .connect(git, EdgeStyle.Dashed, color=EdgeColor.Gray)

    circleci = CircleCI("CircleCI") \
        .connect(github, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Process flow: Ruby/Rails application
    rails = Rails("gapfish-deployer") \
        .connect(github, EdgeStyle.Dashed, color=EdgeColor.Gray)

    ruby = Ruby("Ruby Engine") \
        .connect(rails, EdgeStyle.Solid, color=EdgeColor.Blue)

    # Final diagram output
    diagram = diagrams.Diagram(
        name="gapfish_deployer_architecture",
        filename="gapfish_deployer_architecture.png",
        direction=diagrams.TopDown,
        show=diagrams.SHOW_ALL
    )

    # Add deployment flow elements
    start = StartEnd("Deploy Triggered") \
        .connect(ruby, EdgeStyle.Solid, color=EdgeColor.Green)

    action = Action("Deploy Orchestration") \
        .connect(start, EdgeStyle.Solid, color=EdgeColor.Green)

    decision = Decision("Canary?") \
        .connect(action, EdgeStyle.Solid, color=EdgeColor.Blue)

    document = Document("Deployment Plan") \
        .connect(decision, EdgeStyle.Dashed, color=EdgeColor.Gray)

    app_deployment.connect(document, EdgeStyle.Dashed, color=EdgeColor.Gray)

    # Show subgraphs for different layers
    with diagrams.k8s.Cluster("Kubernetes Cluster") as cluster:
        pass

    # Final rendering
    diagram.save()