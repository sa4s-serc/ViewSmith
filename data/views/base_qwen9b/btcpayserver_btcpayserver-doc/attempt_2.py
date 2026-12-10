from diagrams import Diagram, Container, Cloud, Service, Node, Application, Web, Database, Storage, Security, DevOps, Networking, MachineLearning
from diagrams.onprem import web, database, queue, storage, security, workflow, iac, container, network, vcs
from diagrams.programming import language, framework
from diagrams.custom import Custom

# Define the diagram
with Diagram("BTCPay Server Documentation & Financial Architecture", show=False, direction="TB"):

    # --- Section 1: Documentation Monorepo & Build Pipeline ---
    doc_pipeline = Container("Documentation Build Pipeline (Monorepo Strategy)")

    with Cloud("GitHub Monorepo Ecosystem"):
        # Core Repos
        repo_docs = vcs.GitHub("btcpayserver-doc")
        repo_core = vcs.GitHub("btcpayserver")
        repo_nbx = vcs.GitHub("NBXplorer")
        repo_docker = vcs.GitHub("Docker")
        repo_plugins = vcs.GitHub("btcpayserver-plugins")
        
        sub_deps = Container("External Dependencies (Cloned via setup-deps.sh)")
        sub_deps << repo_core
        sub_deps << repo_nbx
        sub_deps << repo_docker
        sub_deps << repo_plugins
        sub_deps << vcs.GitHub("btcpayserver-wallets")
        
        # Build Automation
        ci_cd = DevOps.GitHubActions("CI/CD & Build Triggers")
        setup_script = iac.Ansible("setup-deps.sh\n(Aggregates & Links Repos)")
        
        # VuePress Build System
        build_sys = Container("VuePress Build System")
        vuepress = web.VuePress("VuePress Core")
        
        with Container("Preprocessing & Data Injection"):
            prep_markdown = language.JavaScript("preprocessMarkdown.js\n(Rewrite Links/Inject Frontmatter)")
            merge_api = language.Python("swagger-merger.py\n(Merge OpenAPI Specs)")
            create_redirects = language.JavaScript("create-redirects.js\n(SEO Redirects)")
            
            prep_markdown >> vuepress
            merge_api >> vuepress
            create_redirects >> vuepress
            
        with Container("Theming & Styling"):
            theming = language.Stylus("Stylus Config\n(Dark/Light Mode CSS)")
            theming >> vuepress

        # Output
        static_site = web.Nginx("Served Static Site\n(SVG Icons Embedded)")
        vuepress >> static_site

    # Connectors for Doc Pipeline
    ci_cd >> setup_script
    setup_script >> sub_deps
    setup_script >> build_sys
    sub_deps << repo_docs # The main doc repo itself

    # --- Section 2: Core Financial & Payment Engine ---
    core_engine = Container("Core Functionalities & Financial Engine")

    with Cloud("BTCPay Server Instance"):
        # API & Runtime
        api_layer = Container("API Layer (Greenfield)")
        greenfield_api = framework.FastAPI("Greenfield API v1\n(Headless)")
        plugin_runtime = framework.Flask("Plugin Runtime\n(Action Hooks/Logic)")
        
        # Web UI
        web_ui = web.Nginx("BTCPay Web UI")
        
        # Blockchain Nodes
        blockchain_svc = Container("Blockchain Node Services")
        bitcoin_core = database.BitcoinCore("Bitcoin Core\n(Full Node)")
        nbxplorer = database.PostgreSQL("NBXplorer DB\n(UTXO Index)")
        redis_cache = queue.Redis("Cache & Pub/Sub")
        ln_data = database.MongoDB("Lightning Network Data")
        
        # Wallets & Security
        wallet_sec = Container("Wallet & Security")
        vault = security.Vault("Secret Management")
        psbt_tool = language.Python("PSBT Exporter\n(Air-Gapped Signing)")
        plugin_logic = language.CSharp("Plugin Logic\n(Shopify/WC Integration)")
        
        # External Integrations
        integrations = Container("E-Commerce & Platform Integrations")
        shopify_proxy = web.Nginx("Shopify App Proxy")
        woocommerce_proxy = web.Nginx("WooCommerce Proxy")
        prestashop_proxy = web.Nginx("PrestaShop Proxy")
        webhook_queue = queue.Redis("Webhook Queue\n(HMAC-SHA256)")

        # Internal Connections
        greenfield_api >> nbxplorer
        greenfield_api >> ln_data
        plugin_runtime << greenfield_api
        plugin_logic << plugin_runtime
        
        vault >> greenfield_api
        vault >> plugin_logic
        
        shopify_proxy << plugin_logic
        woocommerce_proxy << plugin_logic
        prestashop_proxy << plugin_logic
        webhook_queue >> plugin_runtime

    # Connectors for Core Engine
    web_ui >> greenfield_api
    web_ui << api_layer
    bitcoin_core >> nbxplorer
    vault << bitcoin_core

    # --- Section 3: Deployment & Dev Ecosystem ---
    deploy_ecosystem = Container("Developer & Deployment Ecosystem")

    with Cloud("Raspberry Pi / Bare Metal / SaaS"):
        deployment_scripts = Container("Deployment & Optimization")
        
        # Scripts
        bash_up = language.Bash("btcpay-up.sh / down.sh")
        bash_install = language.Bash("btcpayserver-rpi4-install.sh")
        docker_comp = container.DockerCompose("docker-compose.yml")
        
        # Hardware/Infra
        external_ssd = storage.SSD("External DB Mounts\n(Protect Host OS)")
        firewall = security.Firewall("Tor / SSH Tunneling / Nginx Proxy")
        ssh_mgmt = network.SSH("Remote Management")

        # Logic
        bash_up >> docker_comp
        bash_install >> docker_comp
        docker_comp >> bitcoin_core
        docker_comp >> nbxplorer
        docker_comp >> redis_cache
        
        external_ssd << nbxplorer
        firewall >> ssh_mgmt
        firewall >> static_site # Doc site also uses this

    # --- Cross-System Interactions ---
    # Doc Pipeline feeds the Core Engine content/logic
    prep_markdown >> plugin_logic
    merge_api >> greenfield_api
    
    # Core Engine feeds External Integrations
    plugin_logic >> shopify_proxy
    plugin_logic >> woocommerce_proxy
    
    # Deployment supports Core Engine
    docker_comp >> bitcoin_core
    docker_comp >> nbxplorer

    # Styles
    doc_pipeline["color"] = "#3498db"
    core_engine["color"] = "#2ecc71"
    deploy_ecosystem["color"] = "#f1c40f"