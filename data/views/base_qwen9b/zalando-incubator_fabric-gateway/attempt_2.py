from diagrams import Diagram, Cluster
from diagrams.k8s.controlplane import APIServer, API, Deployment, CronJob, DaemonSet, StatefulSet
from diagrams.k8s.network import Ingress, Service
from diagrams.k8s.rbac import ClusterRole, ClusterRoleBinding, Role, RoleBinding, ServiceAccount
from diagrams.k8s.others import CRD, ConfigMap, Secret
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import PostgreSQL, Redis
from diagrams.onprem.monitoring import Prometheus, Grafana, AlertManager
from diagrams.onprem.security import Firewall
from diagrams.onprem.certificates import CertManager
from diagrams.programming.language import Scala, Python, JavaScript
from diagrams.programming.runtime import Akka
from diagrams.onprem.iac import Helm
from diagrams.onprem.gitops import ArgoCD
from diagrams.onprem.vcs import GitHub
from diagrams.saas.identity import Okta

with Diagram("Fabric Gateway Operator Architecture", show=False, direction="TB", ratio="1, 1, 1, 1, 1"):

    # --- External Ecosystem ---
    with Cluster("External Ecosystem"):
        GitHub("GitHub Repo") >> ArgoCD("ArgoCD")
        ArgoCD >> Helm("Helm Charts")
        Helm >> APIServer("Kubernetes API Server")
        Okta("Zalando IAM")
        StackSetController = Kubernetes("StackSet Controller")
        Skipper = Nginx("Skipper Router")

    # --- Control Plane: Fabric Gateway Operator ---
    with Cluster("Fabric Gateway Operator (Control Plane)", color="lightblue"):
        OperatorPod = Deployment("Operator Pod")
        
        with Cluster("Operator Internal Components"):
            # Runtime & Logic
            AkkaRuntime = Akka("Akka Runtime")
            ScalaLogic = Scala("Scala Logic")
            
            # Pipeline Stages
            with Cluster("Route Derivation Pipeline"):
                Validation = Python("Validation Webhook")
                AuthCheck = Scala("JWT Auth Check")
                AuthZCheck = Scala("Privilege AuthZ")
                RateLimit = Scala("Rate Limiting")
                Whitelist = Scala("Service/Emp. Whitelist")
                StackDiscovery = Scala("StackDiscovery")
                FilterInject = Scala("Filter Injection")
            
            Metacontroller = Kubernetes("Metacontroller")
            
            # Connections
            ScalaLogic >> AkkaRuntime
            AkkaRuntime >> Validation >> AuthCheck
            AuthCheck >> AuthZCheck
            AuthZCheck >> RateLimit
            RateLimit >> Whitelist
            Whitelist >> StackDiscovery
            StackDiscovery >> FilterInject
            FilterInject >> Metacontroller
            Metacontroller >> OperatorPod

        RBAC = ClusterRoleBinding("ClusterRoleBinding")
        ServiceAcc = ServiceAccount("ServiceAccount")
        
        OperatorPod >> RBAC
        RBAC >> ServiceAcc
        ServiceAcc >> APIServer

    # --- Data Flow & Resources ---
    with Cluster("Data Flow & Generated Resources"):
        CRD = CRD("FabricGateway CRD")
        Config = ConfigMap("ConfigMaps")
        Secret = Secret("Secrets")
        
        with Cluster("Generated Ingresses"):
            Ingress1 = Ingress("Ingress (v1)")
            Ingress2 = Ingress("Ingress (v2)")
            
            Ingress1 >> Service1 = Service("Service (v1)")
            Ingress2 >> Service2 = Service("Service (v2)")
            
            Service1 >> Skipper
            Service2 >> Skipper

        CRD >> Validation
        Validation >> Metacontroller
        Metacontroller >> Ingress1
        Metacontroller >> Ingress2

    # --- Infrastructure & Observability ---
    with Cluster("Infrastructure & Observability"):
        Etcd = PostgreSQL("Etcd")
        Kafka = Kafka("Kafka")
        Redis = Redis("Redis")
        
        with Cluster("Monitoring Stack"):
            Prometheus = Prometheus("Prometheus")
            Grafana = Grafana("Grafana")
            AlertManager = AlertManager("AlertManager")
            
            OperatorPod >> Prometheus
            Prometheus >> Grafana
            
            Prometheus >> AlertManager

    # --- Networking & Security ---
    with Cluster("Network & Security"):
        Firewall = Firewall("Firewall / Network Policies")
        CertManager = CertManager("CertManager")
        
        APIServer >> Firewall
        OperatorPod >> Firewall
        Skipper >> Firewall
        
        CertManager >> APIServer
        CertManager >> OperatorPod

    # --- Styling ---
    OperatorPod = OperatorPod.fill("#4285F4").stroke("black", width=2)
    ScalaLogic = ScalaLogic.fill("#E74C3C").stroke("black", width=2)
    Validation = Validation.fill("#3498DB").stroke("black", width=2)
    Metacontroller = Metacontroller.fill("#9B59B6").stroke("black", width=2)
    CRD = CRD.fill("#2ECC71").stroke("black", width=2)
    
    # Color code the pipeline stages
    for node in [AuthCheck, AuthZCheck, RateLimit, Whitelist, StackDiscovery, FilterInject]:
        node = node.fill("#F39C12").stroke("black", width=1)