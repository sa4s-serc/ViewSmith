from diagrams import Cloud, Diagram, Server, Database, Container, Network, Process
from diagrams.aws.general import Client
from diagrams.aws.storage import S3
from diagrams.alibabacloud.storage import OSS
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.flowchart import Decision, InputOutput
from diagrams.aws.network import ALB
from diagrams.k8s.compute import Pod
from diagrams.onprem.database import MongoDB
from diagrams.programming.language import Bash
from diagrams.programming.flowchart import Loop
from diagrams.aws.management import Cloudwatch
from diagrams.elastic.elasticsearch import Elasticsearch

diagram = Diagram("Policy Guru Chatbot Architecture View", show=False)

# Infrastructure Layer
diagram += Cloud("AWS Cloud")
diagram += S3("AWS S3 (Policy PDFs)")
diagram += Cloud("AWS Infrastructure")
diagram += Cloudwatch("CloudWatch (Health Checks)")

# Data Plane Service
diagram += Container("Data Plane Service (data_preloader)")
diagram += Bash("data_preloader.py")
diagram += Server("PDF Parser (PyPDF)")
diagram += Server("Text Preprocessor")
diagram += Loop("Regex Split (Policy #)")
diagram += Loop("Vector Embedding")
diagram += OSS("Policy Documents (S3/OSS)")
diagram += Loop("Ingestion Pipeline")

# Vector Database Layer
diagram += MongoDB("Qdrant Vector DB")
diagram += Server("Dual-Collection Strategy")
diagram += Network("chunks Collection")
diagram += Network("summary Collection")

# Application Plane Service
diagram += Container("Application Plane Service (app)")
diagram += FastAPI("app.py / Main Orchestrator")
diagram += Server("agent_utils.py")
diagram += InputOutput("ChatBOT Class")
diagram += Process("ReAct Pattern")
diagram += Network("CustomFilterChain")
diagram += Decision("Tool Selection")
diagram += Cloud("OpenAI API (gpt-3.5-turbo-16k)")
diagram += Server("Embeddings (distiluse)")
diagram += Server("QA Tool")
diagram += Server("Web Search Tool")
diagram += Server("Greeting Tool")

# User Interface
diagram += Client("User")
diagram += Cloud("Chainlit Frontend")
diagram += Loop("Conversational History")
diagram += Loop("Inline PDF Attachment")
diagram += Loop("Feedback Loop")

# Connectivity
diagram += ALB("Application Load Balancer")
diagram += Network("Shared Volume (/docs)")
diagram += Network("S3 Download")
diagram += Loop("PDF Parsing")
diagram += Loop("Embedding")
diagram += Loop("Vector Ingestion")
diagram += Loop("Query")
diagram += Loop("ReAct Reasoning")
diagram += Loop("Tool Execution")
diagram += Loop("Source Tracing")

# Relationships
diagram += S3 -> Container("Data Plane Service" )
diagram += Container("Data Plane Service" ) -> MongoDB
diagram += Container("Application Plane Service" ) -> MongoDB
diagram += Client -> Cloud("Chainlit Frontend" )
diagram += Cloud("Chainlit Frontend" ) -> Container("Application Plane Service" )
diagram += Container("Application Plane Service" ) -> Cloud("OpenAI API" )
diagram += Container("Application Plane Service" ) -> Server("QA Tool" )
diagram += Container("Application Plane Service" ) -> Server("Web Search Tool" )
diagram += Container("Application Plane Service" ) -> Network("Shared Volume (/docs)" )