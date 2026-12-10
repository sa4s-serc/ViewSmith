```python
from diagrams.aws.compute import EC2, VM, VMSS, VMScaleSet, VPC, Subnet
from diagrams.aws.network import VNet, NSG, VPCFlowLogs, VPCPeering, VPCNetworkInterface, VPCTrafficMirroring, VPCPeering, LB, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, ELBApplicationLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.storage import StorageAccount, DataDisk, EBS, EFS, S3, BlobStorage
from diagrams.aws.identity import ManagedIdentity, RBAC
from diagrams.aws.security import KeyVault, SecurityHub, IAMRole, IAMUser, IAMGroup, IAMPermission
from diagrams.aws.monitoring import AzureMonitor, LogAnalytics, AzureDiagnostics
from diagrams.aws.ml import AzureML, CognitiveServices
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL, Oracle, MSSQL
from diagrams.aws.devops import DevOps, DevOpsPipeline, SourceRepositories, CodeBuild, CodeDeploy, CodePipeline
from diagrams.aws.management import ResourceGroup, ResourceGroups, ResourceGroups, ManagementConsole
from diagrams.aws.analytics import Redshift, EMR, Kinesis
from diagrams.aws.blockchain import ManagedBlockchain, BlockchainResource
from diagrams.aws.iot import IoTHub, IOT, IoTDevice, IoTDeviceGateway
from diagrams.aws.compute import ContainerApps, ContainerInstances, ContainerRegistries, KubernetesServices
from diagrams.aws.network import TrafficManager, CDN, FrontDoors, DNS
from diagrams.aws.network import PrivateEndpoint, PrivateSubnet, PrivateLink
from diagrams.aws.compute import AutoScaling, VMScaleSet
from diagrams.aws.security import WAF, Firewall, Shield, Sentinel
from diagrams.aws.monitoring import Prometheus, Grafana
from diagrams.aws.identity import ActiveDirectory, ManagedIdentities, IdentityGovernance
from diagrams.aws.ml import MachineLearning, SageMaker
from diagrams.aws.integration import LogicApps, LogicAppsCustomConnector
from diagrams.aws.storage import StorageAccounts, StorageAccount
from diagrams.aws.monitoring import AzureDiagnostics, DiagnosticExtension
from diagrams.aws.compute import VMCustomScriptExtension, DSCScript
from diagrams.aws.identity import RBAC
from diagrams.aws.network import NetworkSecurityGroups, NSG
from diagrams.aws.compute import VM, VMSS, VMScaleSet
from diagrams.aws.storage import BlobStorage
from diagrams.aws.monitoring import AzureMonitor
from diagrams.aws.identity import ManagedIdentity
from diagrams.aws.security import KeyVault
from diagrams.aws.compute import VMScaleSet, VM
from diagrams.aws.network import VNet, NSG, VPC
from diagrams.aws.storage import StorageAccount
from diagrams.aws.monitoring import LogAnalytics, AzureDiagnostics
from diagrams.aws.identity import RBAC
from diagrams.aws.ml import AzureML
from diagrams.aws.integration import ServiceBus, SNS, SQS, QueueService, Queue
from diagrams.aws.database import SQL, SQLServer, MySQL, MongoDB, CosmosDB, Aurora, RDS, PostgreSQL