from diagrams import Cloud, Box
from diagrams.programming.framework import PHP
from diagrams.programming.language import JavaScript
from diagrams.onprem.database import MySQL
from diagrams.onprem.vcs import Git
from diagrams.onprem.workflow import Airflow
from diagrams.aws.network import CloudFront
from diagrams.aws.security import IAM
from diagrams.aws.database import Aurora

# Define the architectural view style
diagram = Cloud("batatero_arquiteturaPHP00", show_labels=True, direction="TB")

# --- 1. Presentation Layer (Frontend) ---
diagram += Box("Presentación Client", style="rounded")
diagram += JavaScript("price_format.js", style="filled")
diagram += JavaScript("jQuery", style="filled")
diagram += PHP("Vista Usuario", style="rounded", direction="TB")

# --- 2. Infrastructure & Security (External) ---
diagram += Cloud("CloudFront (CDN)", style="double")
diagram += IAM("IAM & CSRF Protection", style="rounded")
diagram += Git("Git Repository", style="double")

# --- 3. Front Controller ---
diagram += PHP("index.php (Front Controller)", style="filled", direction="TB")

# --- 4. Application Logic Layer (Controllers & Config) ---
diagram += Box("Lógica de Aplicación", style="rounded", direction="TB")
diagram += PHP("config/database.php", style="filled")
diagram += PHP("config/routes.php", style="filled")
diagram += PHP("config/form_validation.php", style="filled")
diagram += PHP("ctusuario.php (Controller)", style="filled")

# --- 5. Business & Data Access Layer (Models) ---
diagram += Box("Modelos y Datos", style="rounded", direction="TB")

# Facade Layer
diagram += Box("Facade Layer", style="rounded", direction="TB")
diagram += PHP("ctusuarioFacade", style="filled")

# Business Layer
diagram += Box("Business Logic Layer", style="rounded", direction="TB")
diagram += PHP("calcularRemuneracion", style="filled")
diagram += PHP("registrarUsuario", style="filled")

# Data Access Layer (Hybrid)
diagram += Box("Layered Data Access", style="rounded", direction="TB")
diagram += PHP("DAO Layer (Active Record)", style="filled")
diagram += PHP("DAO Layer (Doctrine ORM)", style="filled")
diagram += Cloud("Doctrine ORM (v2.3.2)", style="double")
diagram += PHP("ObjGeneric.php Library", style="filled")

# --- 6. Persistence ---
diagram += Box("Persistencia", style="rounded", direction="TB")
diagram += MySQL("MySQL Database", style="filled")
diagram += Aurora("Aurora (Migration Support)", style="filled")
diagram += PHP("contador.sql (Schema)", style="filled")

# --- 7. Connections & Flows ---

# External Request Flow
diagram += Airflow("User Request", style="rounded", direction="TB")
diagram += Airflow("CloudFront", style="rounded")
diagram += Airflow("index.php", style="rounded")

# Controller Logic Flow
diagram += Airflow("ctusuario.php", style="rounded")
diagram += Airflow("Facade Layer", style="rounded")

# Facade to Business Logic
diagram += Airflow("ctusuarioFacade", style="rounded")
diagram += Airflow("Business Logic", style="rounded")

# Business Logic to Data Access
diagram += Airflow("Business Logic", style="rounded")
diagram += Airflow("DAO Layer", style="rounded")

# DAO to Database (Hybrid)
diagram += Airflow("DAO Layer", style="rounded")
diagram += Airflow("MySQL", style="rounded")
diagram += Airflow("Doctrine ORM", style="rounded")

# Assets Flow
diagram += Airflow("Assets (JS/CSS)", style="rounded")
diagram += Airflow("price_format.js", style="rounded")

# Config Flow (Conceptual)
diagram += Airflow("config/database.php", style="rounded")
diagram += Airflow("DAO Layer", style="rounded")
diagram += Airflow("config/routes.php", style="rounded")
diagram += Airflow("ctusuario.php", style="rounded")

# VCS Integration
diagram += Airflow("Git Repository", style="rounded")
diagram += Airflow("Migration Scripts", style="rounded")
diagram += Airflow("Migration Scripts", style="rounded")
diagram += Airflow("MySQL", style="rounded")

diagram.render()