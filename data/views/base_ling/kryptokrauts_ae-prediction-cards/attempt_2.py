from diagrams import Diagram, Component, Node, Edge, Group
from diagrams.aws.business import A4B
from diagrams.aws.compute import EC2, ELB, Lambda, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway, VPRouter, VPCustomerGateway
from diagrams.aws.security import IAM, KMS
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.ml import Rekognition
from diagrams.programming.framework import React, TypeScript, Python
from diagrams.aws.ml import DeepLearningAmis, DeepLearningContainers
from diagrams.k8s.controlplane import K8S, KProxy
from diagrams.aws.blockchain import Blockchain
from diagrams.alibabacloud.compute import ECS, ECI
from diagrams.azure.compute import AKS, VM
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.aws.ml import AIHub
from diagrams.aws.ml import AIPlatform
from diagrams.aws.ml import AIPlatformDataLabelingService
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deeplens
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import Forecast
from diagrams.aws.ml import FraudDetector
from diagrams.aws.ml import MachineLearning
from diagrams.aws.ml import MachineLearningServiceWorkspaces
from diagrams.aws.ml import MachineLearningStudioWebServicePlans
from diagrams.aws.ml import MachineLearningStudioWebServices
from diagrams.aws.ml import MachineLearningStudioWorkspaces
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import TrainingJob
from diagrams.aws.ml import InferenceAPI
from diagrams.aws.ml import TextToSpeech
from diagrams.aws.ml import Textract
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import RekognitionImage
from diagrams.aws.ml import RekognitionVideo
from diagrams.aws.ml import SpeechToText
from diagrams.aws.ml import VideoIntelligenceAPI
from diagrams.aws.ml import VisionAPI
from diagrams.aws.ml import NLP
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import AIHub
from diagrams.aws.ml import AIPlatform
from diagrams.aws.ml import AIPlatformDataLabelingService
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deeplens
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import Forecast
from diagrams.aws.ml import FraudDetector
from diagrams.aws.ml import MachineLearning
from diagrams.aws.ml import MachineLearningServiceWorkspaces
from diagrams.aws.ml import MachineLearningStudioWebServicePlans
from diagrams.aws.ml import MachineLearningStudioWebServices
from diagrams.aws.ml import MachineLearningStudioWorkspaces
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import TrainingJob
from diagrams.aws.ml import InferenceAPI
from diagrams.aws.ml import TextToSpeech
from diagrams.aws.ml import Textract
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import RekognitionImage
from diagrams.aws.ml import RekognitionVideo
from diagrams.aws.ml import SpeechToText
from diagrams.aws.ml import VideoIntelligenceAPI
from diagrams.aws.ml import VisionAPI
from diagrams.aws.ml import NLP
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import AIHub
from diagrams.aws.ml import AIPlatform
from diagrams.aws.ml import AIPlatformDataLabelingService
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deeplens
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import Forecast
from diagrams.aws.ml import FraudDetector
from diagrams.aws.ml import MachineLearning
from diagrams.aws.ml import MachineLearningServiceWorkspaces
from diagrams.aws.ml import MachineLearningStudioWebServicePlans
from diagrams.aws.ml import MachineLearningStudioWebServices
from diagrams.aws.ml import MachineLearningStudioWorkspaces
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import TrainingJob
from diagrams.aws.ml import InferenceAPI
from diagrams.aws.ml import TextToSpeech
from diagrams.aws.ml import Textract
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import RekognitionImage
from diagrams.aws.ml import RekognitionVideo
from diagrams.aws.ml import SpeechToText
from diagrams.aws.ml import VideoIntelligenceAPI
from diagrams.aws.ml import VisionAPI
from diagrams.aws.ml import NLP
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import AIHub
from diagrams.aws.ml import AIPlatform
from diagrams.aws.ml import AIPlatformDataLabelingService
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deeplens
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import Forecast
from diagrams.aws.ml import FraudDetector
from diagrams.aws.ml import MachineLearning
from diagrams.aws.ml import MachineLearningServiceWorkspaces
from diagrams.aws.ml import MachineLearningStudioWebServicePlans
from diagrams.aws.ml import MachineLearningStudioWebServices
from diagrams.aws.ml import MachineLearningStudioWorkspaces
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import TrainingJob
from diagrams.aws.ml import InferenceAPI
from diagrams.aws.ml import TextToSpeech
from diagrams.aws.ml import Textract
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import RekognitionImage
from diagrams.aws.ml import RekognitionVideo
from diagrams.aws.ml import SpeechToText
from diagrams.aws.ml import VideoIntelligenceAPI
from diagrams.aws.ml import VisionAPI
from diagrams.aws.ml import NLP
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import AIHub
from diagrams.aws.ml import AIPlatform
from diagrams.aws.ml import AIPlatformDataLabelingService
from diagrams.aws.ml import AutoML
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deeplens
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import Forecast
from diagrams.aws.ml import FraudDetector
from diagrams.aws.ml import MachineLearning
from diagrams.aws.ml import MachineLearningServiceWorkspaces
from diagrams.aws.ml import MachineLearningStudioWebServicePlans
from diagrams.aws.ml import MachineLearningStudioWebServices
from diagrams.aws.ml import MachineLearningStudioWorkspaces

