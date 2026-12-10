from diagrams import Diagram, Node, Edge
from diagrams.aws.business import AlexaForBusiness
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.database import DynamoDB, RDS, MongoDB
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, VPCTrafficMirroring, VPCNACLElement
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.gcp.compute import GKE
from diagrams.azure.compute import AzureCompute
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux, Ubuntu
from diagrams.programming.framework import Django, Flask
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.ml import SageMaker
from diagrams.aws.management import CloudWatch, KMS, IAM
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.devtools import CLI
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.business import BusinessApplications
from diagrams.aws.ml import DeepLearningAmis
from diagrams.onprem.database import MongoDB as OnPremMongoDB
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.ci import Jenkins, GitLabCI
from diagrams.onprem.network import Nginx, Traefik, Istio
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.ml import SageMaker
from diagrams.aws.management import CloudWatch, IAM, KMS
from diagrams.aws.compute import EC2, EKS, ELB
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCNACLElement
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.devtools import CLI
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.business import BusinessApplications
from diagrams.aws.ml import DeepLearningAmis
from diagrams.onprem.database import MongoDB as OnPremMongoDB
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.ci import Jenkins, GitLabCI
from diagrams.onprem.network import Nginx, Traefik, Istio
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.ml import SageMaker
from diagrams.aws.management import CloudWatch, IAM, KMS
from diagrams.aws.compute import EC2, EKS, ELB
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCNACLElement
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.devtools import CLI
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.business import BusinessApplications
from diagrams.aws.ml import DeepLearningAmis

# Define the architecture diagram
with Diagram("CompassUTD Architecture", show=False, nodes=[]):
    # Core Inference Layer
    inference = Node("Inference Engine", categories=["inference"], color="#1f77b4")
    agent = Node("LangChain Agent", categories=["agent"], color="#ff7f0e")
    filter_chain = Node("Filter Chain", categories=["filter"], color="#2ca02c")
    result_chain = Node("Result Chain (ChatVertexAI)", categories=["result"], color="#d62728")
    inference_tool = Node("Tool Selection", categories=["tools"], color="#9467bd")

    # Tool Implementations
    search_tool = Node("Search Tools", categories=["tools"], color="#8c564b")
    professor_tool = Node("Professor Ratings", categories=["tools"], color="#e377c2")
    web_scrape = Node("Web Scraping", categories=["tools"], color="#7f7f7f")
    knowledge_base = Node("Knowledge Base", categories=["tools"], color="#bcbd22")

    # API Layer
    api_server = Node("FastAPI Server", categories=["api"], color="#17becf")
    mongo_db = Node("MongoDB (Chat History)", categories=["db"], color="#1f77b4")
    memory = Node("Memory (Buffer/ReadOnly)", categories=["memory"], color="#ff7f0e")

    # Training & Notebook
    training = Node("Training & Notebook", categories=["training"], color="#d62728")

    # Client Utility
    local_test = Node("Local Test Utility", categories=["client"], color="#2ca02c")

    # Architectural Insights
    react_framework = Node("ReAct Framework", categories=["architecture"], color="#17becf")
    tool_based = Node("Tool-Based Retrieval", categories=["architecture"], color="#9467bd")
    context_management = Node("Context Management", categories=["architecture"], color="#8c564b")
    dual_llm = Node("Dual LLM Architecture", categories=["architecture"], color="#e377c2")
    caching = Node("Caching & Memoization", categories=["architecture"], color="#2ca02c")
    prompt_injection = Node("Prompt Injection Prevention", categories=["architecture"], color="#d62728")
    modularity = Node("Modular Design", categories=["architecture"], color="#17becf")
    env_config = Node("Environment-Driven Config", categories=["architecture"], color="#ff7f0e")

    # Notable Design Decisions
    vector_store = Node("No Vector Stores", categories=["design"], color="#1f77b4")
    async_design = Node("Async Design", categories=["design"], color="#2ca02c")
    type_hints = Node("Type Hints & Docstrings", categories=["design"], color="#d62728")
    error_handling = Node("Error Handling", categories=["design"], color="#8c564b")

    # Client
    client = Node("Client", categories=["client"], color="#1f77b4")

    # Edges: Core Inference Layer
    Edge(filter_chain, inference, style="dashed")
    Edge(agent, filter_chain, style="dashed")
    Edge(result_chain, agent, style="dashed")
    Edge(inference_tool, agent, style="dashed")
    Edge(agent, result_chain, style="dashed")

    # Tool Implementations
    Edge(search_tool, inference_tool, style="dashed")
    Edge(professor_tool, inference_tool, style="dashed")
    Edge(web_scrape, inference_tool, style="dashed")
    Edge(knowledge_base, inference_tool, style="dashed")

    # API Layer
    Edge(mongo_db, api_server, label="chat history")
    Edge(memory, api_server, label="session management")
    Edge(api_server, mongo_db, label="POST /inference")
    Edge(api_server, memory, label="GET /get_messages")

    # Training & Notebook
    Edge(training, inference, label="demonstrates ReAct")

    # Client Utility
    Edge(local_test, api_server, label="sends test POST")

    # Architectural Insights
    Edge(react_framework, agent, label="uses ReAct")
    Edge(tool_based, inference_tool, label="tool selection")
    Edge(context_management, mongo_db, label="MongoDB stores")
    Edge(dual_llm, filter_chain, label="filter LLM")
    Edge(dual_llm, agent, label="agent LLM")
    Edge(dual_llm, result_chain, label="chat LLM")
    Edge(caching, memory, label="history")
    Edge(prompt_injection, filter_chain, label="pre-screen")
    Edge(modularity, tool_based, label="layers")
    Edge(env_config, api_server, label="env vars")

    # Notable Design Decisions
    Edge(vector_store, caching, label="uses")
    Edge(async_design, tool_based, label="async")
    Edge(type_hints, agent, label="types")
    Edge(error_handling, result_chain, label="errors")

    # Client
    Edge(client, api_server, label="calls")

    # Additional connections for tools
    Edge(search_tool, api_server, style="dashed")
    Edge(professor_tool, api_server, style="dashed")
    Edge(web_scrape, api_server, style="dashed")
    Edge(knowledge_base, api_server, style="dashed")

    # Additional connections for training
    Edge(training, local_test, style="dashed")
    Edge(training, api_server, style="dashed")

    # Additional connections for API
    Edge(api_server, local_test, label="test endpoint")