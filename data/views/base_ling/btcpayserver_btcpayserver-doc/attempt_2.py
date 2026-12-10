from diagrams import diagrams
from diagrams.aws.compute import EC2, ECS, Lambda, EC2ContainerService, AutoScaling, EC2Instance, EC2SpotInstance, ELB, ALB, VPC, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.network import ALB, ELB, VPC, VPCPeering, VPCFlowLogs, VPC, VPCPeering
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.security import IAM, KMS, Shield
from diagrams.aws.monitoring import Prometheus, CloudWatch, Metrics
from diagrams.aws.devtools import DeveloperTools, CLI
from diagrams.aws.integration import SNS, EventBridge, SQS
from diagrams.aws.database import RDS, Aurora, DynamoDB, RDSInstance, AuroraInstance
from diagrams.azure.compute import AKS, AzureContainerService, AzureMachineLearning
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.ml import AzureML, AIHub
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.inmemory import Redis
from diagrams.programming.framework import Django
from diagrams.gcp.compute import GKE
from diagrams.azure.network import VNet
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.ml import AIHub
from diagrams.k8s.controlplane import K8S, KubeProxy

# Define the architecture view as a diagram
with diagrams.Diagram('btcpayserver', show={}) as d:
    # Define components
    d.add(EC2('EC2 Instances', kind='ec2'))
    d.add(ECS('ECS Services', kind='ecs'))
    d.add(Lambda('Lambda Functions', kind='lambda'))
    d.add(EC2ContainerService('ECS Containers', kind='ecs'))
    d.add(AutoScaling('Auto Scaling Groups', kind='autoscaling'))
    d.add(EC2SpotInstance('Spot Instances', kind='ec2'))
    d.add(ALB('Application Load Balancer', kind='alb'))
    d.add(ELB('Classic Load Balancer', kind='elb'))
    d.add(VPC('VPC (Virtual Private Cloud)', kind='vpc'))
    d.add(VPCPeering('VPC Peering', kind='vpc-peering'))
    d.add(VPCFlowLogs('VPC Flow Logs', kind='vpc-flow-logs'))
    d.add(S3('S3 Storage', kind='s3'))
    d.add(EFS('EFS', kind='efs'))
    d.add(EBS('EBS Volumes', kind='ebs'))
    d.add(IAM('IAM', kind='iam'))
    d.add(KMS('KMS', kind='kms'))
    d.add(Shield('Shield', kind='shield'))
    d.add(Prometheus('Prometheus', kind='prometheus'))
    d.add(CloudWatch('CloudWatch', kind='cloudwatch'))
    d.add(Metrics('Metrics', kind='metrics'))
    d.add(DeveloperTools('Developer Tools', kind='devtools'))
    d.add(CLI('CLI', kind='cli'))
    d.add(SNS('SNS', kind='sns'))
    d.add(EventBridge('EventBridge', kind='eventbridge'))
    d.add(SQS('SQS', kind='sqs'))
    d.add(RDS('RDS', kind='rds'))
    d.add(Aurora('Aurora', kind='aurora'))
    d.add(DynamoDB('DynamoDB', kind='dynamodb'))
    d.add(RDSInstance('RDS Instance', kind='rds-instance'))
    d.add(AKS('AKS', kind='aks'))
    d.add(AzureContainerService('Azure Container Service', kind='acs'))
    d.add(AzureML('Azure ML', kind='azureml'))
    d.add(ManagedIdentities('Managed Identities', kind='managed-identities'))
    d.add(ActiveDirectory('Active Directory', kind='active-directory'))
    d.add(AzureML('Azure ML', kind='azureml'))
    d.add(AIHub('AI Hub', kind='aihub'))
    d.add(PostgreSQL('PostgreSQL', kind='postgresql'))
    d.add(RabbitMQ('RabbitMQ', kind='rabbitmq'))
    d.add(Redis('Redis', kind='redis'))
    d.add(GKE('GKE', kind='gke'))
    d.add(VNet('VNet', kind='vnet'))
    d.add(ManagedBlockchain('Managed Blockchain', kind='managed-blockchain'))
    d.add(K8S('K8S', kind='k8s'))
    d.add(KubeProxy('KubeProxy', kind='kube-proxy'))
    d.add(CloudWatch('CloudWatch', kind='cloudwatch'))
    d.add(Prometheus('Prometheus', kind='prometheus'))
    d.add(Metrics('Metrics', kind='metrics'))
    d.add(DeveloperTools('Developer Tools', kind='devtools'))

    # Add annotations for deployment
    d.add(diagrams.aws.general.Client('Client', kind='client'))
    d.add(diagrams.aws.general.Client('Admin', kind='client'))
    d.add(diagrams.aws.general.Client('Developer', kind='client'))
    d.add(diagrams.aws.general.Client('User', kind='client'))

    # Add connectors
    d.add(diagrams.aws.network.ALB('ALB', kind='alb'))
    d.add(diagrams.aws.network.ELB('ELB', kind='elb'))
    d.add(diagrams.aws.network.VPC('VPC', kind='vpc'))
    d.add(diagrams.aws.network.VPCPeering('VPC Peering', kind='vpc-peering'))
    d.add(diagrams.aws.network.VPCFlowLogs('VPC Flow Logs', kind='vpc-flow-logs'))
    d.add(diagrams.aws.storage.S3('S3', kind='s3'))
    d.add(diagrams.aws.storage.EFS('EFS', kind='efs'))
    d.add(diagrams.aws.storage.EBS('EBS', kind='ebs'))
    d.add(diagrams.aws.security.IAM('IAM', kind='iam'))
    d.add(diagrams.aws.security.KMS('KMS', kind='kms'))
    d.add(diagrams.aws.security.Shield('Shield', kind='shield'))
    d.add(diagrams.aws.monitoring.Prometheus('Prometheus', kind='prometheus'))
    d.add(diagrams.aws.monitoring.CloudWatch('CloudWatch', kind='cloudwatch'))
    d.add(diagrams.aws.monitoring.Metrics('Metrics', kind='metrics'))
    d.add(diagrams.aws.devtools.DeveloperTools('Developer Tools', kind='devtools'))
    d.add(diagrams.aws.devtools.CLI('CLI', kind='cli'))
    d.add(diagrams.aws.integration.SNS('SNS', kind='sns'))
    d.add(diagrams.aws.integration.EventBridge('EventBridge', kind='eventbridge'))
    d.add(diagrams.aws.integration.SQS('SQS', kind='sqs'))
    d.add(diagrams.aws.database.RDS('RDS', kind='rds'))
    d.add(diagrams.aws.database.Aurora('Aurora', kind='aurora'))
    d.add(diagrams.aws.database.DynamoDB('DynamoDB', kind='dynamodb'))
    d.add(diagrams.aws.database.RDSInstance('RDS Instance', kind='rds-instance'))
    d.add(diagrams.azure.compute.AKS('AKS', kind='aks'))
    d.add(diagrams.azure.compute.AzureContainerService('Azure Container Service', kind='acs'))
    d.add(diagrams.azure.ml.AzureML('Azure ML', kind='azureml'))
    d.add(diagrams.azure.identity.ManagedIdentities('Managed Identities', kind='managed-identities'))
    d.add(diagrams.azure.identity.ActiveDirectory('Active Directory', kind='active-directory'))
    d.add(diagrams.azure.ml.AIHub('AI Hub', kind='aihub'))
    d.add(diagrams.onprem.database.PostgreSQL('PostgreSQL', kind='postgresql'))
    d.add(diagrams.onprem.queue.RabbitMQ('RabbitMQ', kind='rabbitmq'))
    d.add(diagrams.onprem.inmemory.Redis('Redis', kind='redis'))
    d.add(diagrams.programming.framework.Django('Django', kind='django'))
    d.add(diagrams.gcp.compute.GKE('GKE', kind='gke'))
    d.add(diagrams.azure.network.VNet('VNet', kind='vnet'))
    d.add(diagrams.aws.blockchain.ManagedBlockchain('Managed Blockchain', kind='managed-blockchain'))
    d.add(diagrams.k8s.controlplane.K8S('K8S', kind='k8s'))
    d.add(diagrams.k8s.controlplane.KubeProxy('KubeProxy', kind='kube-proxy'))

    # Add layout
    d.layout(diagrams.aws.compute.EC2, position=[(100, 100)])
    d.layout(diagrams.aws.network.ALB, position=[(200, 100)])
    d.layout(diagrams.aws.network.VPC, position=[(300, 100)])
    d.layout(diagrams.aws.database.RDS, position=[(400, 100)])
    d.layout(diagrams.azure.compute.AKS, position=[(500, 100)])
    d.layout(diagrams.azure.ml.AIHub, position=[(600, 100)])
    d.layout(diagrams.aws.storage.S3, position=[(700, 100)])
    d.layout(diagrams.aws.monitoring.Prometheus, position=[(800, 100)])
    d.layout(diagrams.aws.monitoring.CloudWatch, position=[(900, 100)])
    d.layout(diagrams.aws.devtools.DeveloperTools, position=[(1000, 100)])

    # Add styles
    d.set_style('class', color='#1f77b4')
    d.set_style('component', color='#ff7f0e')
    d.set_style('connector', color='#2ca02c')
    d.set_style('annotation', color='#d62728')

    # Add legend
    d.add_legend()

    # Render
    d.render('btcpayserver_architecture')