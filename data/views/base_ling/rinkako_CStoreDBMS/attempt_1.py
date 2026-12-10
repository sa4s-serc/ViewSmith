```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.general import Client, General
from diagrams.aws.compute import EC2, ELB, S3, Lambda
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCRouter
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import Shield, GuardDuty
from diagrams.aws.storage import S3, EBS, EFS, Glacier
from diagrams.aws.compute import Fargate, Lightsail
from diagrams.aws.network import NLB, ELBClassic, ELBNetwork, VPCPeering, VPCFlowLogs, VPCRouter, NATGateway, RouteTable, VPCustomerGateway
from diagrams.aws.database import RDSInstance, DynamoDB, AuroraInstance
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazel