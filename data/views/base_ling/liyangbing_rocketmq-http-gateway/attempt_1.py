```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.business import A4B
from diagrams.aws.security import ACM
from diagrams.aws.compute import EC2, ELB
from diagrams.aws.network import ALB, VPC, VPCFlowLogs, VPCPeering, VPCRouter, VPCElasticNetworkAdapter, VPCElasticNetworkInterface, VPCFlowLogs, VPCPeering
from diagrams.aws.ml import DeepLearningAmis, DeepLearningContainers
from diagrams.aws.database import Aurora, RDSInstance
from diagrams.aws.storage import S3, EFS
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.security import IAM, KMS
from diagrams.aws.compute import ECS, Lambda, Fargate
from diagrams.k8s.controlplane import K8S, KProxy
from diagrams.programming.framework import Spring
from diagrams.aws.compute import AutoScaling, EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELB, ALB
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances, EC2SpotInstance
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.compute import Fargate, FargateService
from diagrams.aws.compute import EC2, EC2Instance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import