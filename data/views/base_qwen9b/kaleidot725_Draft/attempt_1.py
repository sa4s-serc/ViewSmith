from diagrams import Diagram, Cluster
from diagrams.programming.language import Kotlin, Python
from diagrams.programming.framework import Compose
from diagrams.onprem.mobile import Android
from diagrams.onprem.database import Database
from diagrams.onprem.queue import Kafka
from diagrams.onprem.security import Firewall
from diagrams.generic.application import Application
from diagrams.generic.network import Http, Api

# Set diagram options
with Diagram("Draft (EmoMemo) Android Application Architecture", show=False, direction="TB"):

    # Application Entry and DI
    with Cluster("App Module (UI Layer)"):
        Android("EmomemoApp") >> Compose("Koin DI Init") >> Kafka("Orbit MVI Bus")
        Compose("Navigation Graph")
        Compose("Main Drawer")
        Compose("Memo List (Grid)")
        Compose("Memo Detail Page")
        Compose("Bottom Sheet")
        Compose("Dialog")
        Http("Compose UI")

    # Business Logic Layer
    with Cluster("Domain Module (Business Logic)"):
        Application("Use Cases")
        Application("State Management (MVI)")
        Application("Side Effects")
        Application("Intent Handling")
        
        # Core Logic Examples
        Application("DeleteNotebookUseCase")
        Application("Memo CRUD Logic")
        
        Http("Pure Kotlin Logic")

    # Data Persistence Layer
    with Cluster("Data Module (Persistence)"):
        Database("AppDatabase (Room)")
        Database("MemoDao")
        Database("NotebookDao")
        Http("Repository Interface")
        
        # Data Flow to DB
        Database("SQL Queries (Flow)")
        Database("Sample Data")

    # External Dependencies & Security
    with Cluster("External & Security"):
        Api("Speech Recognition API")
        Firewall("RECORD_AUDIO Permission")
        Firewall("INTERNET Permission")
        Api("Localization (EN/JA)")

    # Define Connections
    # Navigation Flow
    Android("EmomemoApp") >> Kafka("Orbit MVI Bus")
    Kafka("Orbit MVI Bus") >> Application("Use Cases") >> Database("Repository Interface")
    
    # UI to Logic
    Compose("Memo Detail Page") >> Kafka("Orbit MVI Bus")
    Compose("Memo List") >> Kafka("Orbit MVI Bus")
    
    # Logic to Data
    Application("Use Cases") >> Database("Repository Interface") >> Database("AppDatabase (Room)")
    
    # Security & Permissions
    Android("EmomemoApp") >> Firewall("Permissions Check")
    Firewall("Permissions Check") >> Api("Speech Recognition API")
    
    # MVI Pattern Flow
    Application("Intent Handling") << Http("Compose UI")
    Application("Side Effects") >> Http("Compose UI")
    Application("State Management (MVI)") >> Http("Compose UI")

    # Styling
    Application("Use Cases").class_attr("collapse", "UseCases")
    Database("AppDatabase (Room)").class_attr("collapse", "RoomDB")
    Compose("Memo Detail Page").class_attr("collapse", "DetailScreen")