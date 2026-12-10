```python
from diagrams import Diagram, Node, Group
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog

d = Diagram("zalando-incubator_fabric-gateway", title="Fabric Gateway Architecture", show=False)
d = Diagram("zalando-incubator_fabric-gateway", title="Fabric Gateway Architecture", show=False)

with d.subgraph("Cluster Infrastructure") as c:
    c = Node("Kubernetes Cluster", fillcolor="#00529B", color="#00529B", fontsize=14)
    c = Node("EC2 Instances", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("EKS", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("ECS", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("ECR", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("ELB", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("ALB", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("NLB", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("Route53", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("VPC", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("VPC Peering", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("VPC Flow Logs", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("VPC Interface", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("VPCCustomerGateway", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("EKS", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("ECR", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("ECR Registry", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)
    c = Node("EKS", fillcolor="#A9CFF0", color="#A9CFF0", fontsize=12)

with d.subgraph("Kubernetes Layer") as k8s:
    k8s = Node("K8s API Server", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Cluster", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Deployment", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Service", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Pod", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Ingress", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Role", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s RoleBinding", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s ServiceAccount", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s CRD", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s ConfigMap", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s Secret", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s PV", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s PVC", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s PVC", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s PVC", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s PVC", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    k8s = Node("K8s PVC", fillcolor="#FFC000", color="#FFC000", fontsize=14)

with d.subgraph("Operator Layer") as op:
    op = Node("Fabric Gateway Operator", fillcolor="#7030A0", color="#7030A0", fontsize=14)
    op = Node("Boot.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("AppConfig.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("FeatureFlags.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("HttpsContext.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("IngressDerivationChain.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("ControllerManager", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("CRD", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("K8s CRD", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    op = Node("K8s CRD", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("Domain Layer") as domain:
    domain = Node("GatewayMeta", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    domain = Node("GatewayStatus", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    domain = Node("ValidationDomain", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    domain = Node("SynchDomain", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("Web Layer") as web:
    web = Node("REST API Endpoints", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    web = Node("/synch", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    web = Node("/validate", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    web = Node("/health", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    web = Node("JsonModels.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    web = Node("TracingSupport.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    web = Node("HttpsContext.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("Service Layer") as service:
    service = Node("Route Derivation Engine", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    service = Node("ResourcePersistenceValidations.scala", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("StackSet Operations", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("Zero-Downtime Ingress", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("Feature Flags", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("Monocle Lenses", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("Composable Path Matching", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("Functional Programming", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("Strategy Pattern", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    service = Node("GatewayFeatureDerivation", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("Security Layer") as security:
    security = Node("Token Authentication", fillcolor="#FFC000", color="#FFC000", fontsize=14)
    security = Node("OAuth2 Token Validation", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    security = Node("TLS Enforcement", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    security = Node("Rate Limiting", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    security = Node("Service Whitelisting", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    security = Node("Employee Whitelisting", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    security = Node("CORS Support", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    security = Node("Role-Based Access", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("External Services") as ext:
    ext = Node("StackSets", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    ext = Node("External Stacks", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    ext = Node("External Service Provider", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    ext = Node("External API Gateway", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    ext = Node("External StackSet", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("Monitoring & Observability") as monitoring:
    monitoring = Node("Prometheus", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    monitoring = Node("Grafana", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    monitoring = Node("Datadog", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    monitoring = Node("CloudWatch", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    monitoring = Node("CloudWatch Alarm", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    monitoring = Node("CloudWatch Logs", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    monitoring = Node("CloudWatch Event", fillcolor="#FFC000", color="#FFC000", fontsize=12)

with d.subgraph("Data Layer") as data:
    data = Node("Aurora", fillcolor="#FFC000", color="#FFC000", fontsize=12)
    data =