import os

from diagrams import Diagram, Cluster

from diagrams.programming.language import Python
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server, WebServer
from diagrams.onprem.network import Nginx
from diagrams.onprem.storage import Mongo
from diagrams.onprem.database import SQLite, PostgreSQL, MySQL
from diagrams.generic.blank import Blank
from diagrams.generic.device import Tablet
from diagrams.onprem.security import Vault
from diagrams.firebase.develop import Firestore
from diagrams.generic.network import Subnet
from diagrams.saas.recommendation import Recombee
from diagrams.saas.chat import Line
from diagrams.onprem.apps import Kintone
from diagrams.gcp.ml import AIPlatform
from diagrams.aws.ml import Sagemaker
from diagrams.azure.ml import MachineLearningStudioWorkspaces
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.mlops import Mlflow

OUTPUT = os.getenv("OUTPUT", "karura_architecture.png")


def main():
    with Diagram(
        name="karura_architecture",
        filename=OUTPUT,
        show=False,
        direction="LR",
    ):
        # Presentation Layer
        with Cluster("Presentation Layer\n(Kintone Client-Side JavaScript)"):
            user = User("Kintone User")
            prediction_button = Nginx(
                "Prediction Button Plugin\n(client-side JS)"
            )
            master_app = WebServer(
                "Master App (Training UI)\n(client-side JS)"
            )
            kintone_apps = Kintone("Kintone Apps")
            kintone_records = Mongo(
                "Kintone Records\n(max 500 per training)"
            )

        # Application Layer
        with Cluster("Application Layer\n(Core Domain Logic - pure Python)"):
            field_manager = Python("FieldManager / Field")
            feature_builder = Python("FeatureBuilder\n(one-hot / multi-hot, F-test)")
            model_builder = Python("ModelBuilder\n(SVC / ElasticNet+SVR)")
            model_manager = Python("ModelManager\n(build / load pipeline)")
            dataset = Python("DataSet\n(Kintone data load)")
            evaluation = Python("Evaluation\n(J-Model-quality taxonomy)")

        # Service Layer
        with Cluster("Service Layer\n(Tornado Web Server)"):
            karura_server = WebServer("Karura Server\n(Tornado: /ping /train /predict)")
            environment = Vault(
                "Environment\n(Kintone API credentials)"
            )

        # Persistence Layer
        with Cluster("Persistence Layer\n(Disk serialization)"):
            model_store = SQLite("Model Store\nstore/model_for_app_<id>/")
            field_config_store = Mongo("Field Config Store")

        # Client-Server links
        user >> prediction_button
        user >> master_app
        prediction_button >> karura_server
        master_app >> karura_server
        karura_server >> environment

        # Kintone API (adapter)
        karura_server << Kintone("Kintone API")

        # Application orchestration
        karura_server >> model_manager
        model_manager >> field_manager
        model_manager >> feature_builder
        model_manager >> model_builder
        model_manager >> dataset
        dataset << kintone_records
        kintone_records << kintone_apps
        model_manager >> evaluation
        model_manager >> model_store
        field_manager >> field_config_store

        # Training flow annotations
        karura_server >> prediction_button  # button posts to server
        karura_server << prediction_button  # response returns prediction

        # Deployment
        with Cluster("Deployment"):
            heroku = Blank("Heroku\n(run.py / Procfile, port 8888)")
            heroku << karura_server
            karura_server << heroku

        # External ML integrations (optional)
        with Cluster("External ML Integrations"):
            sagemaker = Sagemaker("AWS SageMaker")
            ai_platform = AIPlatform("GCP AI Platform")
            ml_workspaces = MachineLearningStudioWorkspaces("Azure ML")
            karura_server << sagemaker
            karura_server << ai_platform
            karura_server << ml_workspaces

        # Quality / process
        with Cluster("Quality & Process"):
            evals = Python("Japanese-quality taxonomy\n(Aspect / Problem ratings)")
            mlflow = Mlflow("MLflow (model registry)")
            airflow = Airflow("Airflow (optional pipeline)")
            karura_server >> evals
            karura_server >> mlflow
            karura_server << airflow

        # Non-functional notes
        with Cluster("Non-Functional Notes"):
            limits = Python(
                "500 records max, 50 min required\n"
                "accuracy < 0.7 warns\n"
                "SECRET_TOKEN fallback if unset"
            )
            limits << karura_server
            secret_store = Vault("Secret Storage\n(env.json / SECRET_COOKIE_SECRET)")
            environment >> secret_store
            karura_server << secret_store

        # Topology/network context
        karura_server << Internet("Internet")
        karura_server << RabbitMQ("Message Queue (optional)")

        print("Diagram written to " + OUTPUT)


if __name__ == "__main__":
    main()