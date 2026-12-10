import diagrams.aws.general as gen
import diagrams.aws.compute as comp
import diagrams.aws.ml as sm
import diagrams.aws.security as sec
import diagrams.aws.network as net
import diagrams.aws.storage as st
import diagrams.aws.migration as mig
import diagrams.programming.flowchart as fl
import diagrams.programming.framework as fw
import diagrams.programming.language as pl
import diagrams.onprem.iac as iac
import diagrams.onprem.database as pd
import diagrams.onprem.analytics as pa
import diagrams.onprem.monitoring as pm
import diagrams.onprem.monitoring as pm2

# Define the high-level architecture view
with sm.Box() as architecture_view:
    
    # --- Top Level: The Repository Ecosystem ---
    repo_root = sm.Box(
        label="alfredcs_immersion_day_labs\n(Monorepo)",
        shape="box",
        style="black",
        fill_color="lightgray",
        text_orientation="vertical"
    )

    # --- Module A: Feature Store End-to-End ---
    # Core AWS Infrastructure for Feature Store
    offline_store_stack = sm.Sagemaker("SageMaker Feature Store\n(Offline - Training)")
    online_store_stack = sm.Sagemaker("SageMaker Feature Store\n(Online - Inference)")
    data_warehouse = st.S3("S3 Data Lake\n(Raw Data/Features)")
    lineage_engine = sm.AmazonGlue("AWS Glue\n(Lineage/Drift)")

    # Data Processing Tools
    pyspark = pl.Python("Apache Spark\n(PySpark)")
    data_wrangler = sm.AmazonGlue("AWS Data Wrangler\n(EDA/Fixing)")

    # --- Module B: GenAI & Diffusion ---
    # GenAI Platform
    bedrock = sm.Bedrock("AWS Bedrock\n(GenAI/LLMs)")
    sagemaker_genai = sm.Sagemaker("SageMaker\n(Deep Learning GenAI)")
    
    # Frameworks
    transformers = pl.Python("Hugging Face\n(Transformers/Diffusers)")
    gradio_ui = fw.React("Gradio UI\n(Playground)")

    # --- Module C: MLOps & Production ---
    # Production Infrastructure
    sagemaker_endpoint = sm.Sagemaker("SageMaker Endpoint\n(Production)")
    pipelines = sm.Sagemaker("SageMaker Pipelines\n(Orchestration)")
    clarify = sm.Sagemaker("SageMaker Clarify\n(Governance/Bias)")
    
    # Infrastructure as Code
    cdk = iac.CDK("AWS CDK\n(IaC/Provisioning)")
    cloudformation = iac.CloudFormation("CloudFormation\n(YAML)")
    
    # Monitoring & Observability
    mlflow = sm.MLflow("MLflow\n(Artifacts/Experiments)")
    debug_tools = sm.Sagemaker("SageMaker Debugger\n(Monitoring)")
    opensearch = sm.AmazonOpenSearchService("Amazon OpenSearch\n(Logging/Monitoring)")

    # --- Module D: Security & Identity ---
    # Identity Management
    cognito = sec.Cognito("AWS Cognito\n(Auth/SSO)")
    iam = sec.IAM("IAM\n(RBAC/Access Control)")
    kms = sec.KMS("KMS\n(Encryption)")
    
    # --- Internal Patterns & Utilities ---
    # Code-First Scripts
    production_scripts = comp.EC2("Production Scripts\n(.py - Serverless/EC2)")
    notebooks = pl.Python("Jupyter Notebooks\n(EDA/Prototyping)")
    wrappers = pl.Python("Wrapper Classes\n(Abstraction Layer)")

    # --- Connections & Data Flow ---

    # 1. IaC Layer
    cdk >> repo_root
    cloudformation >> repo_root

    # 2. Data Ingestion & Feature Store (Module A)
    # Raw Data -> Feature Store
    data_warehouse >> pyspark
    data_warehouse >> data_wrangler
    data_warehouse >> offline_store_stack
    
    # Processing -> Storage
    pyspark >> offline_store_stack
    data_wrangler >> offline_store_stack
    
    # Feature Store -> SageMaker
    offline_store_stack >> sagemaker_genai
    offline_store_stack >> sagemaker_endpoint
    offline_store_stack >> pipelines
    
    # Online Store for Low Latency
    online_store_stack >> sagemaker_endpoint
    
    # Lineage & Monitoring
    offline_store_stack >> lineage_engine
    lineage_engine >> clarify
    sagemaker_endpoint >> debug_tools
    sagemaker_endpoint >> opensearch

    # 3. GenAI Module (Module B)
    # Frameworks -> SageMaker/Bedrock
    transformers >> sagemaker_genai
    transformers >> bedrock
    
    # SageMaker/Bedrock -> Production/Playground
    sagemaker_genai >> sagemaker_endpoint
    bedrock >> sagemaker_endpoint
    sagemaker_endpoint >> gradio_ui
    
    # 4. MLOps & Production (Module C)
    # Pipelines orchestrate everything
    pipelines >> sagemaker_endpoint
    pipelines >> clarify
    pipelines >> debug_tools
    
    # Model Registry & Experiments
    sagemaker_endpoint >> mlflow
    pipelines >> mlflow
    debug_tools >> opensearch
    
    # 5. Security Layer (Module D)
    # Security wraps the entire system
    cognito >> notebooks
    cognito >> sagemaker_notebook
    cognito >> sagemaker_endpoint
    cognito >> gradio_ui
    
    iam >> cdk
    iam >> offline_store_stack
    iam >> sagemaker_endpoint
    iam >> pipelines
    iam >> clarify
    
    kms >> offline_store_stack
    kms >> sagemaker_endpoint
    kms >> data_warehouse

    # 6. Utilities & Patterns
    # Notebooks -> Production Scripts (Code-First)
    notebooks >> production_scripts
    
    # Production Scripts -> Serverless/EC2
    production_scripts >> sagemaker_endpoint
    production_scripts >> pipelines
    
    # Wrappers abstract AWS SDK
    wrappers >> sagemaker_genai
    wrappers >> offline_store_stack
    wrappers >> pipelines

    # 7. External Technologies (Libraries)
    # Specific libraries used in notebooks
    transformers >> transformers
    pytorch = pl.Python("PyTorch")
    tensorflow = pl.Python("TensorFlow")
    pytorch >> sagemaker_genai
    tensorflow >> sagemaker_genai

    # 8. Global Links
    repo_root >> sagemaker_notebook = sm.Sagemaker("SageMaker Studio\n(Curriculum Hub)")
    sagemaker_notebook >> pipelines
    sagemaker_notebook >> mlflow

    # Add Notes for Architecture Insights
    repo_root.add_note("Modular Micro-Learning")
    offline_store_stack.add_note("Dual-Store: Offline/Online")
    sagemaker_endpoint.add_note("Serverless/Scaling")
    wrappers.add_note("Abstraction Pattern")
    cognito.add_note("Zero-Trust Identity")
    
    # Colors for distinction
    repo_root.style = "black"
    repo_root.fill_color = "#f0f0f0"
    data_warehouse.style = "black"
    data_warehouse.fill_color = "#e0f7fa"
    notebooks.style = "black"
    notebooks.fill_color = "#fff9c4"
    production_scripts.style = "black"
    production_scripts.fill_color = "#e3f2fd"
    wrappers.style = "black"
    wrappers.fill_color = "#fce4ec"