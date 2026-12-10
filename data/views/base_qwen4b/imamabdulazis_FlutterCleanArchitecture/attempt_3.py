from diagrams import Cloud, Shape, Node, Edge
from diagrams.aws.general import Client, Server, InternetGateway
from diagrams.programming.framework import Flutter, Dart, FlutterPlatform
from diagrams.programming.flowchart import InputOutput, Output, StartEnd
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.auth import Boundary, SingleSignOn
from diagrams.generic.os import Android
from diagrams.saas.cdn import Cloudflare
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL
from diagrams.onprem.iac import Terraform
from diagrams.onprem.vcs import Github
from diagrams.programming.language import Dart as DartLang
from diagrams.custom import Custom
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Success, Failure

# Define the main application node
flutter_app = Node("imamabdulazis_FlutterCleanArchitecture", shape="App", color="#02569B", fill_color="#02569B")

# Define Clean Architecture Layers
domain_layer = Node("Domain Layer", shape="Box", color="#FFF9C4", fill_color="#FFF9C4", style="dashed")
data_layer = Node("Data Layer", shape="Box", color="#E1F5FE", fill_color="#E1F5FE", style="dashed")
presentation_layer = Node("Presentation Layer", shape="Box", color="#F8BBD0", fill_color="#F8BBD0", style="dashed")

# Domain Layer Components (Pure Business Logic)
entities = Node("Entities | Data Models", shape="Box", color="#FFF9C4", fill_color="#FFF9C4", style="dashed")
repositories = Node("Repositories | Abstractions", shape="Box", color="#FFF9C4", fill_color="#FFF9C4", style="dashed")
usecases = Node("UseCases | Stream<Either<Failure, T>>", shape="Box", color="#FFF9C4", fill_color="#FFF9C4", style="dashed")

# Data Layer Components
datasources = Node("DataSources | Interfaces", shape="Box", color="#E1F5FE", fill_color="#E1F5FE", style="dashed")
implementations = Node("Implementation | Dio, SharedPreferences, MethodChannel", shape="Box", color="#E1F5FE", fill_color="#E1F5FE", style="dashed")
local_storage = Node("Local Storage | SharedPreferences, FlutterSecureStorage", shape="Box", color="#E1F5FE", fill_color="#E1F5FE", style="dashed")
network = Node("Network | Dio with Interceptors", shape="Box", color="#E1F5FE", fill_color="#E1F5FE", style="dashed")
mock_data = Node("Mock Data | binding/cache/dummy.dart", shape="Box", color="#E1F5FE", fill_color="#E1F5FE", style="dashed")

# Presentation Layer Components
screens = Node("Screens | Login, Home, Feed", shape="Box", color="#F8BBD0", fill_color="#F8BBD0", style="dashed")
bloc = Node("Flutter Bloc | Cubit/Event/State", shape="Box", color="#F8BBD0", fill_color="#F8BBD0", style="dashed")
di_container = Node("DI Container | Wiring up dependencies", shape="Box", color="#F8BBD0", fill_color="#F8BBD0", style="dashed")

# External Dependencies
db = Node("Database", shape="Database", color="#26A69A", fill_color="#26A69A")
cache = Node("Cache | Redis/Memcached", shape="Cache", color="#FFEB3B", fill_color="#FFEB3B")
external_api = Node("External APIs", shape="Server", color="#607D8B", fill_color="#607D8B")
logging = Node("Observability | Sentry/Logs", shape="Monitor", color="#FF9800", fill_color="#FF9800")
security = Node("FlutterSecureStorage", shape="Lock", color="#9C27B0", fill_color="#9C27B0")
sentry = Node("Sentry Integration", shape="Monitor", color="#FF9800", fill_color="#FF9800")
i18n = Node("Localization | i18n", shape="Box", color="#42A5F5", fill_color="#42A5F5", style="dashed")
notifications = Node("Notifications | FCM", shape="Cloud", color="#9C27B0", fill_color="#9C27B0", style="dashed")

# Flavor Management
flavor_channel = Node("MethodChannel (Flavor Selection)", shape="InputOutput", color="#FFC107", fill_color="#FFC107", style="dashed")
base_url_config = Node("Base URL Config", shape="Box", color="#FFC107", fill_color="#FFC107", style="dashed")

# Edges in Domain Layer
Edge(domain_layer, entities, style="dashed", label="Entities")
Edge(domain_layer, repositories, style="dashed", label="Repositories")
Edge(domain_layer, usecases, style="dashed", label="UseCases")
Edge(entities, repositories, direction="both", style="dashed", label="Dependency on Domain")
Edge(repositories, usecases, direction="both", style="dashed", label="Repository Interface")

# Edges in Data Layer
Edge(data_layer, datasources, style="dashed", label="DataSources Interface")
Edge(datasources, implementations, direction="both", style="dashed", label="Implementations")
Edge(implementations, local_storage, direction="both", style="dashed", label="Local Storage")
Edge(implementations, network, direction="both", style="dashed", label="Network Layer")
Edge(implementations, mock_data, direction="both", style="dashed", label="Mock Data")
Edge(local_storage, security, direction="both", label="Secure Storage")
Edge(network, external_api, direction="both", label="HTTP Requests")
Edge(network, db, direction="both", label="Database Access")
Edge(network, cache, direction="both", label="Cache Access")

# Edges in Presentation Layer
Edge(presentation_layer, screens, direction="both", style="dashed", label="Screens")
Edge(presentation_layer, bloc, direction="both", style="dashed", label="State Management")
Edge(presentation_layer, di_container, direction="both", style="dashed", label="Dependency Injection")
Edge(screens, bloc, direction="both", style="dashed", label="Event/State")
Edge(bloc, di_container, direction="both", style="dashed", label="Repository Impl")

# Cross-Layer Connections (Strict Dependency Flow)
Edge(usecases, datasources, direction="both", style="dashed", label="Use Case -> DataSource")
Edge(bloc, implementations, direction="both", label="Bloc -> Repository Impl")
Edge(di_container, domain_layer, direction="both", style="dashed", label="DI Container")
Edge(di_container, data_layer, direction="both", style="dashed", label="DI Container")

# External Connections
Edge(flavor_channel, base_url_config, label="Flavor Config")
Edge(base_url_config, network, label="Flavor Specific URL")
Edge(sentry, usecases, direction="both", label="Error Tracking via dartz/Sentry")
Edge(screens, logging, direction="both", label="Error Reporting")
Edge(bloc, i18n, direction="both", label="Language State")
Edge(notifications, flutter_app, label="FCM Pushes")

# Styling
Cloud().set_style("cloud", fill_color="white")
Edge(domain_layer, usecases, style="dashed", label="Pure Business Logic")
Edge(datasources, implementations, style="dashed", label="Dependency on Domain")