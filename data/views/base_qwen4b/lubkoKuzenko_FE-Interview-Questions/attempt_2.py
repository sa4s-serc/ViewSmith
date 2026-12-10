from diagrams import Cluster, Graph, Node, Edge
from diagrams.programming.framework import React, Angular, TypeScript, Vue, NextJs, Express, NestJs
from diagrams.programming.language import JavaScript, Python
from diagrams.generic.generic import Documentation
from diagrams.onprem.vcs import Git, Github
from diagrams.generic.network import Internet
from diagrams.aws.network import CloudFront, Route53
from diagrams.generic.os import LinuxGeneral
from diagrams.programming.framework import Redux
from diagrams.programming.language import TypeScript
import os

# Create a graph for the architecture view
dig = Graph("Frontend Interview Questions Repository Architecture", direction="TD")

# Define clusters for different technology stacks
core_cluster = Cluster("Core Web Technologies", [
    Node("HTML", shape="Terminal"),
    Node("CSS", shape="Terminal"),
    Node("JavaScript Basics", shape="Terminal"),
    Node("HTTP/HTTPS", shape="Server"),
    Node("DNS", shape="Server"),
    Node("Event Loop", shape="Terminal"),
    Node("DOM Manipulation", shape="Terminal"),
    Node("Security (SOP/CORS)", shape="Shield")
])

js_cluster = Cluster("JavaScript (ES5/ES6+ & Algorithms)", [
    Node("ES6+ Syntax", shape="Box"),
    Node("Design Patterns", shape="Box"),
    Node("Async Patterns", shape="Box"),
    Node("Memory Management", shape="Terminal"),
    Node("Performance Optimization", shape="Box"),
    Node("Algorithms & Big O", shape="Terminal")
])

data_cluster = Cluster("Data Structures", [
    Node("Arrays & Strings", shape="Terminal"),
    Node("Linked Lists", shape="Box"),
    Node("Trees & Graphs", shape="Terminal"),
    Node("Hash Tables", shape="Terminal"),
    Node("Sorting & Searching", shape="Terminal")
])

react_cluster = Cluster("React Framework", [
    Node("React Core", shape="Terminal"),
    Node("Hooks (useEffect, useState)", shape="Box"),
    Node("Virtual DOM", shape="Terminal"),
    Node("Performance (memo, useCallback)", shape="Box"),
    Node("SSR & Hydration", shape="Box"),
    Node("React Router", shape="Terminal"),
    Node("Redux Integration", shape="Box")
])

angular_cluster = Cluster("Angular Framework", [
    Node("Angular Core", shape="Terminal"),
    Node("Dependency Injection (DI)", shape="Terminal"),
    Node("RxJS Observables", shape="Terminal"),
    Node("AOT Compilation", shape="Box"),
    Node("Component Lifecycle", shape="Terminal"),
    Node("Styling (SCSS/CSS)", shape="Terminal")
])

ts_cluster = Cluster("TypeScript", [
    Node("Interfaces & Types", shape="Box"),
    Node("Generics", shape="Box"),
    Node("Decorators", shape="Box"),
    Node("Strict Mode Configs", shape="Box"),
    Node("Modules & Imports", shape="Terminal")
])

redux_cluster = Cluster("Redux / State Management", [
    Node("Action", shape="Terminal"),
    Node("Reducer (Pure Function)", shape="Terminal"),
    Node("Store", shape="Terminal"),
    Node("Middleware (Thunks/Sagas)", shape="Box"),
    Node("Unidirectional Flow", shape="Arrow")
])

css_cluster = Cluster("CSS Theory & Performance", [
    Node("Box Model", shape="Terminal"),
    Node("Flexbox & Grid", shape="Terminal"),
    Node("Reflow vs Repaint", shape="Terminal"),
    Node("Stacking Contexts", shape="Terminal"),
    Node("BFC & Layout", shape="Terminal"),
    Node("Mobile-First Design", shape="Terminal")
])

reverse_cluster = Cluster("Reverse Interview", [
    Node("Behavioral Questions", shape="Terminal"),
    Node("Soft Skills", shape="Terminal"),
    Node("Onboarding Process", shape="Terminal"),
    Node("Team Dynamics", shape="Terminal")
])

# Define main nodes
root_docs = Node("README.md (Root)", shape="Book")
git_repo = Node("Git Repository", shape="Terminal")
internet_conn = Node("Internet", shape="Cloud")
cdn = Node("CloudFront (CDN)", shape="Cloud")
dns = Node("Route53 (DNS)", shape="Server")

# Add nodes to the graph
dig += root_docs
dig += git_repo
dig += internet_conn
dig += cdn
dig += dns

# Add clusters to the graph
dig += core_cluster
dig += js_cluster
dig += data_cluster
dig += react_cluster
dig += angular_cluster
dig += ts_cluster
dig += redux_cluster
dig += css_cluster
dig += reverse_cluster

# Define connections and relationships
# Git -> Root Docs
dig.add((git_repo, root_docs, style="dashed"))

# Root Docs -> Internet (via CDN and DNS)
dig.add((root_docs, cdn, style="dashed"))
dig.add((root_docs, dns, style="dashed"))

# Global Tech Dependencies
# JavaScript Core -> React, Angular, TypeScript
dig.add((js_cluster, react_cluster, style="dashed"))
dig.add((js_cluster, angular_cluster, style="dashed"))
dig.add((js_cluster, ts_cluster, style="dashed"))

# TypeScript -> React, Angular (Type Safety)
dig.add((ts_cluster, react_cluster, style="dashed"))
dig.add((ts_cluster, angular_cluster, style="dashed"))

# React -> Redux (State Management)
dig.add((react_cluster, redux_cluster, style="dashed"))

# Angular -> RxJS (Observable State)
dig.add((angular_cluster, redux_cluster, style="dashed"))

# CSS Frameworks -> React (Styling)
dig.add((css_cluster, react_cluster, style="dashed"))
dig.add((css_cluster, angular_cluster, style="dashed"))

# Data Structures -> Core Algorithms -> Frameworks
dig.add((data_cluster, js_cluster, style="dashed"))

# Core Web Tech -> Frameworks (Foundation)
dig.add((core_cluster, react_cluster, style="dashed"))
dig.add((core_cluster, angular_cluster, style="dashed"))

# CDN/DNS -> Internet Content
dig.add((cdn, root_docs, style="dashed"))
dig.add((dns, root_docs, style="dashed"))

# Add metadata annotations for maintainability and scalability
# Add a legend or annotation
annotation = Node("Maintainable & Scalable Modular Structure", shape="Cylinder")
dig.add((root_docs, annotation, style="dashed"))

# Render the graph
os.system("dot -Tpng architecture_view.svg -o architecture_view.png")