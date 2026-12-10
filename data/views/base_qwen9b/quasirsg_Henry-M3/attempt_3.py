from diagrams import Diagram, Cluster, Box, Node
from diagrams.programming.language import NodeJS, JavaScript
from diagrams.programming.framework import Express
from diagrams.onprem.databases import InMemoryDb
from diagrams.onprem.queue import TaskQueue
from diagrams.onprem.network import HttpServer
from diagrams.onprem.flowchart import Decision
from diagrams.onprem.monitoring import Prometheus

with Diagram("Node.js & Express Curriculum Architecture", show_nested=False, direction="TB"):

    # Define Core Clusters
    with Cluster("1. Core Execution Environment (V8 + libuv)", style="filled", color="#e1f5fe"):
        # Runtime
        with Box("V8 Engine (JS Runtime)", style="filled", color="#fff9c4"):
            Node("JavaScript Call Stack", shape="process")
            Node("Synchronous Execution", shape="process")
        
        # Concurrency
        with Box("libuv (Concurrency Layer)", style="filled", color="#fff9c4"):
            Node("Task Queue (Callback Queue)", shape="process")
            Node("Event Loop", shape="process")
            Node("Worker Threads", shape="process")
        
        # Data Handling
        Node("Streams (Readable/Writable/Duplex/Transform)", shape="database")
        Node("Module System (CommonJS/ES6)", shape="database")

    # Define Async Patterns Cluster
    with Cluster("2. Asynchronous Patterns (Emitters & Promises)", style="filled", color="#e8f5e9"):
        # Observers
        with Box("Event Emitter (Observer Pattern)", style="filled", color="#c8e6c9"):
            Node("Custom EventEmitter", shape="process")
            Node("Process.stdin/stdout", shape="process")
            Node("Custom Shell (Bash-like)", shape="process")
        
        # Promises
        with Box("Promise Implementation", style="filled", color="#c8e6c9"):
            Node("Native Promises", shape="process")
            Node("Custom Pledge.js (State Machine)", shape="process")
            Node("Promise.all (Parallelism)", shape="process")
            Node("Promise Chaining (Serialism)", shape="process")
            Node("Promisified API Wrappers", shape="process")

    # Define Web Server Cluster
    with Cluster("3. Web Server Architecture", style="filled", color="#f3e5f5"):
        # Raw HTTP
        with Box("Raw HTTP Implementation", style="filled", color="#e1bee7"):
            Node("http.createServer", shape="process")
            Node("Route Handlers (req/res)", shape="process")
            Node("String Templating Engine", shape="process")
        
        # Express
        with Box("Express.js Framework", style="dashed", color="#e1bee7"):
            Node("Middleware Pipeline", shape="process")
            Node("Static Assets", shape="process")
            Node("Body Parsing", shape="process")
            with Box("Modular Routing", style="filled"):
                Node("Custom Router (users/posts)", shape="process")
                InMemoryDb("Global Array Store (Mock DB)", shape="database")

    # Define Testing & Patterns Cluster
    with Cluster("4. Testing & Design Patterns", style="filled", color="#ffe0b2"):
        # TDD
        with Box("TDD Cycle (Red-Green-Refactor)", style="filled", color="#ffcc80"):
            Node("Jasmine (Unit Tests)", shape="process")
            Node("Custom Matchers", shape="process")
            Node("Mocha + Chai (Integration)", shape="process")
            Node("Supertest (HTTP Simulation)", shape="process")
        
        # Patterns
        with Box("Design Patterns Applied", style="filled", color="#ffcc80"):
            Node("Pipeline Pattern (Streams/Middleware)", shape="process")
            Node("Strategy Pattern (Command Dict)", shape="process")
            Node("Decorator Pattern (Promises)", shape="process")
            Node("Factory Pattern (Promise Executor)", shape="process")

    # Define Infrastructure/Metrics
    Node("Prometheus", shape="process")

    # Connections & Flow
    # Core to Async
    with Cluster("Core Drives Async Logic", style="rounded", color="#b2ebf2"):
        Node("Event Loop Drives", shape="arrow")
        Node("Event Loop", loc="r", shape="process") >> Node("Task Queue", loc="r", shape="process") >> Node("Event Loop Drives", loc="r", shape="arrow")
        Node("Synchronous Execution", loc="l", shape="process") >> Node("Event Loop Drives", loc="l", shape="arrow")
    
    # Async to Web
    with Cluster("Async Hands Off to Web", style="rounded", color="#c5cae9"):
        Node("Async Handlers", shape="arrow")
        Node("Custom EventEmitter", loc="l", shape="process") >> Node("Async Handlers", loc="l", shape="arrow")
        Node("Promise Chaining", loc="l", shape="process") >> Node("Async Handlers", loc="l", shape="arrow")
        Node("Custom Pledge.js", loc="l", shape="process") >> Node("Async Handlers", loc="l", shape="arrow")
    
    # Web to Testing
    with Cluster("Web Serves Data to Tests", style="rounded", color="#ffccbc"):
        Node("HTTP Requests/Responses", shape="arrow")
        Node("Mocha + Chai", loc="r", shape="process") >> Node("HTTP Requests/Responses", loc="r", shape="arrow")
        Node("Supertest", loc="r", shape="process") >> Node("HTTP Requests/Responses", loc="r", shape="arrow")
        Node("http.createServer", loc="l", shape="process") >> Node("HTTP Requests/Responses", loc="l", shape="arrow")
    
    # DB Interactions
    Node("Global Array Store", loc="r", shape="database") >> Node("CRUD Operations", loc="r", shape="process")
    Node("Global Array Store", loc="l", shape="database") >> Node("CRUD Operations", loc="l", shape="process")
    
    # Monitoring
    Node("Monitoring & Metrics", shape="arrow")
    Node("Prometheus", loc="r", shape="process") >> Node("Monitoring & Metrics", loc="r", shape="arrow")
    Node("Event Loop", loc="r", shape="process") >> Node("Monitoring & Metrics", loc="r", shape="arrow")