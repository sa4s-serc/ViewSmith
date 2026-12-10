import diagrams.generic as generic
import diagrams.onprem as onprem
import diagrams.programming as programming

# Define the architecture view components based on the summary
controller_plane = generic.Client()
furnace = onprem.Server()
future_store = generic.Client()
future_gateway = generic.Client()
aur_source = generic.Server()
makepkg_tool = generic.Server()
http_metrics = generic.Server()

# Define the relationships
controller_plane >> furnace
furnace >> aur_source
furnace >> makepkg_tool
furnace >> future_store
furnace >> future_gateway
furnace >> http_metrics
http_metrics << furnace

# Create the diagram
diagram = generic.Box("Foundry Architecture View", "onprem_foundry")
diagram += controller_plane
diagram += furnace
diagram += future_store
diagram += future_gateway
diagram += aur_source
diagram += makepkg_tool
diagram += http_metrics

# Add edges with labels
diagram += controller_plane >> furnace
diagram += furnace >> aur_source
diagram += furnace >> makepkg_tool
diagram += furnace >> future_store
diagram += furnace >> future_gateway
diagram += furnace >> http_metrics
diagram += http_metrics << furnace

# Render the diagram
diagram.write_png()