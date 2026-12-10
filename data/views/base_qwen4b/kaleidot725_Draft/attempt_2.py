import diagrams.programming.framework as fw
from diagrams.generic.file import Database
from diagrams.programming.framework import Spring
from diagrams.programming.framework import Model
from diagrams.programming.framework import View
from diagrams.programming.framework import Interface
from diagrams.programming.framework import UseCase
from diagrams.programming.system import Client
from diagrams.programming.system import Server
from diagrams.programming.language import Kotlin
from diagrams.programming.language import Css
from diagrams.generic.network import Service
from diagrams.programming.language import Java
from diagrams.programming.language import Json
from diagrams.programming.language import C
from diagrams.programming.language import Cpp

# Define nodes
app = fw.Client("EmoMemo App (Android)")
domain_layer = fw.UseCase("Domain Layer (UseCases)")
data_layer = fw.UseCase("Data Layer (Repository/DAO)")
text_editor = fw.Client("Text Editor Submodule")
ui_layer = fw.View("UI Layer (Compose/MVI)")
shared = fw.UseCase("Shared Atoms/Primitives")
database = Database("Room SQLite")
koin_di = fw.UseCase("Koin DI Container")

# Define relationships
# App connects to UI Layer
app --> ui_layer
# UI Layer uses View and Interface for MVI
ui_layer --> View("State/View")
ui_layer --> Interface("Event/Interface")
# UI Layer and Domain communicate via UseCases
ui_layer --> domain_layer
# Domain Layer uses UseCases
domain_layer --> UseCase("CreateMemoUseCase")
domain_layer --> UseCase("UpdateMemoUseCase")
# Domain Layer depends on Data Layer
domain_layer --> data_layer
# Data Layer uses Repository
data_layer --> UseCase("GetMemoRepository")
# Data Layer interacts with Database
data_layer --> database
data_layer -.-> shared
# Text Editor is integrated into UI
ui_layer --> text_editor
# Shared Atoms are used by UI
ui_layer --> shared
# Koin DI provides the binding for all layers
domain_layer --> koin_di
data_layer --> koin_di
ui_layer --> koin_di

# Configure diagram
graph(
    "EmoMemo - Clean Architecture & MVI View",
    app,
    ui_layer,
    domain_layer,
    data_layer,
    text_editor,
    shared,
    database,
    koin_di,
    app.label="Android Client",
    ui_layer.label="UI Layer (Compose + MVI)",
    domain_layer.label="Domain Layer (UseCases)",
    data_layer.label="Data Layer (Repo Pattern)",
    text_editor.label="Submodule (Editor)",
    shared.label="Shared Atoms",
    database.label="Room SQLite",
    koin_di.label="Koin DI",
    edge_style="solid",
    node_color="#e3f2fd",
    node_shape="box",
    font_color="#0d47a1",
    font_size=12,
    node_font_size=10,
    bgcolor="white",
    # Style specific nodes based on layer
    ui_layer.style=fw.View(),
    domain_layer.style=fw.UseCase(),
    data_layer.style=fw.UseCase(),
    app.style=fw.Client(),
    db_style="database",
    text_editor.style=fw.Client()
)