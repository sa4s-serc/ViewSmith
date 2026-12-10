
```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, EKS, ELB, Lambda
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, NATGateway, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, CertificateManager, WAF
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.integration import SNS, SQS, API, EventBridge
from diagrams.aws.management import CloudWatch, CloudTrail, IAMRole, CloudWatchAlarm
from diagrams.aws.mobile import Mobile
from diagrams.k8s.controlplane import K8S, K8SKubernetes, K8SJob, K8SDeployment, K8SService
from diagrams.programming.framework import Kotlin
from diagrams.azure.compute import AzureVM, AKS, AzureFunction
from diagrams.azure.database import CosmosDB
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.azure.ml import AzureOpenAI
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.gcp.compute import GKE
from diagrams.oci.database import Oracle
from diagrams.aws.storage import EBS, S3Bucket
from diagrams.aws.ml import Textract
from diagrams.aws.management import ParameterStore, SecretsManager
from diagrams.aws.network import VPC
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import Textract
from diagrams.aws.compute import EC2, ECS
from diagrams.aws.ml import SageMaker, CodeBuild
from diagrams.aws.network import VPC
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.compute import EC2, EKS, ELB, Lambda
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, NATGateway
from diagrams.aws.security import IAM, KMS, SecretsManager, CertificateManager, WAF
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.integration import SNS, SQS, API, EventBridge
from diagrams.aws.management import CloudWatch, CloudTrail, IAMRole, CloudWatchAlarm
from diagrams.aws.mobile import Mobile
from diagrams.k8s.controlplane import K8S, K8SKubernetes, K8SJob, K8SDeployment, K8SService
from diagrams.programming.framework import Kotlin
from diagrams.azure.compute import AzureVM, AKS, AzureFunction
from diagrams.azure.database import CosmosDB
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.azure.ml import AzureOpenAI
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.gcp.compute import GKE
from diagrams.oci.database import Oracle
from diagrams.aws.storage import EBS, S3Bucket
from diagrams.aws.ml import Textract
from diagrams.aws.management import ParameterStore, SecretsManager
from diagrams.aws.network import VPC
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.compute import EC2, ECS
from diagrams.aws.ml import SageMaker, CodeBuild
from diagrams.aws.network import VPC
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.compute import EC2, EKS, ELB, Lambda
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, NATGateway
from diagrams.aws.security import IAM, KMS, SecretsManager, CertificateManager, WAF
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.integration import SNS, SQS, API, EventBridge
from diagrams.aws.management import CloudWatch, CloudTrail, IAMRole, CloudWatchAlarm
from diagrams.aws.mobile import Mobile
from diagrams.k8s.controlplane import K8S, K8SKubernetes, K8SJob, K8SDeployment, K8SService
from diagrams.programming.framework import Kotlin
from diagrams.azure.compute import AzureVM, AKS, AzureFunction
from diagrams.azure.database import CosmosDB
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.azure.ml import AzureOpenAI
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.gcp.compute import GKE
from diagrams.oci.database import Oracle
from diagrams.aws.storage import EBS, S3Bucket
from diagrams.aws.ml import Textract
from diagrams.aws.management import ParameterStore, SecretsManager
from diagrams.aws.network import VPC
from diagrams.aws.ml import Rekognition
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.compute import EC2, ECS
from diagrams.aws.ml import SageMaker, CodeBuild

# Define the diagram
with Diagram('Note-Taking App Architecture', show=False):
    # Application Layer
    app = Node('App', shape='rectangle', fillcolor='#E3F2FD', highlight=True)
    compose_activity = Node('Compose Activity', shape='component', fillcolor='#BBDEFB')
    navigation = Node('Navigation', shape='component', fillcolor='#90CAF9')
    bottom_sheets = Node('Bottom Sheets', shape='component', fillcolor='#64B5F6')
    
    # MVI Layer
    mvi = Node('MVI (Orbit MVI)', shape='component', fillcolor='#42A5F5', highlight=True)
    view_models = Node('ViewModels', shape='component', fillcolor='#1E88E5')
    container = Node('Container<State, SideEffect>', shape='component', fillcolor='#0D47A1')
    intent = Node('Intent', shape='component', fillcolor='#1565C0')
    state = Node('State', shape='component', fillcolor='#1976D2')
    side_effect = Node('SideEffect', shape='component', fillcolor='#1976D2')
    
    # Repository Layer
    repository = Node('Repository', shape='component', fillcolor='#00ACC1', highlight=True)
    memo_repository = Node('MemoRepository', shape='component', fillcolor='#0097A7')
    notebook_repository = Node('NotebookRepository', shape='component', fillcolor='#0097A7')
    memo_repo = Node('Memo Repository', shape='component', fillcolor='#00838F')
    notebook_repo = Node('Notebook Repository', shape='component', fillcolor='#00838F')
    
    # Domain Layer (Use Cases)
    domain = Node('Domain (Use Cases)', shape='component', fillcolor='#00838F', highlight=True)
    use_cases = Node('CRUD Use Cases', shape='component', fillcolor='#00695C')
    create_memo = Node('Create Memo', shape='component', fillcolor='#004D40')
    read_memo = Node('Read Memo', shape='component', fillcolor='#004D40')
    update_memo = Node('Update Memo', shape='component', fillcolor='#004D40')
    delete_memo = Node('Delete Memo', shape='component', fillcolor='#004D40')
    create_notebook = Node('Create Notebook', shape='component', fillcolor='#004D40')
    read_notebook = Node('Read Notebook', shape='component', fillcolor='#004D40')
    update_notebook = Node('Update Notebook', shape='component', fillcolor='#004D40')
    delete_notebook = Node('Delete Notebook', shape='component', fillcolor='#004D40')
    
    # Data Layer (Room Database)
    data_layer = Node('Data Layer (Room DB)', shape='component', fillcolor='#546E7A', highlight=True)
    app_database = Node('AppDatabase', shape='component', fillcolor='#37474F')
    memo_dao = Node('MemoDao', shape='component', fillcolor='#37474F')
    notebook_dao = Node('NotebookDao', shape='component', fillcolor='#37474F')
    memo_room = Node('Room Database', shape='component', fillcolor='#37474F')
    notebook_room = Node('Room Database', shape='component', fillcolor='#37474F')
    memo_data = Node('Memo Data', shape='component', fillcolor='#263238')
    notebook_data = Node('Notebook Data', shape='component', fillcolor='#263238')
    
    # UI Layer
    ui_layer = Node('UI Layer (Jetpack Compose)', shape='component', fillcolor='#FFCA28', highlight=True)
    main_activity = Node('MainActivity', shape='component', fillcolor='#FFB300')
    memo_editor = Node('Memo Editor', shape='component', fillcolor='#FFA000')
    notebook_editor = Node('Notebook Editor', shape='component', fillcolor='#FFA000')
    list_views = Node('List Views', shape='component', fillcolor='#FF8F00')
    text_editor = Node('Text Editor', shape='component', fillcolor='#FF6F00')
    top_bar = Node('Top Bar', shape='component', fillcolor='#FF6F00')
    drawer = Node('Drawer', shape='component', fillcolor='#FF6F00')
    cards = Node('Cards', shape='component', fillcolor='#FF6F00')
    
    # Third-party Services
    third_party = Node('Third-Party Services', shape='component', fillcolor='#78909C', highlight=True)
    koin_di = Node('Koin DI', shape='component', fillcolor='#90CAF9')
    dagger_di = Node('Dagger/Koin', shape='component', fillcolor='#90CAF9')
    navigation_compose = Node('Navigation Compose', shape='component', fillcolor='#90CAF9')
    material3 = Node('Material3', shape='component', fillcolor='#90CAF9')
    ktlint = Node('ktlint', shape='component', fillcolor='#90CAF9')
    lint = Node('Android Lint', shape='component', fillcolor='#90CAF9')
    danger = Node('Danger', shape='component', fillcolor='#90CAF9')
    
    # Network Layer
    network = Node('Network Layer', shape='component', fillcolor='#78909C', highlight=True)
    rest_api = Node('REST API', shape='component', fillcolor='#546E7A')
    graphql = Node('GraphQL', shape='component', fillcolor='#546E7A')
    websocket = Node('WebSocket', shape='component', fillcolor='#546E7A')
    
    # Infrastructure
    infra = Node('Infrastructure', shape='component', fillcolor='#78909C', highlight=True)
    aws = Node('AWS', shape='component', fillcolor='#1565C0')
    azure = Node('Azure', shape='component', fillcolor='#1565C0')
    gcp = Node('GCP', shape='component', fillcolor='#1565C0')
    onprem = Node('On-Premise', shape='component', fillcolor='#1565C0')
    
    # Database instances
    database = Node('Database', shape='component', fillcolor='#546E7A', highlight=True)
    mysql = Node('MySQL', shape='component', fillcolor='#37474F')
    postgres = Node('PostgreSQL', shape='component', fillcolor='#37474F')
    mongo = Node('MongoDB', shape='component', fillcolor='#37474F')
    
    # Security Layer
    security = Node('Security Layer', shape='component', fillcolor='#FF6F00', highlight=True)
    auth = Node('Authentication', shape='component', fillcolor='#FFA000')
    authorization = Node('Authorization', shape='component', fillcolor='#FFA000')
    encryption = Node('Encryption', shape='component', fillcolor='#FFA000')
    
    # Layout and Components
    layout = Node('Layout Components', shape='component', fillcolor='#FFCDD2', highlight=True)
    card = Node('Card', shape='component', fillcolor='#EF5350')
    button = Node('Button', shape='component', fillcolor='#EF5350')
    text_field = Node('Text Field', shape='component', fillcolor='#EF5350')
    list_item = Node('List Item', shape='component', fillcolor='#EF5350')
    checkbox = Node('Checkbox', shape='component', fillcolor='#EF5350')
    switch = Node('Switch', shape='component', fillcolor='#EF5350')
    
    # ViewModel details
    memo_vh = Node('MemoViewModel', shape='component', fillcolor='#42A5F5')
    notebook_vh = Node('NotebookViewModel', shape='component', fillcolor='#42A5F5')
    memo_bottom_sheet = Node('Memo Bottom Sheet', shape='component', fillcolor='#42A5F5')
    notebook_bottom_sheet = Node('Notebook Bottom Sheet', shape='component', fillcolor='#42A5F5')
    delete_memo_vh = Node('DeleteMemoViewModel', shape='component', fillcolor='#42A5F5')
    delete_notebook_vh = Node('DeleteNotebookViewModel', shape='component', fillcolor='#42A5F5')
    
    # Relationships and connections
    # Application layer to MVI
    Edge(app, mvi, label='uses')
    Edge(compose_activity, mvi, label='implements')
    Edge(navigation, mvi, label='uses')
    Edge(bottom_sheets, mvi, label='uses')
    
    # MVI to ViewModels
    Edge(mvi, view_models, label='contains')
    Edge(view_models, container, label='manages')
    Edge(container, intent, label='processes')
    Edge(intent, state, label='triggers')
    Edge(state, side_effect, label='emits')
    
    # Repository to Data Layer
    Edge(repository, memo_repository, label='reads', style='dashed')
    Edge(repository, notebook_repository, label='reads', style='dashed')
    Edge(memo_repository, memo_room, label='persists', style='dashed')
    Edge(notebook_repository, notebook_room, label='persists', style='dashed')
    Edge(memo_repository, memo_dao, label='accesses', style='dashed')
    Edge(notebook_repository, notebook_dao, label='accesses', style='dashed')
    
    # Use Cases to Repository
    Edge(use_cases, memo_repo, label='uses')
    Edge(use_cases, notebook_repo, label='uses')
    Edge(create_memo, memo_repo, label='calls')
    Edge(read_memo, memo_repo, label='calls')
    Edge(update_memo, memo_repo, label='calls')
    Edge(delete_memo, memo_repo, label='calls')
    Edge(create_notebook, notebook_repo, label='calls')
    Edge(read_notebook, notebook_repo, label='calls')
    Edge(update_notebook, notebook_repo, label='calls')
    Edge(delete_notebook, notebook_repo, label='calls')
    
    # Data Layer to Database
    Edge(memo_room, mysql, label='stores', style='dashed')
    Edge(notebook_room, postgres, label='stores', style='dashed')
    Edge(memo_data, mysql, label='reads', style='dashed')
    Edge(notebook_data, postgres, label='reads', style='dashed')
    Edge(memo_data, mongo, label='reads', style='dashed')
    Edge(notebook_data, mongo, label='reads', style='dashed')
    
    # UI Layer to MVI
    Edge(main_activity, mvi, label='renders', style='dashed')
    Edge(memo_editor, mvi, label='renders', style='dashed')
    Edge(notebook_editor, mvi, label='renders', style='dashed')
    Edge(list_views, mvi, label='renders', style='dashed')
    Edge(text_editor, mvi, label='renders', style='dashed')
    Edge(top_bar, mvi, label='renders', style='dashed')
    Edge(drawer, mvi, label='renders', style='dashed')
    Edge(cards, mvi, label='renders', style='dashed')
    
    # UI Layer to Third-party
    Edge(memo_editor, koin_di, label='uses')
    Edge(memo_editor, dagger_di, label='uses')
    Edge(memo_editor, navigation_compose, label='uses')
    Edge(memo_editor, material3, label='uses')
    Edge(memo_editor, ktlint, label='validates')
    Edge(memo_editor, lint, label='validates')
    Edge(memo_editor, danger, label='validates')
    Edge(list_views, koin_di, label='uses')
    Edge(list_views, dagger_di, label='uses')
    Edge(list_views, navigation_compose, label='uses')
    Edge(list_views, material3, label='uses')
    Edge(text_editor, koin_di, label='uses')
    Edge(text_editor, dagger_di, label='uses')
    Edge(text_editor, navigation_compose, label='uses')
    Edge(text_editor, material3,