import diagrams.azure.compute as azcompute
import diagrams.azure.database as azdb
import diagrams.azure.identity as azid
import diagrams.azure.integration as azint
import diagrams.azure.migration as azmig
import diagrams.azure.monitor as azmonitor
import diagrams.azure.network as aznet
import diagrams.azure.storage as azstor
import diagrams.azure.web as azweb
import diagrams.k8s.compute as k8s
import diagrams.onprem.monitoring as onpremmon
import diagrams.generic.blank as blank


with diagrams.Diagram("SpectraSystems CloudLabs-Azure - Azure Governance Workshop", show=False, direction="LR") as diagram:

    # Governance Layer: Management Groups
    mgmt_root = azid.ManagementGroups("Management Groups\nRoot -> Child -> Nested")
    mgmt_rbac = blank.Blank("RBAC\nRole Assignments", _fontsize=11)
    graph_edge = blank.Blank("Azure Resource Graph\naz graph query", _fontsize=11)

    # Policy Layer
    azpol = blank.Blank("Azure Policy\nbuilt-in + custom\n(storage public network exposure)", _fontsize=11)
    azpolicy_audit = blank.Blank("Custom Audit Policy\nStorage public network exposure", _fontsize=11)

    # Blueprints Layer
    blueprint_draft = blank.Blank("Blueprint\nDraft (ARM template artifacts)", _fontsize=11)
    blueprint_pub = blank.Blank("Blueprint\nPublish & Assign", _fontsize=11)

    # Policy Compliance & Remediation
    azpolicy_comp = blank.Blank("Policy Compliance Review\nRemediation Tasks\nVisual Change Diffs", _fontsize=11)

    # Identity & Access Management
    azure_ad = azid.ActiveDirectory("Azure AD")

    # Connections
    diagram.add_edge(mgmt_root, mgmt_rbac, label="assign")
    diagram.add_edge(azure_ad, mgmt_rbac, label="RBAC roles")
    diagram.add_edge(mgmt_root, azpol, label="inherit")
    diagram.add_edge(azpol, azpolicy_audit, label="custom")
    diagram.add_edge(azpol, blueprint_draft, label="enforce")
    diagram.add_edge(blueprint_draft, blueprint_pub, label="publish/assign")
    diagram.add_edge(azure_ad, blueprint_pub, label="assign")
    diagram.add_edge(azpolicy_comp, graph_edge, label="query")
    diagram.add_edge(mgmt_root, graph_edge, label="explore")

diagram.save("azure-governance-workshop.png")