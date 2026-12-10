from diagrams import Diagram, Cluster
from diagrams.programming.mobile import Android
from diagrams.onprem.iac import Docker, DockerCompose
from diagrams.onprem.network import MailHog, Postfix
from diagrams.onprem.security import CertificateAuthority
from diagrams.onprem.storage import OwnCloud
from diagrams.onprem.database import CouchDB
from diagrams.programming.flowchart import StartEnd, Parallel
from diagrams.programming.flowchart import Condition
from diagrams.programming.flowchart import DataStore
from diagrams.programming.framework import EventBus
from diagrams.onprem.iac import Ansible
from diagrams.onprem.ci import Jenkins
from diagrams.programming.language import Kotlin
from diagrams.programming.language import Java
from diagrams.generic.place import Datacenter
from diagrams.programming.flowchart import Action

# Set diagram options
with Diagram("Mendhak GPS Logger Architecture", show=False, direction="TB"):
    
    # --- Core Application Layer ---
    app_cluster = Cluster("Android Application", style="filled", fill="gray20", stroke="gray", color="black")
    with app_cluster:
        main_activity = Android("GPS Main Activity")
        gps_service = Android("GpsLoggingService (Foreground)")
        ui_fragments = Parallel("UI Fragments", style="filled", fill="white", stroke="black", color="black")
        settings_ui = Android("PreferenceFragmentCompat")
        map_view = Android("Map Fragment")
        log_view = Android("Log Fragment")

    # --- Data & Logic Layer ---
    logic_cluster = Cluster("Data & Logic Layer", style="filled", fill="gray30", stroke="gray", color="black")
    with logic_cluster:
        event_bus = EventBus("GreenRobot EventBus")
        location_providers = Parallel("Location Providers", style="filled", fill="white", stroke="black", color="black")
        gnss_provider = Action("GNSS Provider")
        network_provider = Action("Network/Cellular Provider")
        passive_listener = Action("Passive Listener")
        
        filter_engine = Action("Rule-Based Filtering Engine")
        temporal_filter = Condition("Temporal Filter")
        spatial_filter = Condition("Spatial Filter")
        quality_filter = Condition("Quality Filter")
        
        logger_factory = Action("FileLoggerFactory (Strategy)")
        gpx_logger = Action("GPX Logger")
        csv_logger = Action("CSV Logger")
        geojson_logger = Action("GeoJSON Logger")
        
        session_singleton = DataStore("Session (Singleton)")
        preference_helper = DataStore("PreferenceHelper (Singleton)")

    # --- External Synchronization Layer (The "Sender" Layer) ---
    sync_cluster = Cluster("Synchronization Layer", style="filled", fill="gray40", stroke="gray", color="black")
    with sync_cluster:
        sender_factory = Action("SenderFactory (Strategy)")
        
        smtp_sender = Action("SMTP Sender (TLS/SSL)")
        ftp_sender = Action("FTP/FTPS Sender")
        sftp_sender = Action("SFTP Sender (JSch)")
        cloud_sender = Action("Cloud Storage (OAuth2)")
        webdav_sender = Action("WebDAV/OwnCloud")
        custom_api = Action("Custom URL API")
        
        work_manager = Action("WorkManager (Deferred Tasks)")
        conscrypt = Action("Conscrypt Provider")

    # --- Infrastructure & Testing Ecosystem ---
    infra_cluster = Cluster("Infrastructure as Code & Testing", style="filled", fill="gray50", stroke="gray", color="black")
    with infra_cluster:
        test_harness = DockerCompose("Test Harness Stack")
        mailhog = MailHog("MailHog")
        certs = CertificateAuthority("Snakeoil Certs")
        owncloud_server = OwnCloud("OwnCloud Server")
        postfix_server = Postfix("Postfix SMTP")
        pureftpd = Action("Pure-FTPd")
        ansible = Ansible("Ansible Controller")
        
        generate_pages = Action("Eleventy (SSG)")
        markdown_files = DataStore("Markdown Sources")
        html_output = DataStore("Generated HTML Pages")
        
        jenkins = Jenkins("CI/CD Pipeline")
        gradle = Action("Gradle 8.9 Build")

    # --- Connections ---
    
    # App Internal Flow
    main_activity >> event_bus
    gps_service >> event_bus
    ui_fragments << event_bus
    
    map_view << event_bus
    log_view << event_bus
    settings_ui << event_bus
    
    # Service Logic
    gps_service >> gnss_provider
    gps_service >> network_provider
    gps_service >> passive_listener
    
    location_providers >> event_bus
    
    # Filtering Pipeline
    event_bus >> filter_engine
    filter_engine >> temporal_filter
    filter_engine >> spatial_filter
    filter_engine >> quality_filter
    
    # Strategy Pattern: Logger
    filter_engine >> logger_factory
    logger_factory >> gpx_logger
    logger_factory >> csv_logger
    logger_factory >> geojson_logger
    
    logger_factory << session_singleton
    logger_factory << preference_helper
    
    # Strategy Pattern: Senders
    filter_engine >> sender_factory
    sender_factory >> smtp_sender
    sender_factory >> ftp_sender
    sender_factory >> sftp_sender
    sender_factory >> cloud_sender
    sender_factory >> webdav_sender
    sender_factory >> custom_api
    
    # Background Execution & Security
    smtp_sender >> work_manager
    ftp_sender >> work_manager
    sftp_sender >> work_manager
    work_manager >> conscrypt
    webdav_sender >> work_manager
    
    # UI Updates
    smtp_sender >> ui_fragments
    ftp_sender >> ui_fragments
    sftp_sender >> ui_fragments
    work_manager >> ui_fragments
    
    # Infrastructure & Testing
    test_harness >> mailhog
    test_harness >> certs
    test_harness >> owncloud_server
    test_harness >> postfix_server
    test_harness >> pureftpd
    ansible >> test_harness
    
    generate_pages >> markdown_files
    markdown_files >> generate_pages
    generate_pages >> html_output
    
    jenkins >> gradle
    gradle >> main_activity
    gradle >> test_harness
    gradle >> generate_pages