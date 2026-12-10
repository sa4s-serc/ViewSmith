from diagrams import CLD, Cloud, Node, Shape, Edge
from diagrams.aws.general import Client, Server
from diagrams.programming.framework import Flutter, Dart
from diagrams.programming.flowchart import InputOutput, Output, StartEnd
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.auth import Boundary, SingleSignOn
from diagrams.generic.os import Android
from diagrams.saas.cdn import Cloudflare
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL
from diagrams.onprem.iac import Terraform
from diagrams.onprem.vcs import Github

# Define nodes
app = Node("Flutter Application", shape="App", color="#02569B")
domain = Node("Domain Layer", shape="Box", color="#FFE0B2")
data = Node("Data Layer", shape="Box", color="#B2EBF2")
presentation = Node("Presentation Layer", shape="Box", color="#F8BBD0")

# Layer components
entities = Node("Entities", shape="Box", color="#FFF9C4")
repositories = Node("Repositories", shape="Box", color="#FFF9C4")
usecases = Node("UseCases", shape="Box", color="#FFF9C4")

datasources = Node("DataSources", shape="Box", color="#E1F5FE")
implementations = Node("Implementations", shape="Box", color="#E1F5FE")
local_storage = Node("SharedPreferences/SecureStorage", shape="Box", color="#E1F5FE")
network = Node("Dio HTTP Client", shape="Box", color="#E1F5FE")
mock_data = Node("Mock Data", shape="Box", color="#E1F5FE")

screens = Node("Screens", shape="Box", color="#F8BBD0")
bloc = Node("flutter_bloc (Cubit/Event/State)", shape="Box", color="#F8BBD0")
di_container = Node("DI Container (get_it)", shape="Box", color="#F8BBD0")

# External dependencies
db = Node("MongoDB/PostgreSQL", shape="Database", color="#26A69A")
cache = Node("Redis/Memcached (Optional)", shape="Cache", color="#FFEB3B")
external_api = Node("External APIs", shape="Server", color="#607D8B")
logging = Node("Sentry/Log", shape="Monitor", color="#FF9800")
security = Node("FlutterSecureStorage", shape="Lock", color="#9C27B0")

# Lifecycle
dev_mode = Node("Development/Staging", shape="Circle", color="#FF5722")
prod_mode = Node("Production", shape="Circle", color="#2196F3")
flavor_selection = Node("MethodChannel (Flavor Selection)", shape="InputOutput", color="#FFC107")

# Edges
# Domain Layer
domain_entities = Node("Entities | Data Models")
domain_repos = Node("Repositories | Abstractions")
domain_uses = Node("UseCases | Stream<Either<Failure, T>>")

Edge(domain, domain_entities, style="dashed")
Edge(domain, domain_repos, style="dashed")
Edge(domain, domain_uses, style="dashed")

Edge(domain_entities, domain_repos, direction="both", style="dashed")
Edge(domain_repos, domain_uses, direction="both", style="dashed")

# Data Layer
data_sources = Node("DataSources | Interfaces")
data_impls = Node("Implementation | Dio, SharedPreferences, MethodChannel")
data_local = Node("Local Storage | SharedPreferences, FlutterSecureStorage")
data_network = Node("Network | Dio with Interceptors")
data_mock = Node("Mock Data | binding/cache/dummy.dart")

Edge(data_sources, data_impls, direction="both", style="dashed")
Edge(data_impls, data_local, direction="both", style="dashed")
Edge(data_impls, data_network, direction="both", style="dashed")
Edge(data_impls, data_mock, direction="both", style="dashed")

Edge(data_sources, data_impls, style="dashed")

# Presentation Layer
presentation_screens = Node("Screens | Login, Home, Feed")
presentation_bloc = Node("flutter_bloc | Cubit/Event/State")
presentation_di = Node("DI Container | Wiring up dependencies")

Edge(presentation, presentation_screens, direction="both", style="dashed")
Edge(presentation, presentation_bloc, direction="both", style="dashed")
Edge(presentation, presentation_di, direction="both", style="dashed")

Edge(presentation_screens, presentation_bloc, direction="both", style="dashed")
Edge(presentation_bloc, presentation_di, direction="both", style="dashed")

# External Connections
Edge(domain_uses, data_sources, direction="both", style="dashed", label="Repository Interface")
Edge(presentation_bloc, data_impls, direction="both", label="Repository Implementation")
Edge(presentation_di, domain, direction="both", style="dashed")
Edge(presentation_di, data_impls, direction="both", style="dashed")

# Infrastructure
Edge(flavor_selection, dev_mode, label="Dev/Staging")
Edge(flavor_selection, prod_mode, label="Production")
Edge(dev_mode, data_network, label="Dio Interceptors (Token, Retry)")
Edge(prod_mode, data_network, label="Production URL")

Edge(data_network, external_api, label="HTTP Requests")
Edge(data_impls, local_storage, label="Secure Storage")
Edge(data_impls, db, label="Database Access")
Edge(data_impls, cache, label="Cache")

# Security and Observability
Edge(data_impls, security, label="Token Injection")
Edge(domain_uses, logging, label="Error Tracking via dartz/Sentry")
Edge(presentation, logging, label="Error Reporting")

# Styling
Cloud().set_style("cloud", fill_color="white")
Edge(domain, usecases, style="dashed", label="Pure Business Logic")
Edge(data_sources, data_impls, style="dashed", label="Dependency on Domain")