from diagrams import Diagram, Component, Node, Edge
from diagrams.aws.business import A4B
from diagrams.aws.security import IAM
from diagrams.aws.compute import EC2, LambdaFunction
from diagrams.aws.network import VPC, VPCFlowLogs
from diagrams.aws.database import MSSQL, DynamoDB
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import AzureFunctions
from diagrams.azure.web import AppService
from diagrams.azure.database import SQL
from diagrams.programming.framework import Python
from diagrams.generic.os import Linux
from diagrams.onprem.queue import RabbitMQ
from diagrams.aws.migration import DataSync
from diagrams.aws.analytics import Kinesis
from diagrams.aws.management import CloudWatch
from diagrams.aws.storage import S3
from diagrams.aws.devtools import CLI
from diagrams.aws.ml import DeepLearning
from diagrams.business import BusinessApplications
from diagrams.programming.language import Python as Py

with Diagram("MAAV-1 Customer Bot Architecture", show=True, node_size=20, nodesep=0.5, ranksep=0.5):
    # Core Bot Logic
    bot_core = Component("bot.js", color="#1f77b4", fillcolor="#e8f0fe")
    bot_display = Component("botdisplay.js", color="#ff7f0e", fillcolor="#fff3e0")
    index = Component("index.js", color="#2ca02c", fillcolor="#e8f5e9")

    # Database
    sql_db = Component("SQL Server (Sequelize)", color="#d62728", fillcolor="#fce4ec")
    dynamo_db = Component("DynamoDB", color="#9467bd", fillcolor="#f3e5f5")

    # Infrastructure
    azure_functions = Component("Azure Functions", color="#8b008b", fillcolor="#f3e5f5")
    restify_server = Component("Restify (Dev)", color="#17a2b8", fillcolor="#e0f7fa")

    # External Services
    fuse_search = Component("Fuse.js", color="#20b2aa", fillcolor="#e0f7fa")
    email_parser = Component("Email Parser", color="#ff6b6b", fillcolor="#fce4ec")
    adaptive_cards = Component("Adaptive Cards", color="#ff9f43", fillcolor="#fff3e0")

    # State Management
    session = Component("Session State", color="#e67e22", fillcolor="#fdebd0")

    # Channels
    emulator = Component("Bot Framework Emulator", color="#3498db", fillcolor="#d6eaf8")
    webchat = Component("Azure Bot Service", color="#1abc9c", fillcolor="#d1f2eb")
    teams = Component("Microsoft Teams", color="#e74c3c", fillcolor="#fadbd8")

    # Auth & Security
    auth = Component("Auth / PIN", color="#c0392b", fillcolor="#fdedec")
    key_vault = Component("Key Vault", color="#7f8c8d", fillcolor="#eaecee")

    # Rendering Strategies
    strategy_adaptive = Component("Adaptive Cards Strategy", color="#2ecc71", fillcolor="#d5f5e3")
    strategy_markdown = Component("Markdown Strategy", color="#95a5a6", fillcolor="#eaecee")
    strategy_text = Component("Text Strategy", color="#bdc3c7", fillcolor="#f5f5f5")

    # Templates
    templates = Component("Templates", color="#16a085", fillcolor="#d4efdf")

    # Dependencies
    sequelize = Component("Sequelize ORM", color="#c0392b", fillcolor="#fadbd8")
    seriate = Component("Seriate Pool", color="#c0392b", fillcolor="#fadbd8")
    dotenv = Component("dotenv", color="#e67e22", fillcolor="#fdebd0")

    # Nodes
    # Architecture Components
    bot_core
    bot_display
    index
    sql_db
    dynamo_db
    azure_functions
    restify_server
    fuse_search
    email_parser
    adaptive_cards
    session
    emulator
    webchat
    teams
    auth
    key_vault
    strategy_adaptive
    strategy_markdown
    strategy_text
    templates

    # Database Nodes
    sql_db
    dynamo_db

    # Infrastructure Nodes
    azure_functions
    restify_server

    # External Services
    fuse_search
    email_parser
    adaptive_cards

    # State Management
    session

    # Channels
    emulator
    webchat
    teams

    # Auth & Security
    auth
    key_vault

    # Rendering Strategies
    strategy_adaptive
    strategy_markdown
    strategy_text

    # Templates
    templates

    # Dependencies
    sequelize
    seriate
    dotenv

    # Connectors
    # Bot core to database
    Edge(bot_core, sql_db, arrow="arrow")
    Edge(bot_core, dynamo_db, arrow="arrow")
    Edge(bot_core, fuse_search, arrow="arrow")
    Edge(bot_core, email_parser, arrow="arrow")
    Edge(bot_core, session, arrow="arrow")
    Edge(bot_core, auth, arrow="arrow")
    Edge(bot_core, key_vault, arrow="arrow")

    # Bot display to database
    Edge(bot_display, sql_db, arrow="arrow")
    Edge(bot_display, dynamo_db, arrow="arrow")

    # Bot display to adaptation
    Edge(bot_display, adaptive_cards, arrow="arrow")
    Edge(bot_display, strategy_adaptive, arrow="arrow")

    # Bot display to templates
    Edge(bot_display, templates, arrow="arrow")

    # Bot core to channels
    Edge(bot_core, emulator, arrow="arrow")
    Edge(bot_core, webchat, arrow="arrow")
    Edge(bot_core, teams, arrow="arrow")

    # Index to database
    Edge(index, sql_db, arrow="arrow")
    Edge(index, dynamo_db, arrow="arrow")

    # Index to Azure Functions
    Edge(index, azure_functions, arrow="arrow")

    # Azure Functions to database
    Edge(azure_functions, sql_db, arrow="arrow")
    Edge(azure_functions, dynamo_db, arrow="arrow")

    # Azure Functions to email
    Edge(azure_functions, email_parser, arrow="arrow")

    # Fuse.js to database
    Edge(fuse_search, sql_db, arrow="arrow")

    # Email parser to email
    Edge(email_parser, email_parser, arrow="arrow")

    # Session to database
    Edge(session, sql_db, arrow="arrow")

    # Auth to key vault
    Edge(auth, key_vault, arrow="arrow")

    # Adaptive cards to strategy
    Edge(adaptive_cards, strategy_adaptive, arrow="arrow")

    # Templates to strategy
    Edge(templates, strategy_adaptive, arrow="arrow")

    # Auth to auth
    Edge(auth, auth, arrow="arrow")

    # Key vault to key vault
    Edge(key_vault, key_vault, arrow="arrow")

    # RESTify to Azure Functions
    Edge(restify_server, azure_functions, arrow="arrow")

    # Azure Functions to environments
    Edge(azure_functions, azure_functions, arrow="arrow")

    # Bot core to strategy
    Edge(bot_core, strategy_adaptive, arrow="arrow")

    # Bot core to text strategy
    Edge(bot_core, strategy_text, arrow="arrow")

    # Bot core to markdown strategy
    Edge(bot_core, strategy_markdown, arrow="arrow")

    # Bot core to templates
    Edge(bot_core, templates, arrow="arrow")

    # State management to session
    Edge(session, session, arrow="arrow")

    # Channels to bot core
    Edge(emulator, bot_core, arrow="arrow")
    Edge(webchat, bot_core, arrow="arrow")
    Edge(teams, bot_core, arrow="arrow")

    # Database nodes
    Edge(sql_db, dynamo_db, arrow="arrow")
    Edge(sql_db, azure_functions, arrow="arrow")
    Edge(dynamo_db, azure_functions, arrow="arrow")

    # SNS and SQS for message bus
    sns = Component("SNS (Notification Bus)", color="#3498db", fillcolor="#d6eaf8")
    sqs = Component("SQS (Message Queue)", color="#3498db", fillcolor="#d6eaf8")
    Edge(azure_functions, sns, arrow="arrow")
    Edge(azure_functions, sqs, arrow="arrow")

    # SageMaker for ML
    sagemaker = Component("SageMaker", color="#27ae60", fillcolor="#d5f5e3")
    Edge(index, sagemaker, arrow="arrow")

    # Managed identities
    managed_id = Component("Managed Identities", color="#8e44ad", fillcolor="#f3e5f5")
    Edge(key_vault, managed_id, arrow="arrow")

    # CloudWatch
    cloudwatch = Component("CloudWatch", color="#7f8c8d", fillcolor="#eaecee")
    Edge(azure_functions, cloudwatch, arrow="arrow")

    # Kinesis
    kinesis = Component("Kinesis", color="#16a085", fillcolor="#d4efdf")
    Edge(azure_functions, kinesis, arrow="arrow")

    # CLI
    cli = Component("CLI", color="#95a5a6", fillcolor="#f5f5f5")
    Edge(index, cli, arrow="arrow")

    # Deep Learning
    deep_learning = Component("Deep Learning", color="#e74c3c", fillcolor="#fadbd8")
    Edge(index, deep_learning, arrow="arrow")

    # Business Applications
    business_apps = Component("Business Applications", color="#e67e22", fillcolor="#fdebd0")
    Edge(index, business_apps, arrow="arrow")

    # Data Sync
    data_sync = Component("Data Sync", color="#c0392b", fillcolor="#fce4ec")
    Edge(index, data_sync, arrow="arrow")

    # Data movement
    Edge(sql_db, data_sync, arrow="arrow")
    Edge(dynamo_db, data_sync, arrow="arrow")

    # End nodes
    # Channels
    Edge(emulator, emulator, arrow="arrow")
    Edge(webchat, webchat, arrow="arrow")
    Edge(teams, teams, arrow="arrow")

    # Database
    Edge(sql_db, sql_db, arrow="arrow")
    Edge(dynamo_db, dynamo_db, arrow="arrow")

    # Azure Functions
    Edge(azure_functions, azure_functions, arrow="arrow")

    # SNS
    Edge(sns, sns, arrow="arrow")

    # SQS
    Edge(sqs, sqs, arrow="arrow")

    # Adaptive Cards
    Edge(adaptive_cards, adaptive_cards, arrow="arrow")

    # Templates
    Edge(templates, templates, arrow="arrow")

    # State
    Edge(session, session, arrow="arrow")

    # Auth
    Edge(auth, auth, arrow="arrow")

    # Key Vault
    Edge(key_vault, key_vault, arrow="arrow")

    # RESTify
    Edge(restify_server, restify_server, arrow="arrow")

    # Fuse
    Edge(fuse_search, fuse_search, arrow="arrow")

    # Email Parser
    Edge(email_parser, email_parser, arrow="arrow")

    # CLI
    Edge(cli, cli, arrow="arrow")

    # Deep Learning
    Edge(deep_learning, deep_learning, arrow="arrow")

    # Business Applications
    Edge(business_apps, business_apps, arrow="arrow")

    # Data Sync
    Edge(data_sync, data_sync, arrow="arrow")

    # CloudWatch
    Edge(cloudwatch, cloudwatch, arrow="arrow")

    # Kinesis
    Edge(kinesis, kinesis, arrow="arrow")

    # Managed Identities
    Edge(managed_id, managed_id, arrow="arrow")