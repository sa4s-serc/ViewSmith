from diagrams import Diagram, Node, Edge, Component
from diagrams.aws.security import IAM, AWS, SecurityHub
from diagrams.aws.compute import EC2, Lambda, ECS
from diagrams.aws.network import VPC, ALB, ELB, VPCFlowLogs, Route53, NATGateway
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.azure.identity import ManagedIdentities, Azure
from diagrams.k8s.controlplane import K8S, KubeProxy
from diagrams.programming.framework import Flask
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.azure.compute import AKS
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch
from diagrams.aws.security import IAMRole, KMS
from diagrams.aws.network import CloudFront
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import Rekognition
from diagrams.aws.compute import EC2ContainerRegistry
from diagrams.azure.network import AppGateway
from diagrams.aws.mobile import APIGateway
from diagrams.aws.enduser import Appstream20
from diagrams.aws.integration import Appsync
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.compute import EC2Instances
from diagrams.aws.network import VPCPeering
from diagrams.aws.database import DynamoDB, Neptune
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.compute import AutoScaling
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.database import RDS
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.compute import EC2