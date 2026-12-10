from diagrams import Diagram, Node
from diagrams.aws.compute import EC2, EC2Instance, EC2AutoScaling, EC2ContainerRegistry, EC2SpotInstance, EC2ImageBuilder
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCRouter
from diagrams.aws.storage import EBS, EFS, S3
from diagrams.aws.database import Aurora, DynamoDB, RDSInstance, MySQL, PostgreSQL, MongoDB
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS, SecretsManager
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.ml import SageMaker, SageMakerTrainingJob
from diagrams.aws.compute import Lambda, ECS, EKS, ECR, ECSCluster
from diagrams.k8s.controlplane import K8S, K8SNode, K8SCluster
from diagrams.onprem.queue import RabbitMQ, Kafka
from diagrams.programming.framework import Python, NodeJS, Go, Rust
from diagrams.generic.os import Linux, Ubuntu
from diagrams.aws.compute import EC2Instance, EC2ContainerService
from diagrams.aws.network import ELB, ELBApplicationLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2SpotInstance, EC2ReservedInstance
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.compute import EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance
from diagrams.aws.network import VPC
from diagrams.aws.storage import EBS, EFS
from diagrams.aws.database import RDSInstance, MySQL, PostgreSQL
from diagrams.aws.compute import EC2AutoScaling, EC2SpotInstance
from diagrams.aws.compute import EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService, EC2ContainerRegistry
from diagrams.aws.compute import EC2Instance, EC2ContainerService,