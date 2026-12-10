from graphviz import Digraph

dot = Digraph(comment="BTCPayServer Documentation Repository Architecture", format="png")
dot.attr(rankdir="TB", bgcolor="white")
dot.attr("node", fontname="Helvetica", fontsize="11")

def node(name, label, shape="box", color="white", style="rounded,filled", fillcolor="none", penwidth="1.5"):
    dot.node(name, label, shape=shape, style=style, fillcolor=fillcolor, color=color, penwidth=penwidth)

def edge(src, dst, label="", color="black", arrowhead="-", penwidth="1.5", style="solid"):
    dot.edge(src, dst, label=label, color=color, arrowhead=arrowhead, penwidth=penwidth, style=style)

# Legend
dot.node("legend_title", "Legend", shape="box3d", style="rounded", fillcolor="lightblue", color="navy", fontsize="12")
dot.node("legend_external", "External Plugin Repo", shape="box", style="rounded,dashed", fillcolor="lightgreen", color="green")
dot.node("legend_hub", "Hub Repo (btcpayserver-doc)", shape="box", style="rounded", fillcolor="lightyellow", color="darkorange")
dot.node("legend_component", "Docs Component", shape="component", style="rounded", fillcolor="lightcoral", color="crimson")
dot.node("legend_build", "Build Tool", shape="cylinder", style="rounded", fillcolor="lightgrey", color="black")
dot.edge("legend_title", "legend_external", style="invis")
dot.edge("legend_title", "legend_hub", style="invis")
dot.edge("legend_title", "legend_component", style="invis")
dot.edge("legend_title", "legend_build", style="invis")

# External plugin repositories (hub-and-spoke aggregation)
external_repos = {
    "nbxplorer": "NBXplorer Repo",
    "vault": "BTCPay Vault Repo",
    "docker": "Docker Repo",
    "plugins": "Plugins Repo",
    "woocommerce": "WooCommerce Plugin",
    "prestashop": "PrestaShop Plugin",
    "magento": "Magento Plugin",
    "shopify": "Shopify Plugin",
    "shopware": "Shopware Plugin",
    "pretix": "Pretix Plugin",
    "odoo": "Odoo Plugin",
}

for name, label in external_repos.items():
    node(name, label, shape="box", style="rounded,dashed", fillcolor="lightgreen", color="green")

# Hub repository
node("hub", "btcpayserver-doc (Hub Repo)", shape="box", style="rounded", fillcolor="lightyellow", color="darkorange")

# Build pipeline
node("setup_deps", "setup-deps.sh (clones + normalizes)", shape="cylinder", style="rounded", fillcolor="lightgrey", color="black")
node("preprocess", "preprocessMarkdown.js", shape="cylinder", style="rounded", fillcolor="lightgrey", color="black")
node("slugify", "slugify.js", shape="cylinder", style="rounded", fillcolor="lightgrey", color="black")
node("redirects", "create-redirects.js", shape="cylinder", style="rounded", fillcolor="lightgrey", color="black")

# Theme / frontend components
node("theme", ".vuepress/theme (Custom Theme)", shape="component", style="rounded", fillcolor="lightcoral", color="crimson")
node("navbar", "Navbar.vue", shape="component", style="rounded", fillcolor="lightcoral", color="crimson")
node("sidebar", "Sidebar.vue", shape="component", style="rounded", fillcolor="lightcoral", color="crimson")
node("enhance", "enhanceApp.js (Dark/Light)", shape="component", style="rounded", fillcolor="lightcoral", color="crimson")

# Documentation content categories
node("getting_started", "Getting Started", shape="box", style="rounded", fillcolor="white", color="black")
node("user_guide", "User Guide (Wallet, Invoices, Payjoin)", shape="box", style="rounded", fillcolor="white", color="black")
node("integrations", "Integrations (WooCommerce, Shopify, PrestaShop, ...)", shape="box", style="rounded", fillcolor="white", color="black")
node("deployment", "Deployment Guides", shape="box", style="rounded", fillcolor="white", color="black")
node("development", "Development Docs", shape="box", style="rounded", fillcolor="white", color="black")
node("faq", "FAQ", shape="box", style="rounded", fillcolor="white", color="black")

# CI/CD
node("ci", "GitHub Actions (build.yml)", shape="component", style="rounded", fillcolor="lightblue", color="navy")

# Aggregated docs bus
node("docs_bus", "Aggregated Markdown Docs", shape="cylinder", style="rounded", fillcolor="white", color="black")

# Edges: external repos -> hub
for name in external_repos:
    edge(name, "hub", label="clone + copy", style="dashed", color="green")

# Hub -> build tools
edge("hub", "setup_deps", label="setup-deps.sh", style="solid", color="black")
edge("hub", "redirects", label="create-redirects.js", style="solid", color="black")
edge("setup_deps", "preprocess", label="normalize", style="solid", color="black")
edge("preprocess", "slugify", label="slugify", style="solid", color="black")
edge("preprocess", "docs_bus", label="rewritten docs", style="solid", color="black")
edge("slugify", "docs_bus", label="anchors", style="solid", color="black")
edge("redirects", "docs_bus", label="redirects", style="solid", color="black")

# Build -> theme -> frontend
edge("docs_bus", "theme", label="content", style="solid", color="black")
edge("theme", "navbar", label="extends", style="solid", color="crimson")
edge("theme", "sidebar", label="extends", style="solid", color="crimson")
edge("theme", "enhance", label="enhance", style="solid", color="crimson")
edge("sidebar", "getting_started", label="links", style="dashed", color="black")
edge("sidebar", "user_guide", label="links", style="dashed", color="black")
edge("sidebar", "integrations", label="links", style="dashed", color="black")
edge("sidebar", "deployment", label="links", style="dashed", color="black")
edge("sidebar", "development", label="links", style="dashed", color="black")
edge("sidebar", "faq", label="links", style="dashed", color="black")

# Integrations -> plugins
edge("integrations", "woocommerce", label="WooCommerce V2", style="dashed", color="green")
edge("integrations", "prestashop", label="PrestaShop", style="dashed", color="green")
edge("integrations", "magento", label="Magento", style="dashed", color="green")
edge("integrations", "shopify", label="Shopify", style="dashed", color="green")

# CI/CD pipeline
edge("ci", "setup_deps", label="npm ci", style="solid", color="navy")
edge("ci", "preprocess", label="tests", style="solid", color="navy")
edge("ci", "docs_bus", label="build", style="solid", color="navy")
edge("ci", "docs_bus", label="deploy docs.btcpayserver.org", style="dashed", color="navy")

# Deployment methods
node("docker", "Docker", shape="box", style="rounded", fillcolor="white", color="black")
node("vps", "VPS (Azure/GCP/DO)", shape="box", style="rounded", fillcolor="white", color="black")
edge("deployment", "docker", label="Docker path", style="dashed", color="black")
edge("deployment", "vps", label="VPS path", style="dashed", color="black")

# Security annotations
node("security", "Security: HMAC-SHA256 webhook validation, Tor caveats, xpub warnings", shape="note", style="rounded", fillcolor="pink", color="darkviolet")
edge("development", "security", label="guides", style="dashed", color="darkviolet")

dot.render("btcpayserver_doc_architecture", cleanup=True)