from diagrams import Diagram, Cluster, Node
from diagrams.k8s.controlplane import APIServer, Deployment, DaemonSet
from diagrams.k8s.network import Ingress, Service
from diagrams.k8s.rbac import ClusterRoleBinding, ServiceAccount
from diagrams.k8s.others import CRD, ConfigMap, Secret
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import Redis
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.security import Firewall
from diagrams.onprem.certificates import CertManager
from diagrams.programming.language import Scala, Python, JavaScript, TypeScript
from diagrams.programming.runtime import Akka
from diagrams.onprem.iac import Helm
from diagrams.onprem.gitops import ArgoCD
from diagrams.onprem.vcs import GitHub
from diagrams.saas.identity import Okta
from diagrams.generic.network import LoadBalancer

with Diagram("Fabric Gateway Operator Architecture", show=False, direction="TB", ratio="1, 2, 1, 1, 1"):

    # --- External Ecosystem ---
    with Cluster("External Ecosystem", color="lightgray"):
        github = GitHub("GitHub Repo")
        argo = ArgoCD("ArgoCD / StackSets")
        helm = Helm("Helm Charts")
        iam = Okta("Zalando IAM (Okta)")
        skipper = Nginx("Skipper Router")
        stackset_ctrl = Kubernetes("StackSet Controller")

    # --- Control Plane: Fabric Gateway Operator ---
    with Cluster("Fabric Gateway Operator (Control Plane)", color="lightblue"):
        operator_pod = Deployment("Operator Pod")
        
        with Cluster("Runtime & Logic"):
            akka_runtime = Akka("Akka Runtime")
            scala_logic = Scala("Scala Business Logic")
            
            # Admission Webhook
            webhook = Python("Validating Webhook (/validate)")
            
            # Pipeline Stages (Decorators)
            with Cluster("Route Derivation Pipeline"):
                auth_jwt = Scala("JWT Authentication")
                authz_priv = Scala("Privilege Authorization")
                rate_limit = Scala("Rate Limiting")
                whitelist = Scala("Service/Emp. Whitelist")
                stack_discovery = Scala("StackSet Discovery")
                filter_inject = Scala("Filter Injection")
                
                # Internal Pipeline Flow
                scala_logic >> akka_runtime
                akka_runtime >> webhook
                webhook >> auth_jwt
                auth_jwt >> authz_priv
                authz_priv >> rate_limit
                rate_limit >> whitelist
                whitelist >> stack_discovery
                stack_discovery >> filter_inject
                filter_inject >> operator_pod

        # RBAC
        rbac_binding = ClusterRoleBinding("ClusterRoleBinding")
        svc_account = ServiceAccount("ServiceAccount")
        
        operator_pod >> rbac_binding
        rbac_binding >> svc_account
        svc_account >> api_server

        # Metacontroller Integration
        metacontroller = Kubernetes("Metacontroller")
        operator_pod >> metacontroller

    # --- Kubernetes API & Core ---
    with Cluster("Kubernetes Cluster Core", color="lightyellow"):
        api_server = APIServer("Kubernetes API Server")
        etcd = PostgreSQL("Etcd Cluster")
        ingress_class = Ingress("Ingress Class")
        
        webhook >> api_server
        metacontroller >> api_server
        api_server >> etcd

    # --- Data Flow & Generated Resources ---
    with Cluster("Data Flow & Generated Resources", color="lightgreen"):
        crd = CRD("FabricGateway CRD")
        config_map = ConfigMap("ConfigMaps")
        secret = Secret("Secrets")
        
        with Cluster("Dynamic Ingress Generation"):
            ingress_v1 = Ingress("Ingress (v1)")
            ingress_v2 = Ingress("Ingress (v2)")
            
            # Connectors to backends
            service_v1 = Service("Service (v1)")
            service_v2 = Service("Service (v2)")
            
            ingress_v1 >> service_v1
            ingress_v2 >> service_v2
            service_v1 >> skipper
            service_v2 >> skipper
            
            # Annotations for traffic splitting
            ingress_v1.notl("zalando.org/backend-weights", "v1:100") >> ingress_v1.l("v1 Host")
            ingress_v2.notl("zalando.org/backend-weights", "v2:100") >> ingress_v2.l("v2 Host")

        # Data Flow
        crd >> webhook
        metacontroller >> ingress_v1
        metacontroller >> ingress_v2
        webhook >> metacontroller

    # --- Infrastructure & Observability ---
    with Cluster("Infrastructure & Observability", color="lightpink"):
        kafka = Kafka("Kafka (Events)")
        redis_cache = Redis("Redis Cache")
        
        with Cluster("Monitoring Stack"):
            prometheus = Prometheus("Prometheus")
            grafana = Grafana("Grafana")
            alert_mgr = AlertManager("AlertManager")
            
            operator_pod >> prometheus
            prometheus >> grafana
            prometheus >> alert_mgr

        operator_pod >> kafka
        operator_pod >> redis_cache

    # --- Network & Security ---
    with Cluster("Network & Security", color="lightcoral"):
        firewall = Firewall("Firewall / Network Policies")
        cert_manager = CertManager("CertManager (TLS)")
        lb = LoadBalancer("Load Balancer")
        
        # Security Flows
        api_server >> firewall
        operator_pod >> firewall
        skipper >> firewall
        
        # TLS Management
        cert_manager >> api_server
        cert_manager >> webhook
        cert_manager >> operator_pod
        
        # External Access
        lb >> api_server
        lb >> webhook
        
        # Network Policies (Implicit)
        ingress_class.l("Path Matching: Exact/Dynamic/Wildcard")

    # --- Styling ---
    operator_pod = operator_pod.fill("#4285F4").stroke("black", width=2)
    scala_logic = scala_logic.fill("#E74C3C").stroke("black", width=2)
    webhook = webhook.fill("#3498DB").stroke("black", width=2)
    metacontroller = metacontroller.fill("#9B59B6").stroke("black", width=2)
    crd = crd.fill("#2ECC71").stroke("black", width=2)
    
    # Color code pipeline stages
    for node in [auth_jwt, authz_priv, rate_limit, whitelist, stack_discovery, filter_inject]:
        node = node.fill("#F39C12").stroke("black", width=1)
    
    # External colors
    github = github.fill("#F05138").stroke("black", width=1)
    argo = argo.fill("#326ce5").stroke("black", width=1)
    skipper = skipper.fill("#333").stroke("black", width=1)

from diagrams.k8s import Kubernetes
from diagrams.onprem.web import Nginx
from diagrams.onprem.queue import AlertManager