d = Diagram("prediction-cards-architecture", show=False)

# Smart Contract Layer
contract = Component("contract", "PredictionCards Smart Contract (Sophia)", show=False)
contract.add(Node("PredictionCardsInterface", show=False))
contract.add(Node("rent_nft", show=False))
contract.add(Node("process_oracle_response", show=False))
contract.add(Node("claim", show=False))
contract.add(Node("state_record", show=False))

# Oracle Service Layer
oracle = Component("oracle", "Oracle Service Layer (Java)", show=False)
oracle.add(Node("OracleRegisterTransactionModel", show=False))
oracle.add(Node("OracleQueryTransactionModel", show=False))
oracle.add(Node("OracleRespondTransactionModel", show=False))
oracle.add(Node("OracleQueryResult", show=False))
oracle.add(Node("PredictionOracle", show=False))
oracle.add(Node("checkOracleExpired", show=False))
oracle.add(Node("ChainInteraction", show=False))

# Process Prediction Service Layer
process = Component("process", "Process Prediction Service Layer (Spring Boot)", show=False)
process.add(Node("ProcessPrediction", show=False))
process.add(Node("ServiceConfig", show=False))
process.add(Node("ChainInteraction", show=False))
process.add(Node("askOracle", show=False))
process.add(Node("processOracleResponse", show=False))
process.add(Node("extendName", show=False))

# Frontend Layer
frontend = Component("frontend", "Frontend Layer (React + TypeScript)", show=False)
frontend.add(Node("App.tsx", show=False))
frontend.add(Node("WalletClient.ts", show=False))
frontend.add(Node("PredictionCards.api.ts", show=False))
frontend.add(Node("state.ts", show=False))

# External Services
external = Component("external", "External Services", show=False)
external.add(Node("Coingecko API", show=False))
external.add(Node("AENS Name Service", show=False))
external.add(Node("Blockchain Network", show=False))

# Connect components with edges
d.add_edge(contract, oracle, "function_calls")
d.add_edge(oracle, process, "function_calls")
d.add_edge(process, frontend, "function_calls")
d.add_edge(contract, external, "data_flow")
d.add_edge(oracle, external, "data_flow")
d.add_edge(process, external, "data_flow")
d.add_edge(frontend, external, "data_flow")

# Add metadata
d.attr(label="PredictionCards Architecture", labelloc="t", fontsize="20", fontcolor="#333333")
d.attr(rankdir="TB", bgcolor="#FFFFFF")

# Add legend
with d.subgraph(name="cluster_legend") as legend:
    legend.attr(label="Legend", style="dashed", fontsize="12", fontcolor="#555555")
    legend.add(Node("Service", "Services", style="rounded", fillcolor="#E3F2FD"))
    legend.add(Node("API", "APIs & Integrations", style="rounded", fillcolor="#FFF3E0"))
    legend.add(Node("DB", "Databases", style="rounded", fillcolor="#E8F5E9"))
    legend.add(Node("Contract", "Smart Contracts", style="rounded", fillcolor="#FCE4EC"))
    legend.add(Node("Frontend", "Frontend", style="rounded", fillcolor="#E8EAF6"))

# Add annotations
with d.subgraph(name="cluster_notes") as notes:
    notes.attr(label="Architecture Notes", style="dotted", fontsize="10", fontcolor="#888888")
    notes.add(Node("Service Configuration Pattern", "Spring @Component + @Value", style="filled", fillcolor="#FFF9C4", fontsize="9"))
    notes.add(Node("Scheduled Task Pattern", "@Scheduled annotations", style="filled", fillcolor="#FFF9C4", fontsize="9"))
    notes.add(Node("Repository Pattern", "ChainInteraction map", style="filled", fillcolor="#FFF9C4", fontsize="9"))
    notes.add(Node("Contract-Abstraction", "ChainInteraction abstracts calls", style="filled", fillcolor="#FFF9C4", fontsize="9"))
    notes.add(Node("State Management", "In-memory state for oracle queries", style="filled", fillcolor="#FFF9C4", fontsize="9"))
    notes.add(Node("Dynamic Resolution", "AENS name points to contract", style="filled", fillcolor="#FFF9C4", fontsize="9"))

# Add constraints
d.attr(deps="functional_suitability: fault-tolerance, scalability, security")
d.attr(scalability="horizontal scaling for oracle queries and process services")
d.attr(fault_tolerance="retry logic in ChainInteraction, idempotent contract functions")
d.attr(security="smart contract access control, encrypted communication, identity verification")
d.attr(scala="high throughput via scheduled polling and batch processing")
d.attr(performance="low latency for oracle responses and state management")

d.render("prediction_cards_architecture", view="dot")