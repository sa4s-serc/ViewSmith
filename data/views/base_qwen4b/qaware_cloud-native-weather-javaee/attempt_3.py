from diagrams import Cloud, Server, Database, Shape
from diagrams.aws.general import Internet
from diagrams.onprem.gitops import Flux
from diagrams.k8s.controlplane import Deployment
from diagrams.k8s.compute import Pod
from diagrams.programming.language import Java
from diagrams.programming.network import REST
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Microservice
from diagrams.onprem.monitoring import Prometheus
from diagrams.gcp.network import CDN
from diagrams.onprem.logging import Loki
from diagrams.onprem.logging import Fluentbit
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.vcs import Github
from diagrams.k8s.ecosystem import Kustomize
from diagrams.aws.security import KMS
from diagrams.onprem.container import Docker

# Define components
app_service = Shape("Weather API Service", "JavaEE/MicroProfile", fill="#3366ff", style="rounded")
openweathermap = Shape("OpenWeatherMap", "External REST API", fill="#ff9900", style="rounded")

database = Database("weather_data", "PostgreSQL", fill="#40627c", style="rounded")

docker_image = Shape("docker_image", "Multi-stage Docker Image", fill="#202124", style="dashed")
distroless_container = Shape("distroless_container", "Payara Micro Runtime", fill="#3366ff", style="rounded")
jvm_warmup = Shape("jvm_warmup", "Pre-warmed JVM (.jsa)", fill="#555555", style="dashed")

flux = Server("Flux2", "GitOps Controller", fill="#0066cc", style="rounded")
kustomize = Shape("kustomize", "Kustomize Overlay Config", fill="#705037", style="rounded")
k8s_deployment = Deployment("weather-deployment", "Kubernetes Deployment", fill="#0066cc", style="rounded")
k8s_pod = Pod("weather-pod", "Container Pod", fill="#3366ff", style="rounded")

github = Server("github", "GitHub Repository", fill="#f0f0f0", style="rounded")
cosign = Shape("cosign_signer", "Cosign Image Signing", fill="#00a0d9", style="rounded")

prometheus = Server("prometheus", "Prometheus Metrics", fill="#0066cc", style="rounded")
grafana = Shape("grafana_ui", "Grafana Dashboards", fill="#5990ea", style="rounded")
loki = Shape("loki_logs", "Loki Structured Logs", fill="#f06292", style="rounded")
fluentbit = Shape("fluentbit", "Fluent Bit Forwarder", fill="#0066cc", style="rounded")

hoverfly = Shape("hoverfly_mock", "Hoverfly Mocking", fill="#f0ad4e", style="rounded")
k6 = Shape("k6_loader", "k6 Load Testing", fill="#00b098", style="rounded")

# Create clusters
dev_cluster = Cluster("Local Dev Environment (Skaffold/Tilt)", "Dev Environment")
prod_cluster = Cluster("Production Kubernetes Cluster", "Prod Environment")
ci_cd_cluster = Cluster("CI/CD Pipeline", "GitHub Actions")

# Define styles for connections
# External API Communication
# Fault Tolerance Pattern
# Observability
# GitOps Connections
# CI/CD Connections
# Dev Loop Connections

# Cluster 1: Local Development (Skaffold/Tilt)
dev_cluster.add(app_service, docker_image, style="arrow", direction="to")
dev_cluster.add(fluentbit, loki, style="arrow", direction="to")
dev_cluster.add(fluentbit, prometheus, style="arrow", direction="to")
dev_cluster.add(app_service, docker_image, style="arrow", direction="to")
dev_cluster.add(app_service, openweathermap, style="arrow", direction="to")
dev_cluster.add(app_service, hoverfly, style="arrow", direction="to")
dev_cluster.add(app_service, k6, style="arrow", direction="to")
dev_cluster.add(github, kustomize, style="arrow", direction="to")
dev_cluster.add(kustomize, app_service, style="arrow", direction="to")
dev_cluster.add(Flux, kustomize, style="arrow", direction="to")

# Cluster 2: Production (GitOps + Kubernetes)
prod_cluster.add(flux, kustomize, style="arrow", direction="to")
prod_cluster.add(kustomize, github, style="arrow", direction="to")
prod_cluster.add(github, cosign, style="arrow", direction="to")
prod_cluster.add(cosign, docker_image, style="arrow", direction="to")
prod_cluster.add(docker_image, k8s_deployment, style="arrow", direction="to")
prod_cluster.add(k8s_deployment, k8s_pod, style="arrow", direction="to")
prod_cluster.add(k8s_pod, app_service, style="arrow", direction="to")
prod_cluster.add(app_service, openweathermap, style="arrow", direction="to")
prod_cluster.add(app_service, prometheus, style="arrow", direction="to")
prod_cluster.add(app_service, loki, style="arrow", direction="to")
prod_cluster.add(app_service, grafana, style="arrow", direction="to")

# Cluster 3: CI/CD Pipeline
ci_cd_cluster.add(github, cosign, style="arrow", direction="to")
ci_cd_cluster.add(cosign, docker_image, style="arrow", direction="to")
ci_cd_cluster.add(docker_image, k8s_deployment, style="arrow", direction="to")

# Add global elements
main_box = Box("Cloud-Native Weather Service Architecture", "End-to-End Architecture View", fill="#f0f0f0", style="rounded")
main_box.add(flux, style="new")
main_box.add(kustomize, style="new")
main_box.add(github, style="new")
main_box.add(cosign, style="new")
main_box.add(docker_image, style="new")
main_box.add(k8s_deployment, style="new")
main_box.add(k8s_pod, style="new")
main_box.add(app_service, style="new")
main_box.add(openweathermap, style="new")
main_box.add(database, style="new")
main_box.add(prometheus, style="new")
main_box.add(grafana, style="new")
main_box.add(loki, style="new")
main_box.add(fluentbit, style="new")
main_box.add(dev_cluster, style="new")
main_box.add(prod_cluster, style="new")
main_box.add(ci_cd_cluster, style="new")
main_box.add(hoverfly, style="new")
main_box.add(k6, style="new")

# Add Internet connection for external API
internet = Internet("Internet")
main_box.add(openweathermap, internet, style="arrow", direction="to")

# Add CDN for static assets (optional but common in cloud-native)
cdn = CDN("cloudflare", "Cloudflare CDN", fill="#00b0ff", style="rounded")
main_box.add(github, cdn, style="arrow", direction="to")
main_box.add(kustomize, cdn, style="arrow", direction="to")
main_box.add(app_service, cdn, style="arrow", direction="to")

# Add KMS for security (optional)
kms = KMS("kms", "KMS Encryption", fill="#00a0d9", style="rounded")
main_box.add(docker_image, kms, style="arrow", direction="to")
main_box.add(github, kms, style="arrow", direction="to")

# Add JVM Warmup note
jvm_warmup_note = Shape("jvm_warmup", "JVM Warmup (Distroless)", fill="#555555", style="dashed")
main_box.add(distroless_container, jvm_warmup_note, style="new")

# Add labels for emphasis
main_box.add(app_service, label="Fault Tolerant (MP-Fault-Tolerance)", style="arrow", direction="to")
main_box.add(k8s_deployment, label="Idempotent Deployment", style="arrow", direction="to")
main_box.add(prometheus, label="Prometheus Metrics", style="arrow", direction="to")
main_box.add(grafana, label="Observability", style="arrow", direction="to")
main_box.add(loki, label="Structured Logging", style="arrow", direction="to")

print(diagrams.render("architecture_view.png"))