import diagrams.aws.ml as sm
import diagrams.aws.security as sec
import diagrams.aws.database as db
import diagrams.aws.network as net
import diagrams.aws.storage as st
import diagrams.aws.compute as comp
import diagrams.onprem.iac as iac
import diagrams.programming.language as py
import diagrams.aws.migration as mig

# Define the network topology
with sm.Network() as graph:
    # Core Infrastructure Layer (AWS)
    vpc = net.VPC("VPC-PROD")
    private_subnet = net.PrivateSubnet("Private-Subnet-A")
    public_subnet = net.PublicSubnet("Public-Subnet-A")
    private_subnet2 = net.PrivateSubnet("Private-Subnet-B")
    
    # Core Services Layer
    sagemaker_notebook = sm.SagemakerNotebook("SageMaker Studio (CDK/CLI)")
    mlflow = sm.Sagemaker("MLflow (MLflow UI/API)")
    bedrock = sm.Bedrock("AWS Bedrock (GenAI/LLMs)")
    sagemaker_endpoint = sm.SagemakerModel("SageMaker Endpoint (Production)")
    
    # Feature Store
    offline_store = db.ElasticCache("Offline Feature Store (S3/Kinesis)")
    online_store = db.ElasticCache("Online Feature Store (ElastiCache for Redis)")
    
    # Security & Governance
    cognito = sec.Cognito("AWS Cognito (Auth)")
    iam = sec.IAM("IAM (RBAC/Policy)")
    lake_formation = sec.LakeFormation("Lake Formation (Data Privacy)")
    clarify = sm.Sagemaker("SageMaker Clarify (Bias/Fairness)")
    
    # Infrastructure & Data
    cdk = iac.Ansible("AWS CDK (IaC)")
    glue = sm.Glue("AWS Glue (Lineage/ETL)" )
    data_wrangler = sm.Glue("AWS Data Wrangler (EDA)" )
    s3 = st.S3("S3 Data Lake (Raw Data)" )
    
    # External Dependencies (Libraries)
    py_transformers = py.Python("Hugging Face Transformers")
    py_diffusers = py.Python("Diffusers (Stable Diffusion)")
    lambda_func = comp.Lambda("AWS Lambda (Serverless Jobs)")
    
    # Connections
    # CDK provisions VPC and Subnets
    cdk >> vpc
    cdk >> private_subnet
    cdk >> public_subnet
    
    # SageMaker Studio connects to Notebooks and MLflow
    sagemaker_notebook >> mlflow
    sagemaker_notebook >> bedrock
    sagemaker_notebook >> sagemaker_endpoint
    
    # SageMaker Studio connects to Feature Stores
    sagemaker_notebook >> offline_store
    sagemaker_notebook >> online_store
    
    # Bedrock connects to SageMaker for deployment
    bedrock >> sagemaker_endpoint
    
    # Data Flow: Raw Data -> Feature Store -> SageMaker
    s3 >> glue
    glue >> offline_store
    glue >> online_store
    online_store >> sagemaker_endpoint
    sagemaker_notebook >> online_store
    
    # Security Layer
    iam >> sagemaker_notebook
    iam >> bedrock
    iam >> sagemaker_endpoint
    cognito >> sagemaker_notebook
    lake_formation >> offline_store
    
    # MLOps & Monitoring
    mlflow >> clarify
    mlflow >> sagemaker_endpoint
    
    # Infrastructure as Code
    cdk >> vpc
    cdk >> sagemaker_notebook
    
    # External Libraries usage
    sagemaker_notebook >> py_transformers
    sagemaker_notebook >> py_diffusers
    
    # Serverless automation
    lambda_func >> glue
    
    # Annotations for Architecture Style
    vpc.add_note("Modular Micro-Learning")
    sagemaker_notebook.add_note("Code-First Data Engineering")