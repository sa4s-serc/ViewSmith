from diagrams import Diagram, Cluster
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import Browser
from diagrams.onprem.storage import Mongo
from diagrams.onprem.database import PostgreSQL
from diagrams.generic.blank import Blank
from diagrams.generic.device import Tablet
from diagrams.onprem.security import Vault
from diagrams.firebase.develop import Firestore
from diagrams.generic.network import Subnet
from diagrams.onprem.compute import WebServer
from diagrams.saas.recommendation import Recombee
from diagrams.saas.chat import Line
from diagrams.onprem.apps import Kintone
from diagrams.gcp.ml import AIPlatform
from diagrams.aws.ml import Sagemaker
from diagrams.azure.ml import MachineLearningServiceWorkspaces
from diagrams.onprem.database import SQLite
from diagrams.onprem.network import RabbitMQ
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.mlops import Mlflow
from diagrams.programming.language import Python
from diagrams.onprem.apps import KintonePredictionButtonPlugin, KintoneMasterApp
from diagrams.onprem.compute import KaruraServer
from diagrams.onprem.security import KintoneApiToken
from diagrams.onprem.apps import KintoneRecord
from diagrams.onprem.apps import KintoneFieldConfig

with Diagram("karura_architecture", filename="karura_architecture.png"):
    with Cluster("Presentation Layer (Kintone Client-Side JS)"):
        user = User("Kintone User")
        prediction_button_plugin = KintonePredictionButtonPlugin("Prediction Button Plugin")
        master_app = KintoneMasterApp("Master App (Training UI)")
        kintone_client = Kintone("Kintone Client Apps")
        kintone_records = KintoneRecord("Kintone Records (500 limit)")

    with Cluster("Application Layer (Core Domain Logic)"):
        field_manager = KintoneFieldConfig("FieldManager")
        feature_builder = Blank("FeatureBuilder")
        model_builder = Blank("ModelBuilder")
        model_manager = Blank("ModelManager")
        dataset = Blank("DataSet")
        evaluation = Blank("Evaluation")

    with Cluster("Service Layer (Tornado Web Server)"):
        karura_server = KaruraServer("Karura Server (Tornado)")
        environment = KintoneApiToken("Environment / Kintone API Config")

    with Cluster("Persistence Layer"):
        model_store = Blank("Model Store (per-app dirs)")
        field_config_store = Blank("Field Config Store")

    user >> prediction_button_plugin
    user >> master_app
    prediction_button_plugin >> karura_server
    master_app >> karura_server
    karura_server >> environment
    environment << Kintone("Kintone API")
    karura_server >> model_manager
    model_manager >> field_manager
    model_manager >> feature_builder
    model_manager >> model_builder
    model_manager >> dataset
    dataset >> kintone_records
    kintone_records >> kintone_client
    model_manager >> evaluation
    model_manager >> model_store
    field_manager >> field_config_store
    prediction_button_plugin << karura_server
    master_app >> karura_server
    karura_server >> model_store
    model_manager >> model_store
    karura_server << Kintone("Kintone API")
    kintone_records << kintone_client
    blank = Blank("Legacy Stack: Python 3.5.2, pykintone 0.3.9, sklearn, tornado 4.4.2")
    karura_server >> blank
    with Cluster("Deployment"):
        heroku = Blank("Heroku (run.py / Procfile, port 8888)")
        heroku << karura_server
        karura_server << heroku
    with Cluster("External Integrations"):
        sagemaker = Sagemaker("AWS SageMaker")
        ai_platform = AIPlatform("GCP AI Platform")
        ml_service = MachineLearningServiceWorkspaces("Azure ML")
        line = Line("LINE (optional)")
        karura_server << sagemaker
        karura_server << ai_platform
        karura_server << ml_service
        prediction_button_plugin << line
    with Cluster("Quality / Process"):
        evals = Blank("Japanese-quality taxonomy (Aspect/Problem ratings)")
        airflow = Airflow("Airflow (optional pipeline)")
        mlflow = Mlflow("MLflow (model registry)")
        karura_server >> evals
        karura_server >> mlflow
        karura_server << airflow
    with Cluster("Non-Functional Notes"):
        limits = Blank("500 records max, 50 min; <0.7 accuracy warns; SECRET_TOKEN fallback")
        limits << karura_server
        vault = Vault("Secret Storage (env.json / SECRET_COOKIE_SECRET)")
        environment >> vault
        kintone_api = Kintone("Kintone API Server")
        kintone_client << kintone_api
        karura_server << kintone_api
        karura_api = Kintone("Kintone API")
        karura_server << karura_api
        karura_server << model_store
        model_manager << model_store
        kintone_client << karura_api
        karura_api << kintone_api
        karura_api << Internet()