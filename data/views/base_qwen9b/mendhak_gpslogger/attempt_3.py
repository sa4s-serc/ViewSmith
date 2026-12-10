from diagrams import Diagram, Cluster
from diagrams.programming.mobile import Android
from diagrams.onprem.iac import DockerCompose
from diagrams.onprem.network import MailHog, Postfix
from diagrams.onprem.storage import OwnCloud
from diagrams.onprem.database import CouchDB
from diagrams.programming.flowchart import StartEnd, Parallel, Action, Condition, DataStore
from diagrams.onprem.iac import Ansible
from diagrams.onprem.ci import Jenkins
from diagrams.generic.place import Datacenter
from diagrams.generic.network import Internet
from diagrams.generic.compute import Server
from diagrams.onprem.security import CertificateAuthority

# Set diagram options
with Diagram("Mendhak GPS Logger Architecture", show=False, direction="TB", ratio="compress"):
    
    # --- Infrastructure & Testing Ecosystem ---
    infra_cluster = Cluster("Infrastructure as Code & Testing", style="filled", fill="lightblue", stroke="blue", color="black")
    with infra_cluster:
        test_harness = DockerCompose("Test Harness Stack")
        mailhog = MailHog("MailHog")
        certs = CertificateAuthority("Snakeoil Certs")
        owncloud_server = OwnCloud("OwnCloud Server")
        postfix_server = Postfix("Postfix SMTP")
        pureftpd = Server("Pure-FTPd")
        
        generate_pages = Action("Eleventy (SSG)")
        markdown_files = DataStore("Markdown Sources")
        html_output = DataStore("Generated HTML Pages")
        
        jenkins = Jenkins("CI/CD Pipeline")
        gradle_build = Action("Gradle 8.9 Build")
        ansible = Ansible("Ansible Controller")

    # --- Core Application Layer (Android) ---
    app_cluster = Cluster("Android Application", style="filled", fill="lightgreen", stroke="green", color="black")
    with app_cluster:
        main_activity = Android("GPS Main Activity")
        gps_service = Android("GpsLoggingService (Foreground)")
        ui_container = Parallel("UI Fragments", style="filled", fill="white", stroke="black", color="black")
        
        map_view = Android("Map Fragment")
        log_view = Android("Log Fragment")
        settings_ui = Android("PreferenceFragmentCompat")
        
        event_bus = Action("GreenRobot EventBus")

    # --- Data & Logic Layer ---
    logic_cluster = Cluster("Data & Logic Layer", style="filled", fill="lightyellow", stroke="orange", color="black")
    with logic_cluster:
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
    sync_cluster = Cluster("Synchronization Layer", style="filled", fill="lightpink", stroke="pink", color="black")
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

    # --- External Services ---
    external_services = Cluster("External Services", style="filled", fill="lightgray", stroke="gray", color="black")
    with external_services:
        cloud_storage = Server("Google Drive / Dropbox")
        custom_endpoint = Server("Custom API Endpoint")
        
        internet = Internet("Internet")

    # --- Connections ---
    
    # Infrastructure Connections
    jenkins >> gradle_build
    gradle_build >> main_activity
    gradle_build >> test_harness
    gradle_build >> generate_pages
    
    generate_pages >> markdown_files
    markdown_files >> generate_pages
    generate_pages >> html_output
    
    ansible >> test_harness
    
    # App Internal Flow
    main_activity >> event_bus
    gps_service >> event_bus
    ui_container << event_bus
    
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
    cloud_sender >> work_manager
    webdav_sender >> work_manager
    
    work_manager >> conscrypt
    conscrypt >> smtp_sender
    conscrypt >> ftp_sender
    
    # UI Updates (Event Driven)
    smtp_sender >> ui_container
    ftp_sender >> ui_container
    sftp_sender >> ui_container
    cloud_sender >> ui_container
    webdav_sender >> ui_container
    work_manager >> ui_container
    
    # External Service Connections
    smtp_sender >> mailhog
    smtp_sender >> Internet
    ftp_sender >> pureftpd
    ftp_sender >> Internet
    sftp_sender >> pureftpd
    sftp_sender >> Internet
    webdav_sender >> owncloud_server
    webdav_sender >> Internet
    custom_api >> custom_endpoint
    custom_api >> Internet
    cloud_sender >> cloud_storage
    cloud_sender >> Internet
    
    # Test Harness Specifics
    test_harness >> mailhog
    test_harness >> certs
    test_harness >> owncloud_server
    test_harness >> postfix_server
    test_harness >> pureftpd