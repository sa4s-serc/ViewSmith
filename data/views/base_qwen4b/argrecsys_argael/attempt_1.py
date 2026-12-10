from diagrams import Clusters, Cloud, Database, Code, Rectangle, EdgeStyle
from diagrams.aws.general import Client, Server
from diagrams.programming.language import Java
from diagrams.programming.framework import Spring
from diagrams.onprem.queue import RabbitMQ
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.onprem.database import MySQL
from diagrams.onprem.storage import S3
from diagrams.programming.framework import Angular
from diagrams.onprem.iac import Terraform
from diagrams.onprem.vcs import Github

# Define the diagram title and style
diagram = "ARGAEL: Argumentative Annotation Tool Architecture"

# Create a main container for the desktop application
app_container = Clusters("ARGAEL Application (Desktop)", style="box")

# UI Layer Components
ui_form = Rectangle("ArgaelForm.java (.form)", color="#f0f0f0", fill_color="#e0e0e0")
data_table = Rectangle("Annotation Table (JTable)", color="#f0f0f0", fill_color="#e0e0e0")
preview_pane = Rectangle("Context Preview (JPanel)", color="#f0f0f0", fill_color="#e0e0e0")
toolbar = Rectangle("Toolbar Controls", color="#f0f0f0", fill_color="#e0e0e0")
arg_model = Rectangle("ArgumentModel (Domain)", color="#f0f0f0", fill_color="#d4e157") # Yellowish for domain

# Core Logic Components
controller = Code("ArgaelForm.java", label="Controller")
data_manager = Code("DataManager.java", label="Data Access")
report_formatter = Code("ReportFormatter.java", label="Report Gen")

# Configuration
config_file = Cloud("params.json", color="#ffeb3b", fill_color="#fff176")
users_file = Cloud("users.txt", color="#ffeb3b", fill_color="#fff176")

# Data Layer Components
jsonl_source = Database("proposals/*.jsonl", color="#64b5f6", fill_color="#bbdefb")
csv_hierarchy = Database("comment_hierarchy.csv", color="#64b5f6", fill_color="#bbdefb")
html_templates = Cloud("resources/views/*.html", color="#9c27b0", fill_color="#e1bee7")

# External Systems
git_repo = Cloud("Github Repository", color="#5c6bc0", fill_color="#e8eaf6")
decide_madrid = Cloud("Decide Madrid Platform", color="#4caf50", fill_color="#c8e6c9")

# Connections within App
app_container += [
    data_table >> EdgeStyle("simple"),
    preview_pane >> EdgeStyle("simple"),
    arg_model >> EdgeStyle("simple"),
    controller >> EdgeStyle("simple"),
    data_manager >> EdgeStyle("simple"),
    report_formatter >> EdgeStyle("simple"),
    config_file >> EdgeStyle("simple"),
    users_file >> EdgeStyle("simple"),
    jsonl_source >> EdgeStyle("simple"),
    csv_hierarchy >> EdgeStyle("simple"),
    html_templates >> EdgeStyle("simple"),
    git_repo >> EdgeStyle("simple"),
    decide_madrid >> EdgeStyle("simple"),
    ui_form >> EdgeStyle("simple")
]

# Connections between Layers
# UI to Controller
app_container += [
    ui_form >> EdgeStyle("simple"),
    data_table >> EdgeStyle("simple"),
    preview_pane >> EdgeStyle("simple"),
    toolbar >> EdgeStyle("simple"),
    arg_model >> EdgeStyle("simple"),
    controller >> EdgeStyle("simple"),
    data_manager >> EdgeStyle("simple"),
    report_formatter >> EdgeStyle("simple"),
    config_file >> EdgeStyle("simple"),
    users_file >> EdgeStyle("simple"),
    jsonl_source >> EdgeStyle("simple"),
    csv_hierarchy >> EdgeStyle("simple"),
    html_templates >> EdgeStyle("simple"),
    git_repo >> EdgeStyle("simple"),
    decide_madrid >> EdgeStyle("simple"),
    ui_form >> EdgeStyle("simple")
]

# Final Diagram Assembly
final_diagram = Clusters("ARGAEL Application (Desktop)", [
    [
        data_table,
        preview_pane,
        toolbar,
        ui_form
    ],
    [
        arg_model,
        controller,
        data_manager,
        report_formatter
    ],
    [
        config_file,
        users_file,
        jsonl_source,
        csv_hierarchy,
        html_templates
    ],
    [
        git_repo,
        decide_madrid
    ]
])

# Final output
print(final_diagram)