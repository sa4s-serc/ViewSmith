from diagrams import Cluster, Cloud, Shape
from diagrams.aws.network import ALB, ELB
from diagrams.k8s.controlplane import API, APIServer, ControllerManager, KubeProxy, Kubelet
from diagrams.k8s.others import CRD
from diagrams.onprem.network import Envoy, Traefik
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.gcp.network import CDN
from diagrams.onprem.iac import ArgoCD
from diagrams.generic.generic import Database
from diagrams.programming.language import Scala
from diagrams.programming.flowchart import StartEnd, Decision

# Define the diagram
with Cluster("Zalando Incubator Fabric Gateway Architecture"):
    # Control Plane Components
    operator = Shape("Operator", label="Gateway Operator", color="blue", fill="lightblue")
    metacontroller = Shape("Metacontroller", label="Metacontroller\n(Composite Controller)", color="green", fill="lightgreen")
    admission_controller = Shape("Admission Controller", label="Admission Controller\n(ValidatingWebhook)", color="red", fill="lightcoral")

    # Data Plane Components
    ingress = Shape("Ingress", label="Ingress\n(Helm/Chart)", color="purple", fill="lavender")
    skipper = Shape("Skipper", label="Skipper", color="orange", fill="lightyellow")
    skipper_filters = Shape("Skipper Filters", label="Skipper Filters\n(Routing Logic)", color="orange", fill="lightyellow", shape="cylinder")

    # Infrastructure & External Services
    kubernetes_cluster = Cloud("Kubernetes Cluster", label="K8s Cluster")
    external_services = Shape("External Services", label="External Services\n(IDP, Auth Providers)", color="cyan", fill="lightcyan")
    observability = Cluster("Observability", label="Observability Stack", color="darkgreen", fill="darkgreen")
    
    # Metrics & Dashboards
    prometheus = Shape("Prometheus", label="Prometheus", color="darkblue", fill="darkblue")
    grafana = Shape("Grafana", label="Grafana", color="darkred", fill="darkred")
    kubernetes_cluster.network_to_cluster = Shape("Kubernetes Cluster", label="Kubernetes Cluster", color="gray", fill="lightgray")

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
    ingress >> skipper_filters

    # Skipper filters handle routing logic
    skipper_filters >> skipper

    # Kubernetes Cluster contains the components
    kubernetes_cluster.network_to_cluster >> operator
    kubernetes_cluster.network_to_cluster >> admission_controller
    kubernetes_cluster.network_to_cluster >> metacontroller
    kubernetes_cluster.network_to_cluster >> ingress
    kubernetes_cluster.network_to_cluster >> skipper
    kubernetes_cluster.network_to_cluster >> skipper_filters
    kubernetes_cluster.network_to_cluster >> prometheus
    kubernetes_cluster.network_to_cluster >> grafana
    kubernetes_cluster.network_to_cluster >> external_services

    # Observability Stack
    prometheus >> grafana
    prometheus >> kubernetes_cluster
    grafana >> kubernetes_cluster

    # External Services for Auth and Rate Limiting
    external_services >> skipper_filters

    # Start End for the whole system
    StartEnd("Fabric Gateway Controller") >> operator
    operator >> StartEnd("Fabric Gateway Controller")

    # CDN for Documentation (optional, based on summary)
    CDN.label("Documentation Site") >> kubernetes_cluster

# Legend
legend = Cluster("Legend", label="Legend")
legend << Shape("Operator", label="Gateway Operator", color="blue", fill="lightblue")
legend << Shape("Metacontroller", label="Metacontroller", color="green", fill="lightgreen")
legend << Shape("Admission Controller", label="Admission Controller", color="red", fill="lightcoral")
legend << Shape("Ingress", label="Ingress", color="purple", fill="lavender")
legend << Shape("Skipper", label="Skipper", color="orange", fill="lightyellow")
legend << Cloud("Kubernetes Cluster", label="Kubernetes Cluster", color="gray", fill="lightgray")
legend << Shape("External Services", label="External Services", color="cyan", fill="lightcyan")