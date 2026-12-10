from diagrams import Diagram, Box, Cluster, Graph
from diagrams.generic.network import Internet
from diagrams.onprem.vcs import Github, Gitlab
from diagrams.onprem.web import Website, Wiki
from diagrams.onprem.file import Folder

diagram = Diagram("2WAY Design Architecture", show=False)

# Define the foundational dependency
diagram += Github("Identifi Project (Foundational)")

# Define the main specification and governance layer (Documentation-First Approach)
diagram += Box("2WAY Design Repository (Spec & Governance)", style="fill:#f0f0f0,stroke:#333,stroke-dasharray: 5 5")
diagram += Wiki("Whitepaper Spec", style="fill:#fff59d,stroke:#333")
diagram += Wiki("Wiki: FAQ & Technical Details", style="fill:#e1bee7,stroke:#333")
diagram += Wiki("Roadmap & Examples", style="fill:#c8e6c9,stroke:#333")
diagram += Box("Legal (MIT License)", style="fill:#ffcc80,stroke:#333", size="0.5")

# Define the logical architectural layers (Hidden/Conceptual)
diagram += Cluster("Core Protocol (Derivative of Identifi)", [
    Box("Privacy Core (Adapted)", style="fill:#bbdefb,stroke:#333"),
    Box("Trusted Party Logic", style="fill:#bbdefb,stroke:#333"),
])

# Define the data flow context
diagram += Cluster("Interaction Context", [
    Box("Trusted Parties (Network)", style="fill:#e0f2f1,stroke:#333"),
    Box("Private Data Sources", style="fill:#b2dfdb,stroke:#333"),
])

# Connections
diagram += Github("Identifi Project (Foundational)") --> "Privacy Core (Adapted)"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Whitepaper Spec"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Wiki: FAQ & Technical Details"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Roadmap & Examples"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Legal (MIT License)"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Privacy Core (Adapted)"
diagram += "Privacy Core (Adapted)" --> "Trusted Party Logic"
diagram += "Private Data Sources" --> "Trusted Parties (Network)"
diagram += "Trusted Parties (Network)" --> "Privacy Core (Adapted)"

diagram.render(format="png")