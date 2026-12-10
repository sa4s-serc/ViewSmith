from diagrams import Cluster, Diagram, Direction
from diagrams.onprem.client import Client
from diagrams.onprem.webserver import Nginx, Http
from diagrams.onprem.database import PostgreSQL, Redis
from diagrams.onprem.queue import Kafka, Rabbitmq
from diagrams.onprem.security import Firewall, WAF
from diagrams.generic.framework import Flask, Django
from diagrams.generic.cloud import S3
from diagrams.generic.os import Linux
from diagrams import Box
from diagrams.programming.language import Python
from diagrams.programming.framework import K8S
from diagrams.onprem.network import DNS, Internet
from diagrams.onprem.iac import Terraform
from diagrams.onprem.monitoring import Prometheus, Sentry
from diagrams.onprem.iac import Ansible
from diagrams.onprem.iac import Pulumi
from diagrams.onprem.iac import Chef
from diagrams.onprem.iac import Terraform

with Diagram("Facebook Clone - Clean Architecture View", show=False, title="Facebook Clone Architecture: Clean Architecture View", direction=Direction.TOP_BOTTOM):
    
    # --- External World ---
    with Cluster("External World", "External Systems"):
        BackendAPI = Http("Backend REST API")
        DatabaseBackend = PostgreSQL("PostgreSQL")
        Cache = Redis("Redis")
        FileStorage = S3("S3 Storage")
        PushService = Http("Firebase Push")
        Internet = Internet()
        DNS = DNS()

    # --- Presentation Layer (Outer Circle) ---
    with Cluster("Presentation Layer (UI & Interaction)", "Presentation"):
        with Box("State Management", "BLoC Pattern"):
            LanguageBloc = Python("LanguageBloc")
            InitialBloc = Python("InitialBloc")
            LoginBloc = Python("LoginBloc")
            LanguageBloc
            InitialBloc
            LoginBloc
        
        with Box("Screens & Widgets", "UI Components"):
            LoginScreen = Python("LoginScreen")
            HomeScreen = Python("HomeScreen")
            MenuScreen = Python("MenuScreen")
            AccountScreen = Python("AccountScreen")
            LoginScreen
            HomeScreen
            MenuScreen
            AccountScreen
        
        with Box("Routing", "Named Routes"):
            Router = Python("Get Router")
            Router

    # --- Data Layer (Middle Circle) ---
    with Cluster("Data Layer (Data Access & Persistence)", "Data"):
        with Box("Concrete Repositories", "Implementations"):
            AppRepositoryImpl = Python("AppRepositoryImpl")
            UserRepositoryImpl = Python("UserRepositoryImpl")
            AppRepositoryImpl
            UserRepositoryImpl

        with Box("Data Sources", "Local & Remote"):
            LocalSource = Http("SharedPrefs/SecureStorage")
            RemoteSource = Http("CustomHttpClient")
            LocalSource
            RemoteSource

        with Box("Source Factory", "BindingDataSourceFactory"):
            DataSourceFactory = Python("DataSourceFactory")
            DataSourceFactory

    # --- Domain Layer (Inner Circle) ---
    with Cluster("Domain Layer (Core Business Logic)", "Domain"):
        with Box("Entities", "Immutable Objects"):
            UserModelEntity = Python("UserModelEntity")
            LoginModelEntity = Python("LoginModelEntity")
            UserModelEntity
            LoginModelEntity
        
        with Box("Repositories (Abstract)", "Interfaces"):
            AppRepositoryInterface = Http("AppRepositoryInterface")
            UserRepositoryInterface = Http("UserRepositoryInterface")
            AppRepositoryInterface
            UserRepositoryInterface

        with Box("Use Cases", "Pure Business Logic"):
            LoginUseCase = Python("LoginUseCase")
            CheckBindStatusUseCase = Python("CheckBindStatusUseCase")
            LoginUseCase
            CheckBindStatusUseCase

    # --- Infrastructure & Cross-Cutting Concerns ---
    with Cluster("Infrastructure & Utilities", "Infrastructure"):
        with Box("Dependency Injection", "Service Locator"):
            DIContainer = Python("InjectionContainer")
            DIContainer
        
        with Box("Error Handling", "Sentry & Either Pattern"):
            EitherPattern = Python("Either Pattern")
            Sentry = Sentry("Sentry")
            EitherPattern
            Sentry

        with Box("Networking", "Dio & Connectors"):
            DioClient = Http("Dio Client")
            RetryLogic = Http("Http Retrier")
            DioClient
            RetryLogic
        
        with Box("Localization", "Translations"):
            LangSupport = Http("EN/ID Translations")
            LangSupport

        with Box("Device Features", "Platform Specific"):
            FCM = Http("Firebase Cloud Messaging")
            Connectivity = Http("Connectivity Package")
            FCM
            Connectivity

    # --- Connections ---
    
    # Domain to Data
    LoginUseCase >> UserRepositoryInterface
    CheckBindStatusUseCase >> UserRepositoryInterface
    AppRepositoryInterface >> AppRepositoryImpl
    UserRepositoryInterface >> UserRepositoryImpl
    DataSourceFactory >> LocalSource
    DataSourceFactory >> RemoteSource

    # Data to Presentation
    LoginScreen >> LoginBloc
    HomeScreen >> LanguageBloc
    InitialBloc >> DataSourceFactory

    # Presentation to Domain (via DI)
    LoginBloc >> LoginUseCase
    LanguageBloc >> CheckBindStatusUseCase

    # DI to Layers
    DIContainer >> AppRepositoryImpl
    DIContainer >> UserRepositoryImpl
    DIContainer >> DataSourceFactory
    DIContainer >> LanguageBloc
    DIContainer >> LoginBloc

    # Data to External
    DataSourceFactory >> BackendAPI
    DataSourceFactory >> DatabaseBackend
    DataSourceFactory >> Cache
    DataSourceFactory >> FileStorage
    DataSourceFactory >> PushService

    # External to Data
    BackendAPI >> DataSourceFactory
    Cache >> DataSourceFactory
    PushService >> DataSourceFactory

    # Cross-cutting
    Sentry >> BackendAPI
    EitherPattern >> LoginUseCase
    EitherPattern >> CheckBindStatusUseCase
    DioClient >> BackendAPI
    DioClient >> Cache
    DioClient >> FileStorage
    FCM >> PushService
    Connectivity >> DataSourceFactory
    LangSupport >> LoginBloc

    # Internet & DNS (Flavoring)
    Internet >> BackendAPI
    DNS >> BackendAPI