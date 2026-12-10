from diagrams import Graph, Node, Edge
from diagrams.programming.framework import React, Angular, TypeScript, Vue, NextJs, Express, NestJs
from diagrams.programming.language import JavaScript, Python
from diagrams.generic.generic import Documentation
from diagrams.onprem.vcs import Git, Github
from diagrams.generic.network import Internet
from diagrams.aws.network import CloudFront, Route53
from diagrams.generic.os import LinuxGeneral
from diagrams.programming.framework import Redux
import os

# Create a layered architecture graph
dig = Graph("Frontend Interview Questions Repository Architecture", direction="LR")

# Define clusters for different layers
layer_web_fundamentals = Cluster("Core Web Technologies", [
    Node("HTML Fundamentals", shape="Box"),
    Node("CSS Theory (BFC/Box Model)", shape="Box"),
    Node("JavaScript Basics", shape="Box"),
    Node("HTTP/HTTPS Protocols", shape="Server"),
    Node("DNS & Networking", shape="Server")
])

layer_js_ecosystem = Cluster("JavaScript & Data Structures", [
    Node("ES6+ Syntax", shape="Box"),
    Node("Design Patterns (Singleton, Observer)", shape="Box"),
    Node("Async Patterns (Event Loop)", shape="Terminal"),
    Node("Algorithms & Big O", shape="Terminal"),
    Node("Data Structures", shape="Terminal")
])

layer_react_stack = Cluster("React Framework Ecosystem", [
    Node("React Core", shape="Terminal"),
    Node("Hooks (useState, useEffect)", shape="Box"),
    Node("Virtual DOM & Diffing", shape="Terminal"),
    Node("Performance (Memoization)", shape="Box"),
    Node("SSR/Hydration", shape="Box"),
    Node("React Router", shape="Terminal")
])

layer_angular_stack = Cluster("Angular Framework Ecosystem", [
    Node("Angular Core", shape="Terminal"),
    Node("Dependency Injection", shape="Terminal"),
    Node("RxJS Observables", shape="Terminal"),
    Node("AOT Compilation", shape="Box"),
    Node("Component Lifecycle", shape="Terminal"),
    Node("Directives & Pipes", shape="Terminal")
])

layer_ts_type_system = Cluster("TypeScript & State Management", [
    Node("TypeScript (Generics, Interfaces)", shape="Box"),
    Node("State Management (Redux)", shape="Terminal"),
    Node("Unidirectional Data Flow", shape="Terminal"),
    Node("Pure Reducers", shape="Box")
])

layer_mobile_tools = Cluster("Mobile & Development Tools", [
    Node("Mobile App Development", shape="Terminal"),
    Node("Mobile Push Notifications", shape="Terminal"),
    Node("CI/CD Pipelines", shape="Terminal"),
    Node("Testing Frameworks", shape="Terminal")
])

layer_backend_services = Cluster("Backend & DevOps Support", [
    Node("Node.js/Express", shape="Server"),
    Node("NestJS", shape="Server"),
    Node("Databases (SQL/NoSQL)", shape="Database"),
    Node("API Gateways", shape="Server"),
    Node("Cloud Infrastructure", shape="Cloud")
])

# Main nodes for external connectivity
git_repo = Node("Git Repository", shape="Terminal")
internet = Node("Internet", shape="Cloud")
cdn = Node("CloudFront CDN", shape="Cloud")
dns = Node("Route53 DNS", shape="Server")
docs = Node("Documentation Hub (Markdown)", shape="Book")

# Add nodes to the graph
dig += [git_repo, internet, cdn, dns, docs]
dig += layer_web_fundamentals
dig += layer_js_ecosystem
dig += layer_react_stack
dig += layer_angular_stack
dig += layer_ts_type_system
dig += layer_mobile_tools
dig += layer_backend_services

# Define connections and relationships
# External Access
dig.add((git_repo, docs, label="Clone", style="dashed"))
dig.add((internet, cdn, label="Traffic"))
dig.add((cdn, docs, label="Serve"))
dig.add((dns, cdn, label="Resolve"))

# Layer Dependencies (Foundation -> Frameworks)
# Web Tech -> JS
dig.add((layer_web_fundamentals, layer_js_ecosystem, label="Foundation"))
# JS -> Frameworks
dig.add((layer_js_ecosystem, layer_react_stack, label="Core Logic"))
dig.add((layer_js_ecosystem, layer_angular_stack, label="Core Logic"))
# Frameworks -> State
dig.add((layer_react_stack, layer_ts_type_system, label="State Integration"))
dig.add((layer_angular_stack, layer_ts_type_system, label="State Integration"))

# Cross-cutting concerns
dig.add((layer_ts_type_system, layer_react_stack, label="Type Safety"))
dig.add((layer_ts_type_system, layer_angular_stack, label="Type Safety"))

# Backend Support
dig.add((layer_backend_services, layer_react_stack, label="API Calls"))
dig.add((layer_backend_services, layer_angular_stack, label="API Calls"))
dig.add((layer_backend_services, layer_mobile_tools, label="Mobile APIs"))

# Draw
os.system("dot -Tpng architecture_view.svg -o architecture_view.png")