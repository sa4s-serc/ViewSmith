from diagrams import Cluster, Diagram, Node, Edge, Shape
from diagrams.aws.network import LoadBalancer
from diagrams.onprem.network import Nginx, Consul
from diagrams.onprem.database import PostgreSQL, Cassandra, MySQL
from diagrams.onprem.inmemory import Redis, Memcached
from diagrams.onprem.queue import Kafka
from diagrams.onprem.storage import S3
from diagrams.programming.pattern import Model as ModelNode
from diagrams.programming.pattern import View
from diagrams.programming.pattern import Controller
from diagrams.programming.pattern import Repository
from diagrams.programming.framework import Spring
from diagrams.programming.language import Java
from diagrams.programming.framework import Dubbo
from diagrams.programming.language import JavaScript
from diagrams.programming.pattern import ServiceLocator
from diagrams.programming.pattern import Observer
from diagrams.programming.pattern import Factory

diagram = Diagram("leekoko_Java-Web Monorepo Architecture", show=False, style="rounded")

# 1. Presentation Layer
browser = Node("Browser Client", shape="ellipse", color="lightblue")
external_lb = Node("External Load Balancer", shape="box", style="rounded", color="lightgray")
nginx = Node("Nginx (Reverse Proxy)", shape="box", style="rounded", color="lightyellow")

# 2. Application Layer (SourceCode Modules)
book_sys = Node("BookSys Module (MVC)", shape="cylinder", color="lightgreen")
online_mall = Node("OnlineMall Module (E-commerce)", shape="cylinder", color="lightgreen")
crawler = Node("Crawler Module (Scraping)", shape="cylinder", color="lightorange")
shiro_web = Node("ShiroWeb Module (Security)", shape="cylinder", color="lightpurple")
adaptive_lb = Node("Adaptive LB (Dubbo)", shape="cylinder", color="lightcyan")
robot_chat = Node("RobotChat (WebSocket)", shape="cylinder", color="lightpink")

# 3. Infrastructure & Middleware Layer
db_core = Node("PostgreSQL (Core DB)", shape="cylinder", color="lightblue")
db_cache = Node("Redis (Cache/Session)", shape="cylinder", color="lightyellow")
db_analytics = Node("Cassandra (Analytics)", shape="cylinder", color="lightcyan")
db_legacy = Node("MySQL (Legacy)", shape="cylinder", color="lightgreen")
cache_mem = Node("Memcached (Cluster)", shape="cylinder", color="lightyellow")
queue_kafka = Node("Kafka (Message Queue)", shape="cylinder", color="lightorange")
storage_s3 = Node("S3 (Object Storage)", shape="cylinder", color="lightgray")

# 4. Build & DevOps Layer
github = Node("Github (VCS)", shape="box", style="rounded", color="lightgray")
jenkins = Node("Jenkins (CI/CD)", shape="box", style="rounded", color="lightgray")
maven = Node("Maven (Build Tool)", shape="box", style="rounded", color="lightgray")

# 5. Documentation Layer
doc_foundations = Node("doc/ (Foundations)", shape="note", color="lightcyan")
docs_design = Node("docs/ (System Design)", shape="note", color="lightcyan")
know_doc = Node("knowDoc/ (Patterns)", shape="note", color="lightcyan")
pro_doc = Node("proDoc/ (Case Studies)", shape="note", color="lightcyan")
bad_genius = Node("badGenius (Debugging)", shape="note", color="lightcyan")

# Connections & Styles
# External to Application
external_lb -> nginx
nginx -> book_sys
nginx -> online_mall
nginx -> crawler
nginx -> shiro_web
nginx -> adaptive_lb
nginx -> robot_chat

# Application to Infrastructure
book_sys -> db_core
book_sys -> cache_mem
book_sys -> queue_kafka
book_sys -> storage_s3

online_mall -> db_core
online_mall -> db_cache
online_mall -> kafka = queue_kafka

crawler -> db_analytics
shiro_web -> db_core
adaptive_lb -> db_core
adaptive_lb -> kafka = queue_kafka
robot_chat -> db_analytics

# Application to Application (Dubbo)
adaptive_lb -> book_sys
adaptive_lb -> online_mall
adaptive_lb -> robot_chat

# DevOps to Application
jenkins -> github
jenkins -> book_sys
jenkins -> online_mall
jenkins -> crawler
jenkins -> shiro_web
jenkins -> adaptive_lb
jenkins -> robot_chat

# Documentation to Application (Learning Path)
doc_foundations -> book_sys
doc_foundations -> shiro_web
docs_design -> adaptive_lb
know_doc -> book_sys
know_doc -> shiro_web
pro_doc -> online_mall

# Visual Styling for specific patterns
# Using Edge styles to represent different architectural flows
diagram += Edge("BookController", book_sys, db_core, style="dashed")
diagram += Edge("Dubbo RPC", adaptive_lb, online_mall, style="dotted", color="red")
diagram += Edge("WebSocket", robot_chat, db_analytics, style="dashed", color="purple")

# Render
diagram.render()