from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances, EC2SpotInstance, EC2AutoScaling, EC2ContainerRegistry, EC2ContainerRegistryImage, EC2ContainerRegistryRegistry, EC2ElasticIpAddress, EC2ImageBuilder, EC2Rescue, EC2SpotInstance
from diagrams.aws.network import VPC, VPCSubnet, VPCNACL, VPCPeering, VPCFlowLogs, VPCPeering, VPC, VPC, VPCPeering, VPC, VPC, VPC, VPC, VPC, VPC, VPC, VPC, VPC, VPC, VPC, VPC
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3AccessPoints, S3Glacier, S3GlacierArchive, S3GlacierVault, S3ObjectLambdaAccessPoints, S3GlacierArchive, S3Object, S3GlacierVault
from diagrams.aws.integration import SNS, SQS, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource
from diagrams.aws.ml import SageMaker, SagemakerGroundTruth, SagemakerModel, SagemakerNotebook, SagemakerTrainingJob, SagemakerFeatureStore, SageMakerPipeline, SageMakerFeatureStore
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, IAMAccessAnalyzer, IAMPermissions, IAMRole, IAMUser, IAMUserPolicy, IAMGroup, IAMGroupPolicy, IAMRolePolicy, IAMRolePolicy, IAMUserPolicy, IAMPolicy
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudWatchMetric, CloudWatchEvent, CloudWatchContainerInsights, CloudWatchDashboard, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, KinesisDataAnalytics, KinesisDataAnalytics, KinesisDataAnalytics
from diagrams.aws.compute import Lambda, LambdaFunction, LambdaLayer, LambdaEvent, LambdaFunction
from diagrams.aws.network import ALB, ALBClassic, ALBNetwork, ALBApplicationLoadBalancer, ALBClassicLoadBalancer, ALBNetworkLoadBalancer, ALBApplicationLoadBalancer, ALBClassicLoadBalancer, ALBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerService, EC2ContainerServiceContainer, EC2ContainerServiceService, EC2ContainerService
from diagrams.aws.storage import EFS, EFSInfrequentaccessPrimaryBg, EFSStandardPrimaryBg, EFSFileSystemEFS, EFSFileSystemEFSFileSystem, EFSFileSystemEFS