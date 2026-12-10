from diagrams import Diagram, Component, Node, Edge
from diagrams.aws.compute import EC2, ELB, EKS, Lambda, ECS, VPC
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCInterface, ALB, ELB as ELBClassic, Route53, VPCPeering, VPCGateway
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.ml import SageMaker, LLM, Agent, Tool, Response, Prompt, Document, Chunk, Summary, Preprocessor, DataLoader, Embedding, Search, Retrieval, RetrievalQuery, Query, Vector, Text, Chat, AgentOutputParser, CustomPromptTemplate, AgentType, ToolType, ToolCall, Thought, Observation, Action, ActionInput, ChatBot, ChatMessage, ChatStream
from diagrams.aws.security import IAM, WAF
from diagrams.aws.monitoring import CloudWatch, XRay
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import CloudWatchAlarms, CloudTrail
from diagrams.azure.compute import AKS, ACI
from diagrams.azure.identity import ManagedIdentity
from diagrams.generic.os import Ubuntu
from diagrams.programming.framework import Flask, Django
from diagrams.aws.ml import PREDICT

d = Diagram("PolicyGuru Insurance Chatbot", show=True)

with d.subgraph("label=Frontend / UI", style="dashed") as frontend:
    with Component("Chainlit App") as chainlit:
        chainlit
    with Component("app/app.py") as app:
        app

with d.subgraph("label=Data Ingestion", style="dashed") as ingestion:
    with Component("data_preloader/main.py") as preloader:
        preloader
    with Component("data_preloader/document_utils.py") as doc_utils:
        doc_utils
    with Component("data_preloader/health_check.py") as health_check:
        health_check

with d.subgraph("label=Core Application Layer", style="dashed") as core:
    with Component("app/agent_utils.py") as agent_utils:
        agent_utils
    with Component("app/config.py") as config:
        config
    with Component("app/data_utils.py") as data_utils:
        data_utils
    with Component("app/text_templates.py") as text_templates:
        text_templates

with d.subgraph("label=Data Layer", style="dashed") as data_layer:
    with Component("Qdrant (Vector DB)") as qdrant:
        qdrant
    with Component("S3 (Document Storage)") as s3:
        s3
    with Component("EFS (File Storage)") as efs:
        efs

with d.subgraph("label=AI / Agent Layer", style="dashed") as ai_layer:
    with Component("ChatOpenAI (LLM)") as llm:
        llm
    with Component("AgentOutputParser") as out_parser:
        out_parser
    with Component("CustomPromptTemplate") as prompt_template:
        prompt_template

with d.subgraph("label=Infrastructure / Cloud", style="dashed") as infra:
    with Component("VPC") as vpc:
        vpc
    with Component("ALB") as alb:
        alb
    with Component("EKS") as eks:
        eks
    with Component("ECS") as ecs:
        ecs
    with Component("RDS") as rds:
        rds
    with Component("DynamoDB") as dynamodb:
        dynamodb
    with Component("Aurora") as aurora:
        aurora
    with Component("ElastiCache") as elasticache:
        elasticache

with d.subgraph("label=Monitoring & Observability", style="dashed") as monitoring:
    with Component("CloudWatch") as cloudwatch:
        cloudwatch
    with Component("XRay") as xray:
        xray
    with Component("CloudWatchAlarms") as cw_alarms:
        cw_alarms
    with Component("CloudTrail") as cloudtrail:
        cloudtrail

with d.subgraph("label=Security & Identity", style="dashed") as security:
    with Component("IAM") as iam:
        iam
    with Component("WAF") as waf:
        waf
    with Component("ManagedIdentity") as managed_identity:
        managed_identity

with d.subgraph("label=Communication", style="dashed") as comm:
    with Component("SNS") as sns:
        sns
    with Component("SQS") as sqs:
        sqs
    with Component("EventBridge") as event_bridge:
        event_bridge

with d.subgraph("label=Performance & Efficiency", style="dashed") as perf:
    with Component("Redis (Caching)") as redis:
        redis
    with Component("Elasticsearch") as es:
        es
    with Component("S3 Glacier (Archive)") as s3_glacier:
        s3_glacier

d.edge(chainlit, app)
d.edge(preloader, app)
d.edge(agent_utils, app)
d.edge(config, app)
d.edge(data_utils, app)
d.edge(text_templates, app)
d.edge(app, qdrant)
d.edge(app, llm)
d.edge(app, out_parser)
d.edge(app, prompt_template)
d.edge(llm, out_parser)
d.edge(out_parser, app)
d.edge(prompt_template, app)
d.edge(qdrant, app)
d.edge(s3, app)
d.edge(efs, app)
d.edge(redis, app)
d.edge(es, app)
d.edge(s3_glacier, app)
d.edge(iam, app)
d.edge(waf, app)
d.edge(managed_identity, app)
d.edge(cloudwatch, app)
d.edge(xray, app)
d.edge(cw_alarms, app)
d.edge(cloudtrail, app)
d.edge(sns, app)
d.edge(sqs, app)
d.edge(event_bridge, app)
d.edge(ecs, app)
d.edge(eks, app)
d.edge(alb, app)
d.edge(vpc, app)
d.edge(aurora, app)
d.edge(dynamodb, app)
d.edge(elasticache, app)
d.edge(chainlit, app)
d.edge(app, s3)
d.edge(app, s3_glacier)
d.edge(app, redis)
d.edge(app, es)

d.render()