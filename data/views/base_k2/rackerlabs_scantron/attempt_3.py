from diagrams import Diagram, Cluster

with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Cloud resources
    rds = RDS("AWS RDS - PostgreSQL\n(database persistence)")
    acm = ACM("AWS ACM - SSL Certificate\n(HTTPS termination)")
    cloudformation = CloudFormation("AWS CloudFormation\n(infrastructure as code)")

    # Repository / DevOps
    github = GitHub("GitHub\n(source repository)")

    # Relationships - Client to ALB
    user >> internet >> alb

    # ALB terminates SSL via ACM, then forwards to Nginx
    alb >>| "HTTPS 443 (ACM SSL)" >> acm
    alb >>| "HTTPS 443" >>|" forward" >> nginx <<|"HTTP 8000" >> django_server

    # Django to Engine
    django_server >>| "HTTP API" >> scan_engine

    # Django to API client
    django_server >>| "CORS / JSON" >> scantron_api

    # Django to PostgreSQL
    django_server >>| "SQL (psycopg2)" >> postgres <<|"SQL (psycopg2)" >> rds

    # Django to S3
    django_server >>| "S3 SDK" >> file_storage

    # CloudFormation provisions resources
    cloudformation >>| "IaC" >> rds
    cloudformation >>| "IaC" >> acm

    # GitHub source control
    github <<| "Git" >> django_server

