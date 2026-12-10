from diagrams import Cluster, Diagram, Box
from diagrams.generic import Client, Server, Database, Wiki
from diagrams.onprem.vcs import Github, Gitlab
from diagrams.generic.network import Internet

diagram = Diagram("2WAY Design Architecture", show=False)

# Define the foundational dependency
diagram += Github("Identifi Project")

# Define the main specification and governance layer (Documentation-First Approach)
diagram += Cluster("2WAY Design Repository", [
    Wiki("Whitepaper Spec", style="fill:#f9f9f9,stroke:#000"),
    Wiki("FAQ & Wiki", style="fill:#f9f9f9,stroke:#000"),
    Wiki("Roadmap & Examples", style="fill:#f9f9f9,stroke:#000"),
    Box("Legal (MIT License)", style="fill:#fff59d,stroke:#000"),
])

# Define the logical architectural layers
diagram += Cluster("Core Protocol (Derivative of Identifi)", [
    Box("Privacy Core (Adapted)", style="fill:#e3f2fd,stroke:#000"),
    Box("Trusted Party Logic", style="fill:#e3f2fd,stroke:#000"),
])

# Define the data flow
diagram += Cluster("Data Flow", [
    Client("Private Data Source", style="fill:#eceff1,stroke:#000"),
    Box("Secure Exchange Protocol", style="fill:#c8e6c9,stroke:#000"),
    Wiki("Verification & Context", style="fill:#fff9c4,stroke:#000"),
])

# Connections
diagram += Github("Identifi Project") --> "Privacy Core (Adapted)"
diagram += Cluster("2WAY Design Repository") --> "Private Data Source"
diagram += Cluster("2WAY Design Repository") --> "Secure Exchange Protocol"
diagram += "Private Data Source" --> "Secure Exchange Protocol"
diagram += "Secure Exchange Protocol" --> "Verification & Context"

# Render the diagram
diagram.render(format="png")