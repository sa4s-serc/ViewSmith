from diagrams import Cloud, CloudView
from diagrams.aws.general import Internet
from diagrams.aws.network import CloudFront, Route53
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import Lambda, LambdaFunction, AWS, S3, SQS, SNS, IAM
from diagrams.aws.database import Aurora, AuroraInstance
from diagrams.aws.storage import S3AccessPoints, EFS, EFSFileSystem
from diagrams.aws.security import SecretsManager, WAF
from diagrams.programming.language import TypeScript
from diagrams.programming.flowchart import Action, StartEnd
from diagrams.aws.management import CloudFormationStack, CloudWatchLogs, CloudWatchEventEventBased

# Define components
S3Incoming = S3("waze-data-download")
S3Processed = S3("processed-bucket")
SQS = SQS("waze-data-process")
SNS = SNS("SnsTopic")
DedupRecord = S3("dedup-bucket")
AuroraPostgres = Aurora("waze-data-api")
AuroraDB = AuroraInstance("Aurora-Serverless")

LambdaIngestion = Lambda("waze-data-download")
LambdaProcess = Lambda("waze-data-process")
LambdaAPI = Lambda("waze-data-api")
LambdaInit = Lambda("waze-db-initialize")

ThrottleAll = Action("throttle.all")
APIGateway = APIGateway("APIGateway")
CloudFrontDistro = CloudFront("CloudFront")
Route53HostedZone = Route53("domain.com")
VPC = CloudView("WazeProcessorStack")
Terraform = Cloud("Terraform")
Leaflet = TypeScript("Leaflet.js")

# Create the main architecture diagram
with CloudView("LouisvilleMetro_WazeCCPProcessor") as G:

    # Draw main cloud region
    AWS_Region = AWS("us-east-1")
    G += AWS_Region
    
    # Place components
    G += [S3Incoming, S3Processed, SQS, SNS, LambdaIngestion, LambdaProcess, LambdaAPI, LambdaInit, Terraform, VPC, APIGateway, CloudFrontDistro, Route53HostedZone, AuroraPostgres, AuroraDB, DedupRecord, Internet, SecretsManager, WAF]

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
    G += LambdaProcess -> LambdaInit
    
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
    G += Terraform -> VPC
    G += VPC -> AWS_Region
    
    # 9. Security & Monitoring
    G += SecretsManager -> LambdaIngestion
    G += SecretsManager -> LambdaProcess
    G += SecretsManager -> LambdaAPI
    G += CloudWatchEventEventBased -> LambdaProcess
    G += CloudWatchLogs -> LambdaProcess
    G += IAM -> LambdaIngestion
    G += IAM -> LambdaProcess
    G += IAM -> LambdaAPI
    G += IAM -> AuroraPostgres
    G += IAM -> APIGateway
    G += WAF -> APIGateway

    # Style adjustments
    G += S3Incoming(style="rounded", fill="#3782D9")
    G += S3Processed(style="rounded", fill="#3782D9")
    G += SQS(style="rounded", fill="#3782D9")
    G += SNS(style="rounded", fill="#3782D9")
    G += DedupRecord(style="rounded", fill="#3782D9")
    G += LambdaIngestion(style="rounded", fill="#FF9900")
    G += LambdaProcess(style="rounded", fill="#FF9900")
    G += LambdaAPI(style="rounded", fill="#FF9900")
    G += LambdaInit(style="rounded", fill="#FF9900")
    G += AuroraPostgres(style="rounded", fill="#006499")
    G += AuroraDB(style="rounded", fill="#006499")
    G += APIGateway(style="rounded", fill="#FFF")
    G += CloudFrontDistro(style="rounded", fill="#FFF")
    G += Route53HostedZone(style="rounded", fill="#FFF")
    G += Leaflet(style="rounded", fill="#FFF")
    G += Terraform(style="rounded", fill="#4B70DD")
    G += VPC(style="rounded", fill="#4B70DD")
    G += SecretsManager(style="rounded", fill="#2F2F2F")
    G += Internet(style="rounded", fill="#2F2F2F")
    G += CloudWatchEventEventBased(style="rounded", fill="#2F2F2F")
    G += CloudWatchLogs(style="rounded", fill="#2F2F2F")
    G += IAM(style="rounded", fill="#2F2F2F")
    G += WAF(style="rounded", fill="#2F2F2F")