```
from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ALB
from diagrams.aws.security import ACM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.onprem.ci import GitHub
from diagrams.onprem.network import Nginx


with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Storage
    file_storage = S3("S3 Object Storage\n(exam files)")

    # Cloud resources
    rds = RDS("AWS RDS - PostgreSQL\n(database persistence)")
    acm = ACM("AWS ACM - SSL Certificate\n(HTTPS termination)")
    cloudformation = CloudFormation("AWS CloudFormation\n(infrastructure as code)")

    # Repository / DevOps
    github = GitHub("GitHub\n(source repository)")

    # Relationships - Client to ALB
    user >> internet >> alb

    # ALB terminates SSL via ACM, then forwards to Nginx
    alb >> acm
    alb >>|"HTTPS 443 (ACM SSL)" >> acm
    alb >>|"HTTPS 443" >>|" forward" >> nginx <<|"HTTP 8000" >> django_server

    # Django to Engine
    django_server >>| "HTTP API" >> scan_engine

    # Django to API client
    django_server >>| "CORS / JSON" >> scantron_api

    # Django to PostgreSQL
    django_server >>| "SQL (psycopg2)" >> postgres <<|"SQL (psycopg2)" >> rds

    # Django to S3
    django_server >>|"S3 SDK" >> file_storage

    # CloudFormation provisions resources
    cloudformation >>|"Terraform / IaC" >> rds
    cloudformation >>|"Terraform / IaC" >> acm

    # GitHub source control
    github <<|"Git" >> django_server
from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ALB
from diagrams.aws.security import ACM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.onprem.ci import GitHub
from diagrams.onprem.network import Nginx


with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Storage
    file_storage = S3("S3 Object Storage\n(exam files)")

    # Cloud resources
    rds = RDS("AWS RDS - PostgreSQL\n(database persistence)")
    acm = ACM("AWS ACM - SSL Certificate\n(HTTPS termination)")
    cloudformation = CloudFormation("AWS CloudFormation\n(infrastructure as code)")

    # Repository / DevOps
    github = GitHub("GitHub\n(source repository)")

    # Relationships - Client to ALB
    user >> internet >> alb

    # ALB terminates SSL via ACM, then forwards to Nginx
    alb >> acm
    alb >>|"HTTPS 443 (ACM SSL)" >> acm
    alb >>|"HTTPS 443" >>|" forward" >> nginx <<|"HTTP 8000" >> django_server

    # Django to Engine
    django_server >>|"HTTP API" >> scan_engine

    # Django to API client
    django_server >>|"CORS / JSON" >> scantron_api

    # Django to PostgreSQL
    django_server >>|"SQL (psycopg2)" >> postgres <<|"SQL (psycopg2)" >> rds

    # Django to S3
    django_server >>|"S3 SDK" >> file_storage

    # CloudFormation provisions resources
    cloudformation >>|"Terraform / IaC" >> rds
    cloudformation >>|"Terraform / IaC" >> acm

    # GitHub source control
    github <<|"Git" >> django_server
from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ALB
from diagrams.aws.security import ACM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.onprem.ci import GitHub
from diagrams.onprem.network import Nginx


with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Storage
    file_storage = S3("S3 Object Storage\n(exam files)")

    # Cloud resources
    rds = RDS("AWS RDS - PostgreSQL\n(database persistence)")
    acm = ACM("AWS ACM - SSL Certificate\n(HTTPS termination)")
    cloudformation = CloudFormation("AWS CloudFormation\n(infrastructure as code)")

    # Repository / DevOps
    github = GitHub("GitHub\n(source repository)")

    # Relationships - Client to ALB
    user >> internet >> alb

    # ALB terminates SSL via ACM, then forwards to Nginx
    alb >> acm
    alb >>|"HTTPS 443 (ACM SSL)" >> acm
    alb >>|"HTTPS 443" >>|" forward" >> nginx <<|"HTTP 8000" >> django_server

    # Django to Engine
    django_server >>|"HTTP API" >> scan_engine

    # Django to API client
    django_server >>|"CORS / JSON" >> scantron_api

    # Django to PostgreSQL
    django_server >>|"SQL (psycopg2)" >> postgres <<|"SQL (psycopg2)" >> rds

    # Django to S3
    django_server >>|"S3 SDK" >> file_storage

    # CloudFormation provisions resources
    cloudformation >>|"Terraform / IaC" >> rds
    cloudformation >>|"Terraform / IaC" >> acm

    # GitHub source control
    github <<|"Git" >> django_server
from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ALB
from diagrams.aws.security import ACM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.onprem.ci import GitHub
from diagrams.onprem.network import Nginx


with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Cloud resources
    rds = RDS("AWS RDS - PostgreSQL\n(database persistence)")
    acm = ACM("AWS ACM - SSL Certificate\n(HTTPS termination)")
    cloudformation = CloudFormation("AWS CloudFormation\n(infrastructure as code)")

    # Repository / DevOps
    github = GitHub("GitHub\n(source repository)")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Storage
    file_storage = S3("S3 Object Storage\n(exam files)")

    # Relationships - Client to ALB
    user >> internet >> alb

    # ALB terminates SSL via ACM, then forwards to Nginx
    alb >> acm
    alb >>|"HTTPS 443 (ACM SSL)" >> acm
    alb >>|"HTTPS 443" >>|" forward" >> nginx <<|"HTTP 8000" >> django_server

    # Django to Engine
    django_server >>|"HTTP API" >> scan_engine

    # Django to API client
    django_server >>|"CORS / JSON" >> scantron_api

    # Django to PostgreSQL
    django_server >>|"SQL (psycopg2)" >> postgres <<|"SQL (psycopg2)" >> rds

    # Django to S3
    django_server >>|"S3 SDK" >> file_storage

    # CloudFormation provisions resources
    cloudformation >>|"Terraform / IaC" >> rds
    cloudformation >>|"Terraform / IaC" >> acm

    # GitHub source control
    github <<|"Git" >> django_server
from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ALB
from diagrams.aws.security import ACM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.onprem.ci import GitHub
from diagrams.onprem.network import Nginx


with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # ALB
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n(console/django_scantron/models.py)")

    # Cloud resources
    rds = RDS("AWS RDS - PostgreSQL\n(database persistence)")
    acm = ACM("AWS ACM - SSL Certificate\n(HTTPS termination)")
    cloudformation = CloudFormation("AWS CloudFormation\n(infrastructure as code)")

    # Repository / DevOps
    github = GitHub("GitHub\n(source repository)")

    # Relationships - Client to ALB
    user >> internet >> alb

    # ALB terminates SSL via ACM, then forwards to Nginx
    alb >>|"HTTPS 443 (ACM SSL)" >> acm
    alb >>|"HTTPS 443" >>|" forward" >> nginx <<|"HTTP 8000" >> django_server

    # Django to Engine
    django_server >>|"HTTP API" >> scan_engine

    # Django to API client
    django_server >>|"CORS / JSON" >> scantron_api

    # Django to PostgreSQL
    django_server >>|"SQL (psycopg2)" >> postgres <<|"SQL (psycopg2)" >> rds

    # Django to S3
    django_server >>|"S3 SDK" >> file_storage

    # CloudFormation provisions resources
    cloudformation >>|"Terraform / IaC" >> rds
    cloudformation >>|"Terraform / IaC" >> acm

    # GitHub source control
    github <<|"Git" >> django_server
from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ALB
from diagrams.aws.security import ACM
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.onprem.ci import GitHub
from diagrams.onprem.network import Nginx


with Diagram(
    "Scantron Architecture - Django Web Application on AWS with PostgreSQL",
    filename="scantron_architecture",
    direction="LR",
    outformat="png",
):
    # Client layer
    user = User("Exam Candidate\n(User Browser)")
    internet = Internet("Internet")

    # Edge boundary
    alb = ALB("AWS ALB - Entry Point\n(HTTPS/443)")

    # Application layer (Django + Nginx stack)
    with Cluster("Web Application\n(console/django_scantron)"):
        django_server = Django("Django Web Application\n(console/django_scantron)")
        nginx = Nginx("Nginx\n(as reverse proxy)")

    # Engine / API layer
    scan_engine = EC2("Engine Service\n(engine/engine.py)")
    scantron_api = Server("Scantron API Client\n(scantron_api_client.py)")

    # Data layer
    postgres = PostgreSQL("PostgreSQL Database\n