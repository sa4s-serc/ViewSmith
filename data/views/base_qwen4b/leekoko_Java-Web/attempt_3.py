from diagrams import Diagram, Node, Edge, Cluster, Shape, Link
from diagrams.programming.pattern import Model, View, Controller, Repository, Service
from diagrams.programming.framework import Spring, Dubbo, Tomcat
from diagrams.programming.language import Java, JavaScript, SQL
from diagrams.programming.flowchart import StartEnd, Decision, Loop
from diagrams.onprem.database import MySQL, PostgreSQL, Redis, Cassandra
from diagrams.onprem.network import Nginx, LoadBalancer, Nginx
from diagrams.onprem.inmemory import Memcached
from diagrams.onprem.queue import Kafka
from diagrams.onprem.storage import S3
from diagrams.onprem.vcs import Github, Gitlab
from diagrams.onprem.monitoring import Prometheus, Grafana, Jaeger, Kibana
from diagrams.onprem.ci import Jenkins, CircleCI, ArgoCD
from diagrams.onprem.iac import Terraform
from diagrams.programming.concepts import Http, WebSocket
from diagrams.programming.framework import MyBatis, Shiro

diagram = Diagram("leekoko_Java-Web Monorepo Architecture", show=False, style="rounded")

# --- 1. Presentation & Client Layer (doc/ & SourceCode) ---
# Documentation Hierarchy
doc_fund = Node("doc/ (Foundations)", shape="note", color="lightcyan", margin=0.5)
doc_design = Node("docs/ (System Design)", shape="note", color="lightcyan", margin=0.5)
doc_patterns = Node("knowDoc/ (Patterns)", shape="note", color="lightcyan", margin=0.5)
doc_case = Node("proDoc/ (Case Studies)", shape="note", color="lightcyan", margin=0.5)
doc_debug = Node("badGenius (Debugging)", shape="note", color="lightcyan", margin=0.5)

# Source Code Modules (Monorepo Structure)
book_sys = Node("BookSys (MVC)", shape="box", color="lightgreen", style="rounded")
online_mall = Node("OnlineMall (E-commerce)", shape="box", color="lightgreen", style="rounded")
crawler = Node("Crawler (Scraping)", shape="box", color="lightorange", style="rounded")
shiro_web = Node("ShiroWeb (Security)", shape="box", color="lightpurple", style="rounded")
adaptive_lb = Node("Adaptive LB (Dubbo)", shape="box", color="lightcyan", style="rounded")
robot_chat = Node("RobotChat (WebSocket)", shape="box", color="lightpink", style="rounded")
session_test = Node("Session_T (State Mgmt)", shape="box", color="lightyellow", style="rounded")

# External Clients
browser = Node("Browser Client", shape="ellipse", color="lightblue")
api_client = Node("API Client (Dubbo/WebSocket)", shape="ellipse", color="lightblue")

# --- 2. Infrastructure & Middleware Layer ---
# Databases
db_mysql = Node("MySQL (Legacy Core)", shape="cylinder", color="lightblue", style="rounded")
db_postgres = Node("PostgreSQL (Analytics)", shape="cylinder", color="lightgreen", style="rounded")
db_redis = Node("Redis (Cache/Session)", shape="cylinder", color="lightyellow", style="rounded")
db_cassandra = Node("Cassandra (Time Series)", shape="cylinder", color="lightcyan", style="rounded")

# Middleware & Storage
mq_kafka = Node("Kafka (Message Queue)", shape="cylinder", color="lightorange", style="rounded")
mem_cache = Node("Memcached (Cluster)", shape="cylinder", color="lightyellow", style="rounded")
obj_storage = Node("S3 (Object Storage)", shape="cylinder", color="lightgray", style="rounded")
zookeeper = Node("ZooKeeper (Coordination)", shape="cylinder", color="lightpurple", style="rounded")

# Network & Security
external_lb = Node("External Load Balancer", shape="box", color="lightgray", style="rounded")
internal_lb = Node("Internal LB (Nginx/Dubbo)", shape="box", color="lightgray", style="rounded")

# --- 3. DevOps & Build Ecosystem ---
vcs = Node("VCS (Git/Github)", shape="box", color="lightgray", style="rounded")
ci_cd = Node("CI/CD (Jenkins/Gitlab)", shape="box", color="lightgray", style="rounded")
ia = Node("Infrastructure as Code (Terraform)", shape="box", color="lightgray", style="rounded")
deploy = Node("Deployment (Tomcat/Docker)", shape="box", color="lightgray", style="rounded")

# Monitoring & Observability
metrics = Node("Prometheus (Metrics)", shape="box", color="lightorange", style="rounded")
logs = Node("Kibana (Logs)", shape="box", color="lightorange", style="rounded")
tracing = Node("Jaeger (Distributed Tracing)", shape="box", color="lightorange", style="rounded")

# --- 4. Connectors & Logic ---
# Connections: External to Application
browser -> external_lb
api_client -> internal_lb

# Connections: Load Balancers to Modules
external_lb -> internal_lb
internal_lb -> book_sys
internal_lb -> online_mall
internal_lb -> crawler
internal_lb -> shiro_web
internal_lb -> adaptive_lb
internal_lb -> robot_chat
internal_lb -> session_test

# Connections: Modules to Infrastructure (Persistence)
book_sys -> db_mysql
book_sys -> db_redis
book_sys -> mq_kafka
crawler -> db_cassandra

# Connections: Modules to Middleware (Caching/Coordination)
online_mall -> db_redis
online_mall -> mem_cache
shiro_web -> db_redis
adaptive_lb -> zookeeper
robot_chat -> db_redis # WebSocket often uses Redis for pub/sub

# Connections: Modules to Modules (Dubbo RPC)
adaptive_lb -> online_mall # Service discovery
adaptive_lb -> book_sys # RPC calls
adaptive_lb -> shiro_web # Auth service

# Connections: Monitoring & Observability
book_sys -> metrics
book_sys -> logs
book_sys -> tracing
online_mall -> metrics
shiro_web -> logs

# Connections: DevOps & Build
vcs -> ci_cd
ci_cd -> deploy
deploy -> book_sys
deploy -> online_mall
ia -> deploy

# Connections: Documentation to Modules (Learning Path)
doc_fund -> book_sys
doc_fund -> shiro_web
doc_design -> crawler
doc_patterns -> adaptive_lb
doc_case -> online_mall
doc_debug -> book_sys

# --- Styling for Patterns ---
# AOP (Cross cutting concerns like logging in Shiro)
diagram += Edge(book_sys, shiro_web, label="AOP/Filter Chain", style="dashed", color="red")
# MVC Pattern
diagram += Edge(book_sys, db_mysql, label="Model", style="solid")
diagram += Edge(book_sys, browser, label="View")
diagram += Edge(book_sys, shiro_web, label="Controller")
# Dubbo RPC
diagram += Edge(adaptive_lb, online_mall, label="Dubbo RPC", style="dotted", color="orange")
# WebSocket
diagram += Edge(robot_chat, api_client, label="WebSocket", shape="None", style="dashed", color="purple")
# Session Management
diagram += Edge(session_test, db_redis, label="Session Store", style="dotted", color="blue")

# Render
diagram.render()