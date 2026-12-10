import diagrams.generic.os as generic
from diagrams.programming.framework import Spring
from diagrams.programming.framework import Angular
from diagrams.programming.language import Kotlin
from diagrams.programming.language import Kotlin
from diagrams.programming.language import Javascript
from diagrams.programming.language import CSS
from diagrams.programming.language import Java
from diagrams.programming.language import Json
from diagrams.generic.file import Database
from diagrams.programming.language import Python
from diagrams.programming.language import Dart

# Define nodes
app = generic.Android("EmoMemo App")
ui = Angular("Presentation Layer (UI)")
viewmodel = Spring("View Models (MVI)")
domain = Spring("Domain Layer (UseCases)")
repository = Spring("Repository Layer")
dao = Spring("Data Access Objects")
database = Database("Room SQLite")
text_editor = generic.Android("Custom Text Editor (Submodule)")
atoms = generic.Android("Shared Atoms")

# Define relationships
app --> ui
ui --> viewmodel
viewmodel --> domain
domain --> repository
repository --> dao
dao --> database
ui --> text_editor
repository -.-> text_editor
ui --> atoms

# Configure diagram
graph(
    "EmoMemo - Architectural View (MVI & Clean Architecture)",
    app,
    ui,
    viewmodel,
    domain,
    repository,
    dao,
    database,
    text_editor,
    atoms,
    app.label="Entry Point",
    ui.label="Jetpack Compose UI",
    viewmodel.label="MVI ViewModels",
    domain.label="UseCases",
    repository.label="Repository Pattern",
    dao.label="DAOs & Entities",
    database.label="SQLite Database",
    text_editor.label="Submodule Editor",
    atoms.label="Shared UI Primitives",
    edge_style="solid",
    node_color="lightblue",
    node_shape="box",
    font_color="black",
    font_size=12,
    node_font_size=10
)