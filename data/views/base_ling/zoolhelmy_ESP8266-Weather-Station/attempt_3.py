from diagrams import Diagram, Component, Node, Edge
from diagrams.aws.compute import EC2, ELB, EKS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.ml import DLT, MachineLearning, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.integration import MQ, SNS, SQS, CloudWatch, CloudWatchAlarm
from diagrams.aws.management import CloudWatchAlarm, CloudWatch, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule
from diagrams.aws.storage import S3
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.onprem.queue import MQTT
from diagrams.programming.framework import Flask
from diagrams.aws.ml import Forecaster
from diagrams.aws.ml import Sensor
from diagrams.aws.compute import EC2
from diagrams.aws.network import ELB
from diagrams.aws.ml import MachineLearning
from diagrams.aws.compute import EKS, ECS, EC2, Lambda
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import DLT, MachineLearning, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3
from diagrams.aws.compute import EC2, ELB, EKS, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.ml import MachineLearning, DLT, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer, Polly, Personalize, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SageMaker
from diagrams.aws.ml import AutoML, Predictions, Textract, Rekognition, RekognitionVideo, RekognitionImage
from diagrams.aws.integration import MQ, SNS, SQS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.storage import S3