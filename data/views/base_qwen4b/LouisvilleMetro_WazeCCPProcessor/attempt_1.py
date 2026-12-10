from diagrams import Cloud, CloudView
from diagrams.aws.general import Internet
from diagrams.aws.network import CloudFront, Route53
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import Lambda, LambdaFunction, AWS, EC2, S3, SQS, SNS, CloudWatch, ElasticBeanstalk, CloudWatchAlarm, CloudTrail, IAM
from diagrams.aws.database import Aurora, DAX, ECR
from diagrams.aws.storage import S3AccessPoints, EFS, EFSFileSystem
from diagrams.aws.security import WAF, Shield, SecretsManager, CloudDirectory
from diagrams.gis.javascript import Leaflet
from diagrams.programming.flowchart import Action, Decision, StartEnd
from diagrams.programming.language import TypeScript, Python, Bash
from diagrams.aws.management import CloudWatchEventEventBased, CloudFormationStack

# Define colors and styles for better visibility
legend = "Yes"

# Define components
# 1. Ingestion Layer
S3Incoming = S3("waze-data-download")
S3Processed = S3("processed-bucket")
SQS = SQS("waze-data-process")
SNS = SNS("SnsTopic")

# 2. Processing Layer
LambdaIngestion = Lambda("waze-data-download")
LambdaProcess = Lambda("waze-data-process")
LambdaAPI = Lambda("waze-data-api")
LambdaInit = Lambda("waze-db-initialize")
ThrottleAll = Action("throttle.all")

# 3. Database Layer
AuroraPostgres = Aurora("waze-data-api")
DedupRecord = S3("dedup-bucket")

# 4. Infrastructure & API
APIGateway = APIGateway("APIGateway")
CloudFrontDistro = CloudFront("CloudFront")
Route53HostedZone = Route53("domain.com")
VPC = CloudView("WazeProcessorStack")

# 5. Tools & Config
Terraform = Cloud("Terraform")
EnvConfig = CloudView("env-dev / env-prod")

# Create the main architecture diagram
with CloudView("LouisvilleMetro_WazeCCPProcessor") as G:

    # Draw main cloud region
    AWS_Region = AWS("us-east-1")
    G += AWS_Region
    
    # Place components
    G += [S3Incoming, S3Processed, SQS, SNS, LambdaIngestion, LambdaProcess, LambdaAPI, LambdaInit, Terraform, EnvConfig, VPC, APIGateway, CloudFrontDistro, Route53HostedZone, AuroraPostgres, DAX, DedupRecord, Internet, Leaflet]

    # 1. Data Ingestion Flow
    # User Data -> Waze API -> Lambda
    G += Internet("waze_api")
    G += Internet("waze_api") -> LambdaIngestion
    G += LambdaIngestion -> S3Incoming
    
    # 2. Trigger Mechanism
    G += S3Incoming -> SNS
    G += SNS -> LambdaIngestion
    G += SNS -> LambdaProcess
    
    # 3. Deduplication Check
    G += S3Incoming -> DedupRecord
    G += DedupRecord -> LambdaProcess
    
    # 4. Processing Logic (Async)
    G += LambdaProcess -> ThrottleAll
    G += ThrottleAll -> LambdaProcess
    
    # 5. Database Storage
    G += LambdaProcess -> AuroraPostgres
    G += LambdaProcess -> S3Processed
    
    # 6. API Layer
    G += LambdaAPI -> AuroraPostgres
    G += LambdaAPI -> APIGateway
    G += APIGateway -> CloudFrontDistro
    G += CloudFrontDistro -> Route53HostedZone
    G += Route53HostedZone -> APIGateway
    
    # 7. Visualization Frontend
    G += Leaflet("Frontend_Dashboard")
    G += APIGateway -> Leaflet
    
    # 8. Infrastructure as Code
    G += Terraform -> EnvConfig
    G += EnvConfig -> AWS_Region
    
    # 9. Security & Monitoring
    G += WAF -> APIGateway
    G += Shield -> AWS_Region
    G += IAM -> LambdaIngestion
    G += IAM -> LambdaProcess
    G += IAM -> LambdaAPI
    G += CloudWatchEventEventBased -> LambdaProcess
    G += CloudWatchAlarm -> LambdaProcess

    # Style adjustments
    G += S3Incoming(style="rounded", fill="#3782D9")
    G += S3Processed(style="rounded", fill="#3782D9")
    G += SQS(style="rounded", fill="#3782D9")
    G += LambdaIngestion(style="rounded", fill="#FF9900")
    G += LambdaProcess(style="rounded", fill="#FF9900")
    G += LambdaAPI(style="rounded", fill="#FF9900")
    G += AuroraPostgres(style="rounded", fill="#006499")
    G += APIGateway(style="rounded", fill="#FFF")
    G += Leaflet(style="rounded", fill="#FFF")