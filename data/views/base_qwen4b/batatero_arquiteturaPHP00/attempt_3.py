from diagrams.programming.framework import PHP
from diagrams.programming.language import JavaScript
from diagrams.onprem.database import MySQL
from diagrams.onprem.vcs import Git
from diagrams.onprem.workflow import Airflow
from diagrams.aws.network import CloudFront
from diagrams.aws.security import IAM
from diagrams.gis.server import Actinia

# Define the architectural view style
diagram = Cloud("batatero_arquiteturaPHP00", show_labels=True, direction="TB")

# --- 1. External Dependencies & Security ---
diagram += CloudFront("CDN / CloudFront", style="double")
diagram += IAM("IAM & CSRF Protection", style="filled")
diagram += Git("Git Repository / VCS", style="double")

# --- 2. Presentation Layer (Frontend) ---
diagram += PHP("Vista Usuario (Template)", style="rounded", direction="TB")
diagram += JavaScript("price_format.js", style="filled")
diagram += JavaScript("jQuery", style="filled")

# --- 3. Front Controller ---
diagram += PHP("index.php (Front Controller)", style="filled", direction="TB")
diagram += PHP("config/database.php", style="filled", direction="TB")
diagram += PHP("config/routes.php", style="filled", direction="TB")
diagram += PHP("config/form_validation.php", style="filled", direction="TB")

# --- 4. Application Logic Layer (Controllers) ---
diagram += PHP("ctusuario.php (Controller)", style="filled", direction="TB")

# --- 5. Business & Data Access Layer (Models) ---
diagram += PHP("ctusuarioFacade (Facade)", style="filled", direction="TB")
diagram += PHP("business logic (calculateSalary, etc.)", style="filled", direction="TB")

# --- 6. Data Access & Persistence ---
diagram += PHP("DAO Layer (Active Record)", style="filled", direction="TB")
diagram += PHP("DAO Layer (Doctrine ORM)", style="filled", direction="TB")
diagram += Cloud("Doctrine ORM (v2.3.2)", style="double")
diagram += PHP("ObjGeneric.php Library", style="filled", direction="TB")

# --- 7. Infrastructure ---
diagram += MySQL("MySQL Database", style="filled", direction="TB")
diagram += PHP("contador.sql (Schema)", style="filled", direction="TB")

# --- Connections & Flows ---

# External Request Flow
diagram += Airflow("User Request", style="rounded")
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