from diagrams import Diagram, Cluster
from diagrams.onprem.client import Users
from diagrams.programming.language import PHP
from diagrams.programming.framework import CodeIgniter
from diagrams.onprem.application import Controllers
from diagrams.onprem.database import Database
from diagrams.onprem.data import ORM
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.security import Firewall
from diagrams.onprem.cdn import CDN
from diagrams.programming.web import JS, HTML
from diagrams.onprem.ci import Apache

with Diagram("Batatero Arquitetura PHP00 - MVC & Layered Repository", show=False):
    with Cluster("Infrastructure (Linux/Apache)", title="Infrastructure"):
        with Cluster("Network Layer"):
            internet = Users()
            firewall = Firewall()
            webserver = Apache()
            cdn = CDN()
        with Cluster("Application Server (CodeIgniter 2.1.3)", title="App Server"):
            front_controller = Controllers("Front Controller\n(index.php)")
            controller = Controllers("Controllers\n(ctusuario.php)")
            facade = Controllers("Facade")
            business = Controllers("Business Layer")
            dao = Controllers("DAO Layer\n(GenericDAO)")
            entity = Controllers("Entities")
            
            with Cluster("CodeIgniter Core"):
                ci_core = CodeIgniter("CodeIgniter 2.1.3")
                
            with Cluster("Doctrine ORM 2.3.2"):
                doctrine = ORM("Doctrine ORM Engine")
                dbal = ORM("DBAL")
                
            with Cluster("Third Party Libraries"):
                jquery = JS("jQuery 1.7.2")
                price_format = JS("price_format.js")
                generic_obj = Controllers("ObjGeneric")
        with Cluster("Data Persistence Layer"):
            pgsql = PostgreSQL()
            mysql = MySQL()
        with Cluster("Security & Access"):
            htaccess = Firewall(".htaccess Rules")
            input_sanit = Controllers("Input Sanitization")
    with Cluster("Presentation Layer"):
        views = HTML("Views (PHP Templates)")
        assets = HTML("Assets (CSS/JS)")
    with Cluster("Cross-Cutting Concerns"):
        config = Controllers("Config & Routes")
        hooks = Controllers("Hooks System")
        cache = Controllers("Caching")

    # Internet to Firewall
    internet >> firewall
    firewall >> webserver
    cdn >> webserver
    webserver >> front_controller
    
    # Front Controller to CI Core
    front_controller >> ci_core
    
    # Controllers interact with Layers
    controller >> facade
    facade >> business
    business >> dao
    dao >> doctrine
    dao >> dbal
    
    # Persistence
    doctrine >> pgsql
    doctrine >> mysql
    
    # Presentation Flow
    views << controller
    assets << views
    controller >> input_sanit
    
    # Metadata connections
    config << ci_core
    config >> controller
    hooks >> ci_core
    cache << ci_core