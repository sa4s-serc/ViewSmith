from diagrams import Cluster, Cloud, Box
from diagrams.generic.os import Android
from diagrams.programming.language import Kotlin
from diagrams.programming.flowchart import StartEnd, Decision
from diagrams.programming.flowchart import InputOutput
from diagrams.generic.file import XCF
from diagrams.programming.language import Bash
from diagrams.oci.connectivity import CustomerDatacenter

# Define style for the diagram
style = "boxed"

# Create clusters for different architectural layers
gps_app_cluster = Cluster("gpslogger (Android Monorepo)", shape="rounded")
assets_cluster = Cluster("assets (Static & Infra)", shape="rounded")
devops_cluster = Cluster("DevOps & CI/CD", shape="rounded")

# Define components within the GPS Logger Cluster
gps_logger_main = Box("GpsLoggingService", shape="rect", fill="#333", color="#fff", margin="10")
ui_controller = Box("MainActivity", shape="rect", fill="#666", color="#fff", margin="10")
event_bus = Box("GreenRobot EventBus", shape="rounded", fill="#555", color="#fff", margin="10")
logger_factory = Box("Logger Factory", shape="rect", fill="#444", color="#fff", margin="10")
sender_factory = Box("Sender Factory", shape="rect", fill="#444", color="#fff", margin="10")
boot_receiver = Box("BOOT_COMPLETED Receiver", shape="rect", fill="#222", color="#fff", margin="10")

# Define components within the Assets Cluster
design_assets = Box("Design Assets (.xcf)", shape="rect", fill="#888", color="#fff", margin="10")
test_harness = Box("Docker Test Harness", shape="rect", fill="#777", color="#fff", margin="10")
docs_pipeline = Box("Eleventy (11ty)", shape="rounded", fill="#666", color="#fff", margin="10")

# Define components within DevOps Cluster
github_actions = Box("GitHub Actions", shape="rect", fill="#999", color="#fff", margin="10")
fastlane = Box("Fastlane", shape="rect", fill="#777", color="#fff", margin="10")
crowdin = Box("Crowdin", shape="rounded", fill="#666", color="#fff", margin="10")
cosign = Box("Sigstore Cosign", shape="rounded", fill="#555", color="#fff", margin="10")

# Add components to clusters
gps_app_cluster += [gps_logger_main, ui_controller, event_bus, logger_factory, sender_factory, boot_receiver]
assets_cluster += [design_assets, test_harness, docs_pipeline]
devops_cluster += [github_actions, fastlane, crowdin, cosign]

# Draw relationships within gpslogger
StartEnd("Log Start", InputOutput("Location Data"))
gps_logger_main >> "Polls/Filters" >> gps_logger_main
gps_logger_main >> "Posts Events" >> event_bus
event_bus >> "UI Update" >> ui_controller
ui_controller >> "Start/Stop" >> gps_logger_main
ui_controller >> "Post Events" >> event_bus
ui_controller >> "Uses Factory" >> logger_factory
logger_factory >> "Creates Logger" >> gps_logger_main
gps_logger_main >> "Selects Sender" >> sender_factory
sender_factory >> "Writes Data" >> gps_logger_main
boot_receiver >> "Triggers Start" >> gps_logger_main

# Draw relationships within assets
design_assets >> "Source" >> gps_app_cluster
test_harness >> "QA Simulation" >> gps_app_cluster
docs_pipeline >> "Builds Docs" >> design_assets

# Draw relationships between clusters
gps_app_cluster >> "Publishes APK" >> devops_cluster
devops_cluster >> "Signs & Publishes" >> cosign
cosign >> "Distributes" >> gps_app_cluster
crowdin >> "Translations" >> gps_app_cluster
fastlane >> "Automates Publish" >> devops_cluster

# Add labels for security and privacy
gps_app_cluster.get_component(gps_logger_main).add_label("Offline-First", position="bottom")
gps_app_cluster.get_component(gps_logger_main).add_label("Battery Optim", position="top")
devops_cluster.get_component(cosign).add_label("Cosign Attestation", position="bottom")
assets_cluster.get_component(design_assets).add_label("Design-First (.xcf)", position="bottom")

# Assemble the final diagram
diagram = gps_app_cluster + assets_cluster + devops_cluster

# Render the diagram
diagram.render(filename="mendhak_gpslogger_architecture", width=16, height=12, logo=False)