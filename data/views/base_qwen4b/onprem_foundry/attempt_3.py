import diagrams.general as generic
import diagrams.onprem as onprem
import diagrams.programming as programming

# Define the architecture view components based on the summary

# Controller Plane
foundry_cli = onprem.Server("foundry (CLI Controller Plane)", label="foundry CLI\n(Cobra, Config, Metrics)")

# Execution Plane
furnace = onprem.Server("Furnace (Execution Plane)", label="Furnace Worker\n(gRPC, makepkg, Builder)")

# Future Components
future_store = generic.Client("Store (Future)", label="Store (Future)\n(Persistence, Inventory)")
future_gateway = generic.Client("Gateway (Future)", label="Gateway (Future)\n(API Routing)")

# External Dependencies
aur_source = onprem.Git("AUR (Source)", label="AUR\n(Source of Truth)")
makepkg_tool = onprem.Server("makepkg (Build Tool)", label="makepkg\n(Compilation Engine)")

# Observability
http_metrics = onprem.Server("Health & Metrics", label="HTTP (10200)\n(Health, Prometheus, Pprof)")

# Define the relationships
# Controller initiates and manages the Furnace
foundry_cli >> furnace

# Furnace interacts with external build dependencies
furnace >> aur_source
furnace >> makepkg_tool

# Furnace is stateless and disconnected from future persistent components
# (Representing the statelessness constraint)
furnace >> future_store
furnace >> future_gateway

# Furnace exposes observability endpoints
furnace >> http_metrics

# Add the diagram box
diagram = generic.Box("Foundry Architecture View", "onprem_foundry", label="Architectural View: Foundry")
diagram += foundry_cli
diagram += furnace
diagram += future_store
diagram += future_gateway
diagram += aur_source
diagram += makepkg_tool
diagram += http_metrics

# Add edges with labels
diagram += foundry_cli >> furnace
diagram += furnace >> aur_source
diagram += furnace >> makepkg_tool
diagram += furnace >> future_store
diagram += furnace >> future_gateway
diagram += furnace >> http_metrics

# Render the diagram
diagram.write_png()