from diagrams import Cloud, Diagram, Container, Server, Database, Network, Process, User, Note
from diagrams.aws.general import Client
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.flowchart import Decision, InputOutput
from diagrams.aws.network import ALB
from diagrams.onprem.database import Qdrant
from diagrams.programming.flowchart import Loop
from diagrams.aws.database import DynamoDB
from diagrams.programming.flowchart import StartEnd
from diagrams.aws.storage import S3

diagram = Diagram("Policy Guru Chatbot Architecture", show=False)

# Infrastructure Layer
diagram += Cloud("AWS Cloud")
diagram += S3("AWS S3 (Policy PDFs)")
diagram += Cloud("AWS Infrastructure")
diagram += DynamoDB("Qdrant (Vector DB)")
diagram += Cloudwatch("AWS CloudWatch (Health Checks)")

# Data Plane Service
diagram += Container("Data Plane Service (data_preloader)")
diagram += Python("data_preloader/main.py")
diagram += Server("PyPDF Parser")
diagram += Server("Text Preprocessor")
diagram += Loop("Regex Split (Policy #)")
diagram += Loop("Vector Embedding")
diagram += Server("Embedding Model")

# Vector Database Layer
diagram += Qdrant("Qdrant Vector DB")
diagram += Network("chunks Collection")
diagram += Network("summary Collection")

# Application Plane Service
diagram += Container("Application Plane Service (app)")
diagram += FastAPI("app.py / Main Orchestrator")
diagram += Server("agent_utils.py")
diagram += InputOutput("ChatBOT Class")
diagram += Process("ReAct Pattern")
diagram += Server("QA Tool")
diagram += Server("Web Search Tool")
diagram += Server("Greeting Tool")
diagram += Server("PDF Attachment Service")

# User Interface
diagram += Client("User")
diagram += Server("Chainlit Frontend")
diagram += Loop("Conversational History")
diagram += Loop("Inline PDF Attachment")
diagram += Loop("Feedback Loop")

# Connectivity
diagram += ALB("Application Load Balancer")
diagram += Network("Shared Volume (/docs)")
diagram += Network("S3 Download")
diagram += Network("Vector Query")
diagram += Network("External API")
diagram += Network("Inline File Transfer")

# Relationships
diagram += S3 -> Container("Data Plane Service" )
diagram += Container("Data Plane Service" ) -> Qdrant
diagram += Container("Application Plane Service" ) -> Qdrant
diagram += Client -> Server("Chainlit Frontend" )
diagram += Server("Chainlit Frontend" ) -> Container("Application Plane Service" )
diagram += Container("Application Plane Service" ) -> Cloud("OpenAI API" )
diagram += Container("Application Plane Service" ) -> Server("QA Tool" )
diagram += Container("Application Plane Service" ) -> Server("Web Search Tool" )
diagram += Container("Application Plane Service" ) -> Network("Shared Volume (/docs)" )