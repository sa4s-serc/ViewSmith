from diagrams import Diagram, Container, Service, Cloud
from diagrams.onprem.web import Nginx
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.web import VuePress
from diagrams.onprem.devops import DockerCompose
from diagrams.onprem.security import Firewall
from diagrams.programming.language import Python, JavaScript
from diagrams.programming.framework import FastAPI
from diagrams.programming.framework import Flask
from diagrams.onprem.network import SSH
from diagrams.onprem.storage import SSD
from diagrams.onprem.iac import Ansible
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.vcs import GitHub
from diagrams.onprem.container import Docker
from diagrams.onprem.database import BitcoinCore
from diagrams.onprem.database import MongoDB
from diagrams.onprem.web import Vue
from diagrams.onprem.web import React
from diagrams.onprem.web import Nginx
from diagrams.programming.language import CSharp
from diagrams.onprem.database import SQLite
from diagrams.onprem.security import Vault
from diagrams.onprem.queue import Redis
from diagrams.onprem.workflow import Airflow

with Diagram("BTCPay Server Documentation Monorepo Architecture", show=False):
    with Container("Documentation Build Pipeline"):
        with Cloud("GitHub Monorepo"):
            GitHub("btcpayserver-doc")
            with Container("External Dependencies (Cloned via setup-deps.sh)"):
                GitHub("btcpayserver")
                GitHub("NBXplorer")
                GitHub("Docker")
                GitHub("btcpayserver-plugin-{shopify,woocommerce}")
                GitHub("btcpayserver-wallet")
            
            GitHubActions("CI/CD & Build Triggers")
            Ansible("setup-deps.sh\n(Aggregates & Links Repos)")
            with Container("VuePress Build System"):
                VuePress("VuePress Core")
                with Container("Preprocessing Layer"):
                    Python("preprocessMarkdown.js\n(Rewrite Links/Embeds)")
                    JavaScript("create-redirects.js\n(SEO Redirects)")
                    Python("swagger-merger.py\n(Merge OpenAPI Specs)")
                with Container("Theming & Styling"):
                    JavaScript("Stylus Config\n(Dark/Light Mode)")
                    JavaScript("Theme Overrides")
            
            Nginx("Served Static Site\n(SVG Icons Embedded)")

    with Container("Core Functionalities & Financial Engine"):
        with Cloud("BTCPay Server Instance"):
            with Container("API Layer"):
                FastAPI("Greenfield API v1")
                Flask("Plugin Runtime\n(Action Hooks)")
                Nginx("Web UI Server")
            
            with Container("Blockchain Node Services"):
                BitcoinCore("Bitcoin Core (Full Node)")
                PostgreSQL("NBXplorer DB\n(UTXO Index)")
                Redis("Cache & Pub/Sub")
                MongoDB("Lightning Data")
            
            with Container("Wallet & Security"):
                Vault("Secret Management")
                Python("PSBT Exporter\n(Air-Gapped Signing)")
                CSharp("Plugin Logic\n(Shopify/WC Integration)")
            
            with Container("External Integrations"):
                Nginx("Shopify App Proxy")
                Nginx("WooCommerce Proxy")
                Nginx("PrestaShop Proxy")
                Redis("Webhook Queue")

    with Container("Developer & Deployment Ecosystem"):
        with Cloud("Raspberry Pi / Bare Metal"):
            with Container("Deployment Scripts"):
                Bash("btcpay-up.sh / down.sh")
                Bash("btcpayserver-rpi4-install.sh")
                Bash("docker-compose.yml")
            
            with Container("Optimization & Security"):
                SSD("External DB Mounts")
                Firewall("Tor / SSH Tunneling")
                SSH("Remote Management")

    # Connectors showing data flow and dependencies
    GitHubActions >> Ansible
    Ansible >> VuePress
    VuePress >> Nginx
    
    ExternalDependencies = Container("External Dependencies")
    ExternalDependencies << GitHub("btcpayserver")
    ExternalDependencies << GitHub("NBXplorer")
    Ansible >> ExternalDependencies
    
    FastAPI << BitcoinCore
    FastAPI << PostgreSQL
    Flask << FastAPI
    Flask << Redis
    
    Vault >> FastAPI
    Vault >> CSharp
    
    Nginx >> Nginx("Webhook Sync")
    Nginx >> Nginx("Order Status Sync")
    
    Bash("docker-compose") >> Docker
    Docker >> BitcoinCore
    Docker >> PostgreSQL
    Docker >> Redis