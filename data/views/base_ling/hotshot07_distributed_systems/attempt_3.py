```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.business import A4B
from diagrams.aws.compute import EC2, ELB, RDS, DynamoDB, S3, Lambda, ECS, ECR, Fargate, Lightsail
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.azure.compute import AKS, ContainerApps
from diagrams.azure.identity import ActiveDirectory
from diagrams.programming.framework import React, Flask
from diagrams.aws.security import IAM, Cognito
from diagrams.aws.network import VPC, Subnet, InternetGateway, VPCPeering, VPCFlowLogs
from diagrams.k8s.controlplane import API
from diagrams.aws.database import DynamoDB as DynamoDBNode, Aurora
from diagrams.aws.enduser import Appstream20
from diagrams.aws.integration import Appsync, SQS, SNS
from diagrams.aws.ml import SageMaker
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import SSM, CloudWatch
from diagrams.aws.migration import DataSync
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, Subnet, InternetGateway
from diagrams.aws.mobile import APIGateway
from diagrams.azure.compute import AKS
from diagrams.aws.security import IAM
from diagrams.aws.database import Dynamo