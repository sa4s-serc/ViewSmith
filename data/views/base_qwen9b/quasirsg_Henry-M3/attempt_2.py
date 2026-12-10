from diagrams import Cluster, Diagram, Entity
from diagrams.programming.language import NodeJS, JavaScript
from diagrams.programming.framework import Express
from diagrams.onprem.databases import InMemoryDb
from diagrams.onprem.flowchart import PreparedProcess
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams import Box

with Diagram("Node.js & Express Curriculum Architecture", show_nested=False):
    
    # 1. Core Execution Environment
    Cluster("1. Core Execution (V8 + libuv)", dir="N", style="filled") as CoreEnv:
        with Box("V8 Engine (JS Runtime)", style="filled"):
            NodeJS("JavaScript Call Stack")
            PreparedProcess("Synchronous Execution")
        with Box("libuv (Concurrency Layer)", style="filled"):
            PreparedProcess("Task Queue (Callback Queue)")
            PreparedProcess("Event Loop")
            PreparedProcess("Worker Threads")
        NodeJS("Streams (Readable/Writable/Duplex/Transform)")
        NodeJS("Module System (CommonJS/ES6)")

    # 2. Asynchronous Patterns
    Cluster("2. Async Patterns (Emitters & Promises)", dir="N", style="filled") as AsyncPatterns:
        with Box("Event Emitter (Observer Pattern)", style="filled"):
            NodeJS("Custom EventEmitter")
            NodeJS("Process.stdin/stdout")
            NodeJS("Custom Shell (Bash-like)")
        with Box("Promise Implementation", style="filled"):
            NodeJS("Native Promises")
            NodeJS("Custom Pledge.js (State Machine)")
            PreparedProcess("Promise.all (Parallelism)")
            PreparedProcess("Promise Chaining (Serialism)")
            NodeJS("Promisified API Wrappers")

    # 3. Web Server Architecture
    Cluster("3. Web Server Architecture", dir="N", style="filled") as WebArch:
        with Box("Raw HTTP Implementation", style="filled"):
            NodeJS("http.createServer")
            NodeJS("Route Handlers (req/res)")
            NodeJS("String Templating Engine")
        with Box("Express.js Framework", style="dashed"):
            Express("Middleware Pipeline")
            Express("Static Assets")
            Express("Body Parsing")
            with Box("Modular Routing", style="filled"):
                NodeJS("Custom Router (users/posts)")
                InMemoryDb("Global Array Store (Mock DB)")

    # 4. Testing & Design Patterns
    Cluster("4. Testing & Design Patterns", dir="N", style="filled") as Testing:
        with Box("TDD Cycle (Red-Green-Refactor)", style="filled"):
            NodeJS("Jasmine (Unit Tests)")
            NodeJS("Custom Matchers")
            NodeJS("Mocha + Chai (Integration)")
            NodeJS("Supertest (HTTP Simulation)")
        with Box("Design Patterns Applied", style="filled"):
            PreparedProcess("Pipeline Pattern (Streams/Middleware)")
            PreparedProcess("Strategy Pattern (Command Dict)")
            PreparedProcess("Decorator Pattern (Promises)")
            PreparedProcess("Factory Pattern (Promise Executor)")

    # Connectors & Data Flow
    CoreEnv >> NodeJS("Event Loop Drives") >> AsyncPatterns
    AsyncPatterns >> NodeJS("Async Handlers") >> WebArch
    WebArch >> NodeJS("HTTP Requests/Responses") >> Testing
    InMemoryDb >> NodeJS("CRUD Operations") >> WebArch
    Prometheus >> NodeJS("Monitoring & Metrics") >> CoreEnv