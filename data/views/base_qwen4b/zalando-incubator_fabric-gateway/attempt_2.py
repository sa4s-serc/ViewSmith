from diagrams import Cluster, Diagram
from diagrams.aws.network import ALB
from diagrams.k8s.controlplane import API, APIServer, ControllerManager, KubeProxy, Kubelet
from diagrams.k8s.others import CRD
from diagrams.onprem.network import Envoy
from diagrams.onprem.monitoring import Prometheus
from diagrams.gcp.network import CDN
from diagrams.onprem.iac import ArgoCD
from diagrams.generic.generic import Database
from diagrams.programming.language import Scala
from diagrams.programming.flowchart import StartEnd, Decision

# Define the diagram
diagram = Diagram("Zalando Incubator Fabric Gateway Architecture", show=False)

with Cluster("Zalando Incubator Fabric Gateway"):
    # Control Plane Components
    operator = Shape("Gateway Operator", label="Gateway Operator", color="blue", fill="lightblue", style="rounded")
    metacontroller = Shape("Metacontroller", label="Metacontroller\n(Composite Controller)", color="green", fill="lightgreen", shape="cylinder")
    admission_controller = Shape("Admission Controller", label="Admission Controller\n(ValidatingWebhook)", color="red", fill="lightcoral", shape="rectangle")

    # Data Plane Components
    ingress = Shape("Ingress Resources", label="Ingress\n(Helm/Chart)", color="purple", fill="lavender", shape="cylinder")
    skipper = Shape("Skipper", label="Skipper", color="orange", fill="lightyellow")
    skipper_filters = Shape("Skipper Filters", label="Skipper Filters\n(Routing Logic)", color="orange", fill="lightyellow", shape="cylinder")
    skipper_filters_pipeline = Shape("Feature Derivation Pipeline", label="Feature Derivation Pipeline\n(Auth, Authz, etc.)", color="darkorange", fill="orange", shape="rectangle")

    # Infrastructure & External Services
    kubernetes_cluster = Cloud("Kubernetes Cluster", label="K8s Cluster", fill="lightgray")
    external_services = Shape("External Services", label="External Services\n(IDP, Auth Providers, StackSets)", color="cyan", fill="lightcyan", shape="cylinder")
    documentation = Shape("Documentation", label="Documentation Site\n(MkDocs + Lunr.js)", color="darkblue", fill="darkblue")

    # Metrics & Dashboards
    prometheus = Shape("Prometheus", label="Prometheus", color="darkblue", fill="darkblue", shape="cylinder")
    grafana = Shape("Grafana", label="Grafana", color="darkred", fill="darkred", shape="cylinder")

    # Styling and Connections
    # Operator watches CRDs
    operator << CRD
    operator >> metacontroller
    
    # Metacontroller generates Ingress
    metacontroller >> ingress
    metacontroller >> skipper

    # Admission Controller validates CRDs
    admission_controller << CRD
    admission_controller >> ingress
    
    # Ingress points to Skipper
    ingress >> skipper
    
    # Skipper filters handle routing logic (Pipeline)
    skipper >> skipper_filters_pipeline
    skipper_filters_pipeline >> skipper_filters

    # Kubernetes Cluster contains the components
    kubernetes_cluster.network_to_cluster >> operator
    kubernetes_cluster.network_to_cluster >> admission_controller
    kubernetes_cluster.network_to_cluster >> metacontroller
    kubernetes_cluster.network_to_cluster >> ingress
    kubernetes_cluster.network_to_cluster >> skipper
    kubernetes_cluster.network_to_cluster >> prometheus
    kubernetes_cluster.network_to_cluster >> grafana
    kubernetes_cluster.network_to_cluster >> external_services

    # Observability Stack
    prometheus >> grafana
    prometheus >> kubernetes_cluster
    grafana >> kubernetes_cluster

    # External Services for Auth and Rate Limiting
    external_services >> skipper_filters_pipeline
    external_services >> skipper_filters

    # Start End for the whole system
    StartEnd("Fabric Gateway Controller") >> operator
    operator >> StartEnd("Fabric Gateway Controller")

    # CDN for Documentation (optional, based on summary)
    CDN.label("Documentation Site") >> documentation

# Legend
legend = Cluster("Legend", label="Legend")
legend << Shape("Operator", label="Gateway Operator", color="blue", fill="lightblue", style="rounded")
legend << Shape("Metacontroller", label="Metacontroller", color="green", fill="lightgreen", shape="cylinder")
legend << Shape("Admission Controller", label="Admission Controller", color="red", fill="lightcoral", shape="rectangle")
legend << Shape("Ingress", label="Ingress", color="purple", fill="lavender", shape="cylinder")
legend << Shape("Skipper", label="Skipper", color="orange", fill="lightyellow")
legend << Cloud("Kubernetes Cluster", label="Kubernetes Cluster", color="gray", fill="lightgray")
legend << Shape("External Services", label="External Services", color="cyan", fill="lightcyan", shape="cylinder")
legend << Shape("Pipeline", label="Feature Derivation Pipeline", color="darkorange", fill="orange", shape="rectangle")