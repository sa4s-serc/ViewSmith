```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, EKS, ELB
from diagrams.aws.storage import EFS, EBS, S3
from diagrams.k8s.controlplane import K8S, Pod, Deployment, Service, PVC, PVCClaim
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.aws.storage import EFS
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import ClusterRole, ClusterRoleBinding
from diagrams.azure.database import CosmosDB
from diagrams.aws.storage import S3ObjectLambdaAccessPoints
from diagrams.aws.management import ServiceCatalog
from diagrams.azure.compute import ManagedIdentities
from diagrams.k8s.infra import Master
from diagrams.k8s.controlplane import Kubelet, KubeProxy, KubeScheduler
from diagrams.k8s.storage import PV, PVC
from diagrams.aws.compute import EC2Instance
from diagrams.aws.storage import EBSVolume, EFSFileSystem
from diagrams.k8s.compute import StatefulSet, ReplicaSet
from diagrams.aws.storage import S3Bucket
from diagrams.aws.compute import EC2ContainerRegistry
from diagrams.aws.storage import EFSInfrequentaccessPrimaryBg, EFSStandardPrimaryBg
from diagrams.k8s.podconfig import ConfigMap, Secret
from diagrams.aws.security import IAM, KMS
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.controlplane import Kubelet, KubeProxy, KubeScheduler
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
from diagrams.aws.security import KMS, SecretsManager
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.aws.database import RDS, DynamoDB
from diagrams.azure.identity import AKS
from diagrams.k8s.ecosystem import Helm
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import DaemonSet, Job, CronJob
from diagrams.k8s.network import Ingress
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim
from diagrams.k8s.controlplane import KProxy
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.k8s.podconfig import Secret, ConfigMap
from diagrams.aws.network import VPC, Subnet, NLB, ELBApplicationLoadBalancer
