from diagrams import Diagram, Box, Cluster, Graph
from diagrams.generic.network import Internet
from diagrams.generic.file import Folder
from diagrams.onprem.vcs import Github
from diagrams.onprem.web import Website
from diagrams.onprem.file import Wiki
from diagrams.generic.network import OnPrem

diagram = Diagram("2WAY Design Architecture", show=False, max_x=800, max_y=600)

# Define the foundational dependency
diagram += Github("Identifi Project (Foundational)", style="fill:#ffffff,stroke:#333", size="0.8")

# Define the main specification and governance layer (Documentation-First Approach)
diagram += Box("2WAY Design Repository (Spec & Governance)", style="fill:#e3f2fd,stroke:#0d47a1,stroke-width:2px")
diagram += Wiki("Whitepaper Spec", style="fill:#fff59d,stroke:#f57f17", size="0.6")
diagram += Wiki("Wiki: FAQ & Technical Details", style="fill:#e1bee7,stroke:#7b1fa2", size="0.6")
diagram += Wiki("Roadmap & Examples", style="fill:#c8e6c9,stroke:#388e3c", size="0.6")
diagram += Folder("LICENSE (MIT)", style="fill:#ffcc80,stroke:#e65100")

# Define the logical architectural layers (Hidden/Conceptual)
# Representing the derivative nature without hard-coding internal implementation boxes
diagram += Cluster("Core Protocol Logic (Derivative of Identifi)", [
    Box("Privacy Core Mechanism", style="fill:#bbdefb,stroke:#1565c0"),
    Box("Trusted Party Adaptation Layer", style="fill:#bbdefb,stroke:#1565c0"),
])

# Define the data flow context
diagram += Cluster("External Context", [
    Box("Trusted Parties Network", style="fill:#e0f2f1,stroke:#00796b"),
    Box("Private Data Sources", style="fill:#b2dfdb,stroke:#00796b"),
])

# Connections
# Foundational dependency
diagram += Github("Identifi Project (Foundational)") --> "Privacy Core Mechanism"

# Repository contents and their roles
diagram += "2WAY Design Repository (Spec & Governance)" --> "Whitepaper Spec"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Wiki: FAQ & Technical Details"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Roadmap & Examples"
diagram += "2WAY Design Repository (Spec & Governance)" --> "LICENSE (MIT)"
diagram += "2WAY Design Repository (Spec & Governance)" --> "Privacy Core Mechanism"

# Internal protocol flow
diagram += "Privacy Core Mechanism" --> "Trusted Party Adaptation Layer"

# External interaction
diagram += "Trusted Parties Network" --> "Trusted Party Adaptation Layer"
diagram += "Private Data Sources" --> "Trusted Party Adaptation Layer"

# Render diagram
diagram.render(format="png")