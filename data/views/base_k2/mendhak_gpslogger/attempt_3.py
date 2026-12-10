import diagrams
from diagrams import Edge, Graph
from diagrams.generic.os import Android, Custom
from diagrams.programming.framework import Factory
from diagrams.programming.flowchart import Action
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.vcs import GitHub, GitLab
from diagrams.saas.cdn import Akamai
from diagrams.saas.logging import DataDog
from diagrams.aws.network import ALB
from diagrams.aws.compute import EC2

from diagrams.generic.network import Internet

# Use a Graph (which provides Layout via constructor) instead of diagrams.Layout
graph = Graph("gpslogger", "GPSLogger Architecture Overview", direction="top")

# Main Android application components (top layer)
main_activity = Android("GpsMainActivity")
logging_service = Android("GpsLoggingService")

# EventBus communication layer
event_bus = Custom("GreenRobot EventBus")
event_bus.style = {
    "color": "lightgreen",
    "fontsize": 10,
}

# Factory pattern components
file_logger_factory = Factory("FileLoggerFactory")
file_sender_factory = Factory("FileSenderFactory")

# Logging strategies
gpx_logger = Custom("GPX / KML / CSV / GeoJSON / NMEA / OpenGTS")
gpx_logger.style = {"color": "blue"}

# Sender strategies
email_sender = Custom("Email (SMTP/TLS)")
cloud_senders = Custom("Dropbox / Google Drive / OSM / OwnCloud / Custom URL")

# UI Fragments
big_view = Custom("GpsBigViewFragment")
detailed_view = Custom("GpsDetailedViewFragment")
simple_view = Custom("GpsSimpleViewFragment")
log_view = Custom("GpsLogViewFragment")
annotation_view = Custom("AnnotationViewFragment")

# External systems
docker_test_harness = Custom("Docker Test Harness")
unit_tests = Custom("Unit Tests (Mockito)")
gradle_build = Custom("Gradle Build")
eleventy_docs = Custom("Eleventy Docs Site")

# Localization
crowdin = Akamai("Crowdin / Weblate")
crowdin.style = {"color": "orange", "fontsize": 10}

# Version control and build infrastructure
github = GitHub("GitHub (mendhak/gpslogger)")
gitlab = GitLab("GitLab")
jenkins = Jenkins("CI/CD")

# External connectivity
internet = Internet("Internet")

# Connectors
main_activity >> event_bus
event_bus >> logging_service
logging_service >> file_logger_factory
file_logger_factory >> gpx_logger
logging_service >> file_sender_factory
file_sender_factory >> email_sender
file_sender_factory >> cloud_senders

# UI fragment connections (bidirectional event flow)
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

# VCS flows
github >> gradle_build
gitlab >> gradle_build
gradle_build >> jenkins
jenkins >> docker_test_harness
github << internet
gitlab << internet

graph.render("gpslogger_architecture", format="png", dpi=(200, 200))