from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCInterface
from diagrams.aws.security import IAM, WAF, Shield, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.k8s.controlplane import K8S, K8SCluster, K8SNode, K8SDeployment
from diagrams.programming.framework import Flask, Django
from diagrams.generic.os import Ubuntu, Linux
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.security import IAMRole
from diagrams.k8s.rbac import Role, RoleBinding
from diagrams.aws.compute import Lambda, ECS, ECR

with Diagram("PyJailBreak Architecture", show=False, fontsize="12pt"):
    # Frontend (Next.js)
    frontend = Node("Next.js Frontend", fillcolor="#4A90D9", color="white", fontcolor="white", shape="box")
    # Backend (Flask)
    backend = Node("Flask Backend", fillcolor="#50B86C", color="white", fontcolor="white", shape="box")
    # Attack Engine
    attack_engine = Node("Attack Engine (pwntools)", fillcolor="#E8724B", color="white", fontcolor="white", shape="box")
    # Load Balancer
    load_balancer = Node("Load Balancer (ALB)", fillcolor="#F0A030", color="white", fontcolor="white", shape="box")
    # Web Dashboard
    dashboard = Node("Web Dashboard", fillcolor="#7B68EE", color="white", fontcolor="white", shape="box")
    # Data Grid
    data_grid = Node("Data Grid Interface", fillcolor="#8B5CF6", color="white", fontcolor="white", shape="box")
    # Payload Manager
    payload_manager = Node("Payload Manager", fillcolor="#EC4899", color="white", fontcolor="white", shape="box")
    # Redux Store
    redux_store = Node("Redux State Store", fillcolor="#10B981", color="white", fontcolor="white", shape="box")
    # API Gateway
    api_gateway = Node("API Gateway", fillcolor="#0EA5E9", color="white", fontcolor="white", shape="box")
    # Database
    database = Node("Database (RDS/NoSQL)", fillcolor="#6366F1", color="white", fontcolor="white", shape="box")
    # Storage
    storage = Node("Storage (S3/DFS)", fillcolor="#94A3B8", color="white", fontcolor="white", shape="box")
    # Message Queue
    message_queue = Node("Message Queue (Kafka)", fillcolor="#64748B", color="white", fontcolor="white", shape="box")
    # WAF
    waf = Node("WAF & Security", fillcolor="#EF4444", color="white", fontcolor="white", shape="box")
    # CloudWatch
    cloudwatch = Node("CloudWatch Monitoring", fillcolor="#3B82F6", color="white", fontcolor="white", shape="box")
    # IAM
    iam = Node("IAM & Access Control", fillcolor="#65A30D", color="white", fontcolor="white", shape="box")
    # Secrets Manager
    secrets_manager = Node("Secrets Manager", fillcolor="#A855F7", color="white", fontcolor="white", shape="box")
    # Emulation Mode
    emulation = Node("Emulation Mode", fillcolor="#B45309", color="white", fontcolor="white", shape="box")
    # Example Servers
    examples = Node("Example Servers (Vulnerable)", fillcolor="#575374", color="white", fontcolor="white", shape="box")
    # Payload Storage
    payload_storage = Node("Payload Storage (JSON)", fillcolor="#F97316", color="white", fontcolor="white", shape="box")

    # Connections between components
    frontend >> dashboard
    dashboard >> payload_manager
    payload_manager >> payload_storage
    payload_manager >> data_grid
    data_grid >> payload_manager
    payload_manager >> emulation
    payload_manager >> redux_store

    backend >> api_gateway
    api_gateway >> database
    api_gateway >> waf
    api_gateway >> cloudwatch
    api_gateway >> secrets_manager
    api_gateway >> message_queue

    attack_engine >> database
    attack_engine >> api_gateway
    attack_engine >> waf
    attack_engine >> cloudwatch
    attack_engine >> emulation

    frontend >> backend
    backend >> attack_engine

    # K8s cluster for deployment
    k8s_cluster = Node("K8s Cluster", fillcolor="#64748B", color="white", fontcolor="white", shape="box")
    k8s_cluster >> backend
    k8s_cluster >> frontend

    # Architecture flow
    frontend << api_gateway
    backend << database
    backend << attack_engine
    attack_engine << database

    # Additional connections
    examples << attack_engine
    examples << database

    # Redux store connection
    redux_store >> payload_manager
    redux_store >> dashboard
    redux_store >> backend

    # Data grid interaction
    data_grid << payload_manager
    data_grid << attack_engine

    # Security layer
    waf >> security
    waf << api_gateway

    # Monitoring
    cloudwatch >> attack_engine
    cloudwatch >> api_gateway

    # Secrets management
    secrets_manager >> database
    secrets_manager >> attack_engine

    # Emulation mode
    emulation << attack_engine
    emulation << payload_manager

    # Payload storage
    payload_storage >> database
    payload_storage >> attack_engine

    # Documentation & API
    api_gateway >> backend

    # Load Balancer
    load_balancer >> backend
    load_balancer >> frontend

    # Scalability
    k8s_cluster >> load_balancer
    k8s_cluster >> backend

    # External services
    storage >> database
    storage >> frontend
    message_queue >> backend
    message_queue >> attack_engine