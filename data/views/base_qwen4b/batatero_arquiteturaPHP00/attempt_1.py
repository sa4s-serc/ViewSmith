from diagrams import CLD, Cloud
from diagrams.aws.general import Client
from diagrams.programming.framework import PHP
from diagrams.onprem.database import MySQL
from diagrams.programming.language import JavaScript
from diagrams.onprem.vcs import Git
from diagrams.onprem.workflow import Airflow
from diagrams.aws.network import CloudFront
from diagrams.aws.security import IAM
from diagrams.aws.database import Aurora

diagram = Cloud("batatero_arquiteturaPHP00", show_labels=False)

# --- Presentación y Frontend ---
diagram += Cloud("Presentación", style="rounded")
diagram += Client("Usuarios y Dispositivos", style="double")
diagram += Cloud("CloudFront", style="double")
diagram += Cloud("CDN (Assets JS/CSS)", style="rounded")
diagram += Cloud("index.php (Front Controller)", style="rounded")

# --- Capa de Aplicación (Controles) ---
diagram += Cloud("Capa de Aplicación", style="rounded", direction=b"TB")
diagram += PHP("ctusuario.php (Controller)", style="rounded")
diagram += PHP("Login/Registro", style="rounded")
diagram += PHP("Gestión de Perfil", style="rounded")
diagram += PHP("Validación de Formularios", style="rounded")

# --- Capa de Negocio y Datos ---
diagram += Cloud("Capa de Negocio y Datos", style="rounded", direction=b"TB")

# Sub-capas de Modelo
diagram += Cloud("Modelos (Data Access)", style="rounded", direction=b"TB")
diagram += Cloud("Facade Layer", style="rounded")
diagram += PHP("ctusuarioFacade", style="rounded")
diagram += Cloud("Business Logic Layer", style="rounded")
diagram += PHP("calcularRemuneracion", style="rounded")
diagram += PHP("validarSaldos", style="rounded")
diagram += Cloud("Layered Data Access", style="rounded", direction=b"TB")
diagram += PHP("DAO Layer", style="rounded")
diagram += PHP("ActiveRecord (CI)", style="rounded")
diagram += PHP("Doctrine ORM (v2.3.2)", style="rounded")

# --- Persistencia ---
diagram += Cloud("Persistencia de Datos", style="rounded", direction=b"TB")
diagram += MySQL("MySQL Database", style="rounded")
diagram += Cloud("Aurora", style="double")
diagram += PHP("Migration Scripts", style="rounded")

# --- Configuración y Infraestructura ---
diagram += Cloud("Infraestructura y Seguridad", style="rounded", direction=b"TB")
diagram += Cloud("Git Repository", style="rounded")
diagram += PHP("config/database.php", style="rounded")
diagram += PHP("config/routes.php", style="rounded")
diagram += PHP("config/form_validation.php", style="rounded")
diagram += Cloud("IAM", style="rounded")

# --- Conexiones y Flujos ---
# Usuario -> CloudFront -> index.php
diagram += Airflow("Usuario", style="rounded")
diagram += Airflow("CloudFront", style="rounded")
diagram += Airflow("index.php", style="rounded")

# index.php -> Controllers
diagram += Airflow("index.php", style="rounded")
diagram += Airflow("ctusuario.php", style="rounded")

# Controllers -> Facade -> Business
diagram += Airflow("ctusuario.php", style="rounded")
diagram += Airflow("ctusuarioFacade", style="rounded")
diagram += Airflow("Business Logic", style="rounded")

# Facade -> DAO/ORM/DB
diagram += Airflow("ctusuarioFacade", style="rounded")
diagram += Airflow("DAO Layer", style="rounded")
diagram += Airflow("Doctrine ORM", style="rounded")
diagram += Airflow("ActiveRecord", style="rounded")

# DAO -> DB
diagram += Airflow("DAO Layer", style="rounded")
diagram += Airflow("MySQL", style="rounded")

# Assets
diagram += Airflow("price_format.js", style="rounded")
diagram += Airflow("jQuery", style="rounded")
diagram += Airflow("Assets (CDN)", style="rounded")

# Security & Config
diagram += Airflow("IAM")
diagram += Airflow("config/database.php", style="rounded")
diagram += Airflow("config/routes.php", style="rounded")
diagram += Airflow("form_validation.php", style="rounded")

# VCS
diagram += Airflow("Git Repository", style="rounded")

# Save and render
diagram.render()