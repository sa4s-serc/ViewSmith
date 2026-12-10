from diagrams import Diagram, Cluster
from diagrams.programming.language import Kotlin
from diagrams.programming.framework import Compose, Jetpack
from diagrams.onprem.mobile import Android
from diagrams.onprem.database import Database
from diagrams.onprem.queue import Kafka
from diagrams.onprem.security import Firewall
from diagrams.generic.application import Application
from diagrams.generic.network import Http, Api

# Set diagram options
with Diagram("Draft (EmoMemo) Android Application Architecture", show=False, direction="TB"):

    # Application Entry and UI Layer
    with Cluster("App Module (UI Layer)", "Presentation Layer"):
        Android("EmomemoApp")
        Jetpack("Navigation Compose")
        Compose("MVI State Management")
        
        # UI Components
        Compose("Main Drawer")
        Compose("Memo List (Grid)")
        Compose("Memo Detail Page")
        Compose("Bottom Sheet")
        Compose("Dialog")
        
        # Localization
        Api("Localization (EN/JA)")
        
    # Business Logic Layer
    with Cluster("Domain Module (Business Logic)", "Business Logic Layer"):
        Application("Use Cases")
        Application("State Management (MVI)")
        Application("Side Effects")
        Application("Intent Handling")
        
        # Core Logic Examples
        Application("DeleteNotebookUseCase")
        Application("Memo CRUD Logic")
        
        Kotlin("Pure Business Logic")

    # Data Persistence Layer
    with Cluster("Data Module (Persistence)", "Data Layer"):
        Database("AppDatabase (Room)")
        Database("MemoDao")
        Database("NotebookDao")
        
        # Repositories
        Application("Repository Interface")
        
        # Data Flow to DB
        Database("SQL Queries (Flow)")
        Database("Sample Data")
        
        # DI
        Application("Koin Dependency Injection")

    # External Dependencies & Security
    with Cluster("External & Security", "External & Security"):
        Api("Speech Recognition API")
        Firewall("RECORD_AUDIO Permission")
        Firewall("INTERNET Permission")

    # Define Connections
    # Initialization Flow
    Android("EmomemoApp") >> Application("Koin Dependency Injection")
    
    # UI to Logic Flow (MVI)
    Compose("MVI State Management") >> Application("Intent Handling")
    Compose("Memo Detail Page") >> Application("Intent Handling")
    Compose("Memo List") >> Application("Intent Handling")
    
    # Logic to Data Flow
    Application("Use Cases") >> Application("Repository Interface") >> Database("AppDatabase (Room)")
    Application("Memo CRUD Logic") >> Database("MemoDao")
    
    # Data Flow (DAOs to DB)
    Database("MemoDao") >> Database("SQL Queries (Flow)")
    Database("NotebookDao") >> Database("SQL Queries (Flow)")
    
    # Logic to UI Flow (State Updates)
    Application("Side Effects") >> Compose("MVI State Management")
    Application("State Management (MVI)") >> Compose("Main Drawer")
    Application("State Management (MVI)") >> Compose("Memo List (Grid)")
    
    # Navigation Flow
    Jetpack("Navigation Compose") >> Compose("Main Drawer")
    Jetpack("Navigation Compose") >> Compose("Memo List (Grid)")
    
    # Permissions and External APIs
    Android("EmomemoApp") >> Firewall("Permissions Check")
    Firewall("Permissions Check") >> Api("Speech Recognition API")
    
    # MVI Pattern Flow
    Compose("MVI State Management") << Application("Intent Handling")
    Application("Side Effects") >> Compose("MVI State Management")
    Application("State Management (MVI)") >> Compose("MVI State Management")

    # Styling
    Application("Use Cases").class_attr("collapse", "UseCases")
    Database("AppDatabase (Room)").class_attr("collapse", "RoomDB")
    Compose("Memo Detail Page").class_attr("collapse", "DetailScreen")