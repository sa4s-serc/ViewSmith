from diagrams import Cloud, Box, Connector
from diagrams.generic.os import Android
from diagrams.programming.language import Kotlin, Java
from diagrams.programming.framework import EventBus
from diagrams.programming.flowchart import Process, InputOutput, StartEnd
from diagrams.onprem.container import Docker
from diagrams.onprem.vcs import Github
from diagrams.programming.language import Bash
from diagrams.programming.flowchart import Decision

# Define style for the diagram
style = "boxed"

# Create clusters for different architectural layers
gps_app_cluster = Box("gpslogger (Android Monorepo)", shape="rounded", width=8, height=2)
assets_cluster = Box("assets (Static & Infra)", shape="rounded", width=8, height=2)
devops_cluster = Box("DevOps & CI/CD", shape="rounded", width=8, height=2)
security_cluster = Box("Security & Compliance", shape="rounded", width=6, height=1)

# Define components within the GPS Logger Cluster
gps_service = Box("GpsLoggingService", shape="rect", fill="#333", color="#fff", margin="10")
ui_controller = Box("MainActivity", shape="rect", fill="#666", color="#fff", margin="10")
event_bus = Box("GreenRobot EventBus", shape="rounded", fill="#555", color="#fff", margin="10")
logger_factory = Box("Logger Factory", shape="rect", fill="#444", color="#fff", margin="10")
sender_factory = Box("Sender Factory", shape="rect", fill="#444", color="#fff", margin="10")
boot_receiver = Box("BOOT_COMPLETED Receiver", shape="rect", fill="#222", color="#fff", margin="10")

# Define components within the Assets Cluster
design_assets = Box("Design Assets (.xcf)", shape="rect", fill="#888", color="#fff", margin="10")
test_harness = Box("Docker Test Harness", shape="Docker", fill="#777", color="#fff", margin="10")
docs_pipeline = Box("Eleventy (11ty)", shape="rounded", fill="#666", color="#fff", margin="10")

# Define components within DevOps Cluster
github_actions = Box("GitHub Actions", shape="rect", fill="#999", color="#fff", margin="10")
fastlane = Box("Fastlane", shape="rect", fill="#777", color="#fff", margin="10")
crowdin = Box("Crowdin", shape="rounded", fill="#666", color="#fff", margin="10")
cosign = Box("Sigstore Cosign", shape="rounded", fill="#555", color="#fff", margin="10")
pgp_sign = Box("PGP Signing", shape="rounded", fill="#444", color="#fff", margin="10")

# Add components to clusters
gps_app_cluster += [gps_service, ui_controller, event_bus, logger_factory, sender_factory, boot_receiver]
assets_cluster += [design_assets, test_harness, docs_pipeline]
devops_cluster += [github_actions, fastlane, crowdin, cosign, pgp_sign]

# Draw relationships within gpslogger
start_end = StartEnd("Log Start")
input_output = InputOutput("Location Data")
gps_service >> "Polls/Filters" >> gps_service
gps_service >> "Posts Events" >> event_bus
event_bus >> "UI Update" >> ui_controller
ui_controller >> "Start/Stop" >> gps_service
ui_controller >> "Post Events" >> event_bus
ui_controller >> "Uses Factory" >> logger_factory
logger_factory >> "Creates Logger" >> gps_service
gps_service >> "Selects Sender" >> sender_factory
sender_factory >> "Writes Data" >> gps_service
boot_receiver >> "Triggers Start" >> gps_service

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
github_actions >> "Triggers Build" >> devops_cluster

# Add labels for security and privacy
security_cluster += [cosign, pgp_sign]
cosign.add_label("Cosign Attestation", position="bottom")
pgp_sign.add_label("PGP Signing", position="bottom")

# Assemble the final diagram
diagram = gps_app_cluster + assets_cluster + devops_cluster + security_cluster

# Render the diagram
diagram.render(filename="mendhak_gpslogger_architecture", width=16, height=12, logo=False)