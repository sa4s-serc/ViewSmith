import diagrams.programming.framework as fw
from diagrams.programming.language import Kotlin
from diagrams.programming.language import Json
from diagrams.programming.factory import Subsystem
from diagrams.programming.factory import Component
from diagrams.generic.network import Client
from diagrams.generic.network import Server
from diagrams.programming.system import Controller
from diagrams.programming.system import Service
from diagrams.generic.database import Database

# Define Nodes based on Clean Architecture & MVI structure
# Presentation Layer (MVI + Jetpack Compose)
app = Client("Android App (EmoMemo)")
ui_layer = Subsystem("Presentation Layer (Compose/MVI)")
text_editor = Component("Custom Text Editor (Submodule)")
koin_di = Component("Koin DI Container")

# Domain Layer (Pure Logic)
domain_layer = Subsystem("Domain Layer (UseCases)")
domain_repo = Component("Domain Repository Interface")
create_memo = Component("CreateMemoUseCase")
update_memo = Component("UpdateMemoUseCase")

# Data Layer (Persistence)
data_layer = Subsystem("Data Layer (Repo/DAO)")
room_db = Database("Room SQLite DB")
data_repo_impl = Component("Data Repository Impl")

# Shared Layer
shared_atoms = Component("Shared Atoms/UI Primitives")

# Define Relationships
# App initiates flow, UI layer handles state management (MVI)
app --> ui_layer
ui_layer --> koin_di
ui_layer --> text_editor

# UI Layer communicates with Domain via UseCases (Interface separation)
ui_layer --> domain_repo
domain_repo --> create_memo
domain_repo --> update_memo

# Domain Layer depends on Data Layer
domain_repo --> data_repo_impl
data_repo_impl --> room_db
data_repo_impl --> shared_atoms

# Koin DI binds all layers
koin_di --> domain_repo
koin_di --> data_repo_impl
koin_di --> ui_layer

# Configure Diagram Styling
graph(
    "EmoMemo: Clean Architecture & MVI View",
    app,
    ui_layer,
    text_editor,
    koin_di,
    domain_layer,
    domain_repo,
    create_memo,
    update_memo,
    data_layer,
    room_db,
    data_repo_impl,
    shared_atoms,
    app.label="Android Client",
    ui_layer.label="Presentation (MVI)",
    text_editor.label="Text Editor Submodule",
    koin_di.label="Koin DI",
    domain_layer.label="Domain (UseCases)",
    domain_repo.label="Domain Repo Interface",
    create_memo.label="CreateMemoUseCase",
    update_memo.label="UpdateMemoUseCase",
    data_layer.label="Data Layer",
    room_db.label="Room SQLite",
    data_repo_impl.label="Data Repo Impl",
    shared_atoms.label="Shared Atoms",
    edge_style="solid",
    node_color="#ffffff",
    node_shape="box",
    font_color="#000000",
    font_size=12,
    bgcolor="white",
    # Specific styling for framework components
    ui_layer.style=Subsystem(),
    domain_layer.style=Subsystem(),
    data_layer.style=Subsystem(),
    app.style=Client(),
    domain_repo.style=Component(),
    data_repo_impl.style=Component(),
    room_db.style="database"
)