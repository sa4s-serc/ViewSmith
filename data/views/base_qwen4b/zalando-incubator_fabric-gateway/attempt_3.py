from diagrams import Cluster, Diagram
from diagrams.k8s.controlplane import CRD, API, APIServer, ControllerManager, KubeProxy, Kubelet
from diagrams.k8s.others import Ingress
from diagrams.programming.language import Scala
from diagrams.programming.flowchart import StartEnd, Decision
from diagrams.onprem.network import Envoy
from diagrams.onprem.monitoring import Prometheus
from diagrams.gcp.network import CDN
from diagrams.programming.framework import Kotlin

# Define the diagram
diagram = Diagram("Zalando Incubator Fabric Gateway", show=False)

with Cluster("Control Plane (Kubernetes Metacontroller)") as control_plane:
    # Components
    operator = Shape("Gateway Operator", label="Gateway Operator\n(Akka HTTP)", fill="lightblue", color="blue", shape="cylinder")
    metacontroller = Shape("Metacontroller", label="Metacontroller\n(Composite Controller)", fill="lightgreen", color="green", shape="cylinder")
    webhook = Shape("Admission Controller", label="Admission Controller\n(ValidatingWebhook)", fill="lightcoral", color="red", shape="cylinder")

    # Relationships
    webhook << CRD
    operator << API
    operator >> metacontroller
    metacontroller << Ingress

with Cluster("Data Plane (Skipper & Ingress)") as data_plane:
    # Components
    ingress_resource = Ingress("Ingress Resources", fill="lavender", color="purple", shape="cylinder")
    skipper = Shape("Skipper Router", label="Skipper\n(Routing Engine)", fill="lightyellow", color="orange", shape="cylinder")

    # Relationships
    metacontroller >> ingress_resource
    ingress_resource >> skipper

with Cluster("Feature Derivation Pipeline (Authz/Rate Limiting)") as pipeline:
    # Components
    auth_pipeline = Shape("Feature Derivation Pipeline", label="Pipeline\n(Auth, Authz, Rate Limit)", fill="orange", color="darkorange", shape="rectangle")
    skipper_filters = Shape("Skipper Filters", label="Skipper Filters", fill="lightyellow", color="orange", shape="cylinder")
    external_idp = Shape("External IDP", label="External IDP\n(OIDC/OAuth2)", fill="cyan", color="lightcyan", shape="cylinder")
    stacksets = Shape("StackSets", label="StackSets\n(Dynamic Services)", fill="cyan", color="lightcyan", shape="cylinder")

    # Relationships
    skipper >> auth_pipeline
    auth_pipeline >> skipper_filters
    external_idp ..> auth_pipeline
    stacksets ..> auth_pipeline

with Cluster("Infrastructure & Documentation") as infra:
    # Components
    k8s_cluster = Cloud("Kubernetes Cluster", fill="lightgray", color="gray", shape="cloud")
    docs = Shape("Documentation Site", label="Docs Site\n(MkDocs + Lunr.js)", fill="darkblue", color="darkblue", shape="cylinder")
    prometheus = Shape("Prometheus", label="Prometheus", fill="darkblue", color="darkblue", shape="cylinder")

    # Relationships
    k8s_cluster >> operator
    k8s_cluster >> metacontroller
    k8s_cluster >> ingress_resource
    k8s_cluster >> prometheus
    prometheus >> docs
    docs >> CDN

# Main Flow
StartEnd("Zalando Gateway Controller") >> operator
operator >> StartEnd("Zalando Gateway Controller")

# Styling for clarity
metacontroller << CRD
webhook << CRD