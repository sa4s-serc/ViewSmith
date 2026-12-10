import diagrams
import diagrams.generic.os as generic_os
import diagrams.programming.framework as framework
import diagrams.programming.language as language
import diagrams.onprem.ci as ci
import diagrams.onprem.vcs as vcs
import diagrams.onprem.database as database
import diagrams.onprem.messaging
import diagrams.onprem.network
import diagrams.saas.cdn
import diagrams.saas.logging
import diagrams.elastic.agent
import diagrams.elastic.elasticsearch
import diagrams.aws.migration
import diagrams.aws.analytics

with diagrams.Layout("top", dpi=(200, 200)) as diag:
    # Main Android application components
    main_activity = generic_os.Android("GpsMainActivity")
    logging_service = generic_os.Android("GpsLoggingService")

    # Factory pattern components
    file_logger_factory = framework.Factory("FileLoggerFactory")
    file_sender_factory = framework.Factory("FileSenderFactory")

    # Logging strategies
    gpx_logger = generic_os.Custom("GPX / KML / CSV / GeoJSON / NMEA / OpenGTS")
    gpx_logger.style = {"color": "blue"}

    # Sender strategies
    email_sender = generic_os.Custom("Email / FTP / SFTP")
    cloud_senders = generic_os.Custom("Dropbox / Google Drive / OSM / OwnCloud / Custom URL")

    # EventBus communication layer
    event_bus = generic_os.Custom("GreenRobot EventBus")
    event_bus.style = {
        "color": "lightgreen",
        "fontsize": 10,
    }

    # UI Fragments
    big_view = generic_os.Custom("GpsBigViewFragment")
    detailed_view = generic_os.Custom("GpsDetailedViewFragment")
    simple_view = generic_os.Custom("GpsSimpleViewFragment")
    log_view = generic_os.Custom("GpsLogViewFragment")
    annotation_view = generic_os.Custom("AnnotationViewFragment")

    # External systems
    docker_test_harness = diagrams.aws.migration.AWS("Docker Test Harness")
    docker_test_harness.style = {
        "color": "purple",
        "fontsize": 10,
    }
    unit_tests = diagrams.aws.analytics.Analytics("Unit Tests (Mockito)")
    unit_tests.style = {
        "color": "green",
        "fontsize": 10,
    }

    # Build & documentation
    gradle_build = diagrams.aws.migration.AMI("Gradle Build")
    eleventy_docs = diagrams.aws.network.ALB("Eleventy Docs Site")

    # Localization
    crowdin = diagrams.saas.cdn.Akamai("Crowdin / Weblate Localization")
    crowdin.style = {
        "color": "orange",
        "fontsize": 10,
    }

    # Connectors
    main_activity >> event_bus
    event_bus >> logging_service
    logging_service >> file_logger_factory
    file_logger_factory >> gpx_logger
    logging_service >> file_sender_factory
    file_sender_factory >> email_sender
    file_sender_factory >> cloud_senders

    # UI fragment connections
    big_view << event_bus
    detailed_view << event_bus
    simple_view << event_bus
    log_view << event_bus
    annotation_view << event_bus

    # Testing infrastructure
    logging_service >> docker_test_harness
    logging_service >> unit_tests

    # Build and documentation
    gradle_build >> logging_service
    gradle_build >> unit_tests
    gradle_build >> crowdin
    crowdin >> eleventy_docs

    # External sender integrations
    email_sender << diagrams.aws.analytics.Analytics("SMTP / TLS Providers")
    email_sender << diagrams.saas.logging.DataDog("Remote Services")

diag.render("gpslogger_architecture", format="png")