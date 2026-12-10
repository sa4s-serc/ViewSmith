# Bunny Code Architectural View

```python
from diagrams import Diagram, Cluster
from diagrams.onprem.client import User
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import MySQL
from diagrams.onprem.database import InfluxDB
from diagrams.onprem.database import Redis
from diagrams.onprem.network import Socket
from diagrams.onprem.compute import Server
from diagrams.onprem.programming import NodeJS
from diagrams.onprem.programming import Docker
from diagrams.onprem.network import Prometheus

with Diagram("Bunny Code - Online Coding-Learning Platform Architecture", filename="bunny_code_architecture", direction="LR"):
    
    # ===========================
    # Client Layer
    # ===========================
    browser = User("Online Coding-Learning Platform\n(Static Frontend)")
    
    # ===========================
    # Presentation / Web Layer
    # ===========================
    with Cluster("Web & API Layer (Node.js/Express)"):
        nginx = Nginx("Nginx Reverse Proxy")
        api = NodeJS("Express API\n/app.js\n- Serves static frontend\n- Mounts /api/${API_VERSION}")
        
        api.auth = Socket("Socket.IO Server\n/socket.js\n- JWT auth middleware\n- battle_controller\n- editor_controller\n- socket_controller")
        
        validation = NodeJS("Centralized Validation\n/server/services/validation.js")
        jwt_service = NodeJS("JWT Authentication\n/server/services/auth.js")
        
        with Cluster("Request Flow: Routes -> Controllers -> Models/Services"):
            routes = NodeJS("Express Routes\n/server/routes/*\n- user, compiler, project, battle")
            controllers = NodeJS("Controllers\n/server/controllers/*")
            
            with Cluster("Data Access & Services"):
                models = NodeJS("Models (MySQL DAO)\n/server/models/*\n- file, record, version, battle, user, project")
                services = NodeJS("Services\n/server/services/*\n- compile() as service\n- sandbox execution")
                
                sandbox_factory = NodeJS("SandboxFactory\n(Factory Pattern)\n- Workspace\n- BattleValley")
                
                with Cluster("Sandbox Execution (Docker)"):
                    workspace_sandbox = Docker("Workspace Sandbox\n/workspace_sandbox.sh\n- 10s timeout, 20MB memory")
                    battle_sandbox = Docker("Battle Sandbox\n/battle_sandbox.sh\n- 3 compile chances per user")
                    
                    battle_hosts = Server("Remote Sandbox Hosts\n(Self-hosted Docker)")
                    
                    # ===========================
                    # Data Layer
                    # ===========================
                    db = MySQL("MySQL Database\n/server/utils/rmdb.js\n- file, record, version tables\n- battle table\n- editing flag for edit locks")
                    influxdb = InfluxDB("InfluxDB\n- Time-series for code-change history\n- Replay rendering")
                    redis = Redis("Redis Cache\n/server/utils/cache.js\n- Battle rooms (hashes)\n- Edit locks\n- Redis per-version socket ownership\n- WATCH/EXEC atomic writes")
                    prometheus = Prometheus("Prometheus (Remote Hosts)\n- Health-check CPU/memory metrics\n- Port 9100 monitoring")
                    s3 = Nginx("S3 Object Storage\n/server/services/auth.js\n- File uploads")
                    
                    # ===========================
                    # Relationships - Client Layer
                    # ===========================
                    browser >> Nginx("HTTP/WebSocket")
                    Nginx >> api("Proxy to Express")
                    
                    # ===========================
                    # Web Layer - Internal
                    # ===========================
                    api >> validation("Validation middleware")
                    api >> jwt_service("JWT middleware")
                    api >> routes("Mounts routes")
                    routes >> controllers("Route handlers")
                    controllers >> models("Data access")
                    controllers >> services("Business logic")
                    routes >> controllers("Business logic")
                    
                    # ===========================
                    # Services to Data & Sandboxes
                    # ===========================
                    services >> models("SQL queries")
                    services >> sandbox_factory("Sandbox selection")
                    services >> jwt_service("Token auth")
                    services >> s3("File uploads")
                    services >> redis("Ephemeral state")
                    
                    # ===========================
                    # Sandbox Execution
                    # ===========================
                    sandbox_factory >> workspace_sandbox("Workspace")
                    sandbox_factory >> battle_sandbox("BattleValley")
                    
                    workspace_sandbox >> battle_hosts("SSH/SCP to remote host")
                    battle_sandbox >> battle_hosts("SSH/SCP to remote host")
                    
                    # ===========================
                    # Data Layer Relationships
                    # ===========================
                    models >> db("MySQL pool")
                    controllers >> db("Direct MySQL queries")
                    db >> influxdb("Replay history")
                    services >> influxdb("Code-change history")
                    controllers >> redis("Ephemeral state")
                    services >> redis("Ephemeral state")
                    
                    # ===========================
                    # Battle Mechanics (Feature)
                    # ===========================
                    api.auth >> redis("Battle rooms coordination")
                    redis >> prometheus("Health monitoring")
                    battle_sandbox >> redis("Broadcast coordination")
                    redis >> battle_hosts("Status sync")
                    
                    # ===========================
                    # WebSocket Event Flow (Dynamic Behavior)
                    # ===========================
                    browser >> api.auth("WebSocket events\n- battle invite/accept\n- code broadcast\n- killMe (unhandled) gap")
                    
                    # ===========================
                    # Security & Auth Flow
                    # ===========================
                    browser >> Nginx("HTTPS")
                    jwt_service >> api.auth("Token verification")
                    
                    # ===========================
                    # Deployment & Infrastructure
                    # ===========================
                    with Cluster("Deployment (Docker Compose / EC2 + pm2)"):
                        docker_compose = Nginx("Docker Compose\n- web, redis, MySQL, nginx")
                        deploy = NodeJS("CI/CD Deploy\n/.github/workflows/deploy.yml\n- SSH to EC2\n- pm2 restart socket")
                        
                        docker_compose >> api("Containerized services")
                        docker_compose >> db("MySQL container")
                        docker_compose >> redis("Redis container")
                        deploy >> api("Production deployment")
```