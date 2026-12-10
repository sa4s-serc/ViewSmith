```python
from diagrams import Diagram, Node, Group, Edge
from diagrams.aws.compute import EC2, ELB, ELBClassic, ELBNetwork, ELBApplicationLoadBalancer, AutoScaling, EC2AutoScaling, EC2Instance, EC2Instances, EC2SpotInstance, EC2ContainerRegistry, EC2ContainerRegistryImage, EC2ContainerRegistryRegistry, EC2ElasticIpAddress, EC2ImageBuilder, EC2Rescue, EC2Instance
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway, VPCElasticNetworkAdapter, VPCElasticNetworkInterface, VPCTrafficMirroring, Route53, Route53HostedZone, NATGateway, NATGatewayWhite, VPCPeering, VPCustomerGateway, VPCElasticNetworkAdapter, VPCElasticNetworkInterface
from diagrams.aws.security import IAM, SecurityHub, Shield, ShieldAdvanced, KMS, SecretsManager, IAMRole, IAMPolicy, IAMPolicyDocument
from diagrams.aws.storage import S3, S3AccessPoints, S3Glacier, S3GlacierArchive, S3GlacierVault, S3ObjectLambdaAccessPoints, S3Object
from diagrams.aws.migration import SMS, Snowball, Snowmobile, DATasync, DATasyncAgent
from diagrams.aws.ml import SageMaker, MachineLearning, Rekognition, Textract, Transcribe, Lex
from diagrams.aws.integration import SNS, SQS, MQ, EventBridge, Eventbridge, EventbridgeCustomEventBusResource, EventbridgeDefaultEventBusResource
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard, CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, KinesisDataFirehose
from diagrams.aws.compute import Lambda, LambdaFunction, ECS, EKS, ECR, ELBApplicationLoadBalancer
from diagrams.aws.database import DynamoDB, Aurora, RDS, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSOracleInstance, RDSPostgresqlInstance, RDSSqlServerInstance, RDSOnVmware
from diagrams.aws.network import Route53, Route53HostedZone, NATGateway, NATGatewayWhite, VPCPeering, VPCustomerGateway, VPCElasticNetworkAdapter, VPCElasticNetworkInterface
from diagrams.aws.security import CertificateManager, CertificateAuthority, SSL, SSLPadlock, IAMRole
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.devtools import CLI, DevTools
from diagrams.aws.management import SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.analytics import Redshift, RedshiftDenseComputeNode, RedshiftDenseStorageNode
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.management import Operations, Opsworks, OpsworksApps, OpsworksDeployments, OpsworksInstances, OpsworksLayers, OpsworksMonitoring, OpsworksPermissions, OpsworksResources, OpsworksStack
from diagrams.aws.management import Organizations, OrganizationsAccount, OrganizationsOrganizationalUnit, ManagementAndGovernance, ManagementConsole
from diagrams.aws.management import CloudFormation, CloudFormationStack, CloudFormationTemplate, CloudFormationChangeSet
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLog, CloudWatchEvent, CloudWatchMetric, CloudWatchDashboard
from diagrams.aws.management import CloudTrail, Config, IAMAccessAnalyzer, IAMPermissions, IAMPolicy, IAMRole
from diagrams.aws.management import SSM, SystemsManager, SystemsManagerAppConfig, SystemsManagerAutomation, SystemsManagerDocuments, SystemsManagerInventory, SystemsManagerMaintenanceWindows, SystemsManagerOpscenter, SystemsManagerParameterStore, SystemsManagerPatchManager, SystemsManagerRunCommand, SystemsManagerStateManager
from diagrams.aws.m