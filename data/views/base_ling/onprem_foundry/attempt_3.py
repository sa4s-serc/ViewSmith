```python
from diagrams import Diagram, Node, Edge
from diagrams.generic.os import Linux
from diagrams.aws.compute import EC2, ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.compute import ECS, ECR, ELB, EC2ContainerRegistry, EC2Instance, EC2SpotInstance, EC2AutoScaling, EC2ImageBuilder, EC2Rescue
from diagrams.aws.network import VPC, VPCPeer, VPCFlowLogs
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.onprem.queue import RabbitMQ
from diagrams.k8s.controlplane import K8S
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import RDS
from diagrams.aws.ml import AIFeatureStore
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer