from diagrams import Diagram, Cluster, Node
from diagrams.programming.language import Python, JavaScript, TypeScript
from diagrams.programming.framework import React, Angular, Vue
from diagrams.onprem.database import MySQL, MongoDB, NoSQL
from diagrams.onprem.web import Nginx, Apache
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.security import Firewall, WAF
from diagrams.onprem.iac import Terraform, Pipelines
from diagrams.generic import Cloud
from diagrams.k8s import K8s, Pod, Deployment
from diagrams.programming.flowchart import Sequential, Decision, End
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.storage import S3
from diagrams.aws.network import APIGateway

with Diagram("Front-End Interview Questions Repository Architecture", show_owner=True):

    # --- Layer: Infrastructure & Tooling ---
    with Cluster("Infrastructure & CI/CD Pipeline") as infra:
        terraform = Terraform("Infrastructure as Code")
        pipeline = Pipelines("CI/CD Pipeline")
        nginx = Nginx("Web Server (Serving Docs)")
        k8s_cluster = K8s("Kubernetes Cluster")
        s3_bucket = S3("Documentation Storage")
        
        terraform >> pipeline
        pipeline >> nginx
        pipeline >> k8s_cluster
        pipeline >> s3_bucket
        
        s3_bucket >> nginx
        k8s_cluster >> nginx

    # --- Layer: Core Web Technologies (Browser Internals) ---
    with Cluster("Core Web & Browser Engine") as browser_layer:
        browser = Cloud("Modern Browser (Chrome/Firefox)")
        
        # Rendering Pipeline
        rendering_pipeline = Node("Rendering Pipeline", shape="process")
        rendering_pipeline.label("HTML Parsing → DOM\nCSSOM → Render Tree\nLayout → Paint")
        
        network_layer = Node("Network & Storage", shape="process")
        network_layer.label("TLS Handshake\nHTTP Caching\nStorage (Local/Session)")
        
        rendering_pipeline >> browser
        network_layer >> browser

    # --- Layer: JavaScript Core Mechanics ---
    with Cluster("JavaScript Core Mechanics") as js_layer:
        ec = Node("Execution Context", shape="note")
        ec.label("Hoisting, TDZ, Scope")
        event_loop = Node("Event Loop", shape="process")
        event_loop.label("Call Stack, Microtasks, Macrotasks")
        async_js = Node("Async/Await & Promises", shape="process")
        closures = Node("Closures & Scoping", shape="process")
        
        ec >> event_loop
        event_loop >> async_js
        closures >> async_js
        async_js >> browser

    # --- Layer: Framework Ecosystem (Angular & React) ---
    with Cluster("Framework Ecosystem") as framework_layer:
        # React Ecosystem
        react = React("React")
        redux_store = Node("Redux Store", shape="database")
        redux_store.label("Single Source of Truth")
        
        # Redux Flow
        action_node = Node("Actions", shape="process")
        reducer_node = Node("Reducers", shape="process")
        middleware_node = Node("Middleware (Thunk/Saga)", shape="process")
        
        action_node >> redux_store
        redux_store >> reducer_node
        reducer_node >> redux_store
        middleware_node >> redux_store
        redux_store >> react
        
        # Angular Ecosystem
        angular = Angular("Angular")
        rxjs_node = Node("RxJS (Observables)", shape="process")
        di_node = Node("Dependency Injection", shape="process")
        
        relationships = Node("Framework Relations", shape="hexagon")
        relationships.label("Virtual DOM vs Change Detection")
        
        react << redux_store
        angular << rxjs_node
        angular << di_node
        
        react >> browser
        angular >> browser

    # --- Layer: Data Structures & Algorithms ---
    with Cluster("Data Structures & Algorithms (DSA)") as dsa_layer:
        dsa = Node("Algorithmic Problem Solving", shape="folder")
        arrays = Node("Arrays & Linked Lists", shape="process")
        trees = Node("Trees & Graphs", shape="process")
        complexity = Node("Big O Notation", shape="process")
        recursion = Node("Recursion & Generators", shape="process")
        
        arrays >> complexity
        trees >> complexity
        recursion >> trees
        dsa >> browser

    # --- Layer: Observability & Security ---
    with Cluster("Observability & Security") as obs_layer:
        prometheus = Prometheus("Performance Metrics")
        grafana = Grafana("Visualization & Analytics")
        security_audit = WAF("Security Audit (XSS/CORS)")
        
        prometheus >> grafana
        security_audit >> browser

    # --- Cross-Layer Connections ---
    # Tooling builds the system
    terraform >> pipeline
    pipeline >> k8s_cluster
    
    # System serves the content
    nginx >> browser
    k8s_cluster >> browser
    
    # Frameworks rely on JS Core
    react >> js_layer
    angular >> js_layer
    
    # Security wraps the application
    security_audit >> nginx
    security_audit >> browser

    # Annotations for Pedagogical Strategies
    annotation_node = Node("Pedagogical Strategy", shape="note")
    annotation_node.label("Progressive Disclosure:\nQuestion → Answer → Code")
    
    annotation_node >> browser_layer
    annotation_node >> js_layer
    annotation_node >> framework_layer

    # Styling for clarity
    javascript_elements = [async_js, closures, event_loop, arrays, trees, complexity, recursion, action_node, reducer_node, middleware_node, rxjs_node]
    for elem in javascript_elements:
        elem.fillcolor = "lightblue"
        elem.strokecolor = "darkblue"
        elem.stroke = "1"

    framework_elements = [react, angular]
    for elem in framework_elements:
        elem.fillcolor = "lightyellow"
        elem.strokecolor = "darkorange"
        elem.stroke = "1"