from diagrams import Diagram, Cluster, SubGraph
from diagrams.programming.language import Python, JavaScript, TypeScript
from diagrams.programming.framework import React, Angular, Vue
from diagrams.onprem.database import MySQL, MongoDB, NoSQL
from diagrams.onprem.web import Nginx, Apache
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.security import Firewall, WAF
from diagrams.onprem.iac import Terraform, Pipelines
from diagrams.generic import Cloud
from diagrams.k8s import K8s, Pod, Deployment

with Diagram("Front-End Interview Questions Repository Architecture", show_owner=True):
    
    # --- Layer: Infrastructure & Tooling ---
    with Cluster("Infrastructure & CI/CD Pipeline") as infra:
        terraform = Terraform("Infrastructure as Code")
        pipeline = Pipelines("CI/CD Pipeline")
        nginx = Nginx("Web Server (Serving Docs)")
        k8s_cluster = K8s("Kubernetes Cluster")
        
        terraform >> pipeline
        pipeline >> nginx
        pipeline >> k8s_cluster
    
    # --- Layer: Core Web Technologies (Browser Internals) ---
    with Cluster("Core Web & Browser Engine") as browser_layer:
        browser = Cloud("Modern Browser (Chrome/Firefox)")
        rendering_pipeline = SubGraph("Rendering Pipeline")
        with rendering_pipeline:
            html = Python("HTML Parser")
            dom = JavaScript("DOM Tree")
            cssom = JavaScript("CSSOM")
            layout = JavaScript("Layout Engine")
            paint = JavaScript("Painting")
            
            html >> dom
            cssom >> dom
            dom >> layout
            layout >> paint
            paint >> browser
        
        network_layer = SubGraph("Network & Storage")
        with network_layer:
            tls = Firewall("TLS Handshake")
            cache = NoSQL("HTTP Cache / CDN")
            storage = SubGraph("Client Storage")
            with storage:
                cookies = JavaScript("Cookies")
                local = JavaScript("localStorage")
                session = JavaScript("sessionStorage")
            
            tls >> browser
            cache >> browser
            storage >> browser
    
    # --- Layer: JavaScript Core Mechanics ---
    with Cluster("JavaScript Core Mechanics") as js_layer:
        ec = Python("Execution Context")
        event_loop = Python("Event Loop (Call Stack, Microtasks, Macrotasks)")
        async_js = JavaScript("Async/Await & Promises")
        closures = Python("Closures & Scoping")
        
        ec >> event_loop
        event_loop >> async_js
        closures >> async_js
        async_js >> browser
    
    # --- Layer: Framework Ecosystem (Angular & React) ---
    with Cluster("Framework Ecosystem") as framework_layer:
        # React Ecosystem
        react = React("React")
        redux = SubGraph("Redux State Management")
        with redux:
            store = Python("Store (Single Source of Truth)")
            action = Python("Actions")
            reducer = Python("Reducers (Pure)")
            middleware = Python("Middleware (Thunk/Saga)")
            
            store << action
            store >> reducer
            reducer >> store
            middleware >> store
            store >> react
        
        # Angular Ecosystem
        angular = Angular("Angular")
        rxjs = JavaScript("RxJS (Observables)")
        di = Python("Dependency Injection")
        
        # Relationships
        react << redux
        angular << rxjs
        angular << di
        
        # Frameworks talking to Browser
        react >> browser
        angular >> browser
    
    # --- Layer: Data Structures & Algorithms ---
    with Cluster("Data Structures & Algorithms (DSA)") as dsa_layer:
        dsa = SubGraph("Algorithmic Problem Solving")
        with dsa:
            arrays = Python("Arrays & Linked Lists")
            trees = Python("Trees & Graphs")
            complexity = Python("Big O Notation")
            recursion = Python("Recursion")
            
            arrays >> complexity
            trees >> complexity
            recursion >> trees
            dsa >> browser

    # --- Layer: Observability & Maintenance ---
    with Cluster("Observability & Maintenance") as obs_layer:
        prometheus = Prometheus("Performance Metrics")
        grafana = Grafana("Visualization & Analytics")
        security_audit = WAF("Security Audit (XSS/CORS)")
        
        prometheus >> grafana
        security_audit >> browser

    # --- Connections between Layers ---
    # Tooling builds the system
    terraform >> pipeline
    pipeline >> k8s_cluster
    
    # System serves the content
    nginx >> browser
    k8s_cluster >> browser
    
    # Frameworks rely on JS Core
    react >> js_layer
    angular >> js_layer
    
    # Redux interacts with Browser for UI updates
    redux >> react
    redux >> browser
    
    # Security wraps the application
    security_audit >> nginx
    security_audit >> browser