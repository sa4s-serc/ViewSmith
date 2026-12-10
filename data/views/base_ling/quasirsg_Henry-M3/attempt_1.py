```plantuml
@startuml
!define box/corner [draw=0,fill=0,stroke=0]
!define box/inner [draw=0,fill=1,stroke=1]

skinparam classAttributeIconSize 0
skinparam classFontSize 11
skinparam classAttributeIconSize 0

title Node.js Learning Lab (Quasirsg/Henry-M3) — Architectural View

left to right direction

' ==========================================
' MODULE 01 — Core Node.js Concepts
' ==========================================
node V8Engine {
  draw=0,fill=0,stroke=1
  label "V8 Engine (Google)"
  fontname="Arial"
  fontsize=10
}
node CommonJS_Modules {
  draw=0,fill=0,stroke=1
  label "CommonJS Modules\n(require / module.exports)"
  fontname="Arial"
  fontsize=10
}
node EventEmitter {
  draw=0,fill=0,stroke=1
  label "EventEmitter (Core)"
  fontname="Arial"
  fontsize=10
}
node EventLoop {
  draw=0,fill=0,stroke=1
  label "Event Loop (libuv + Task Queues)"
  fontname="Arial"
  fontsize=10
}
node Streams_Buffers {
  draw=0,fill=0,stroke=1
  label "Streams, Buffers & Pipes\n(fs.createReadStream, fs.createWriteStream)"
  fontname="Arial"
  fontsize=10
}
node Basic_HTTP_Server {
  draw=0,fill=0,stroke=1
  label "Basic HTTP Server\n(basico.js)"
  fontname="Arial"
  fontsize=10
}
node JSON_Server {
  draw=0,fill=0,stroke=1
  label "JSON Server\n(jsonserver.js)"
  fontname="Arial"
  fontsize=10
}
node Routing_Server {
  draw=0,fill=0,stroke=1
  label "Routing Server\n(routingserver.js)"
  fontname="Arial"
  fontsize=10
}
node Template_Server {
  draw=0,fill=0,stroke=1
  label "Template Server\n(templateserver.js)"
  fontname="Arial"
  fontsize=10
}
node _404_Server {
  draw=0,fill=0,stroke=1
  label "404 Error Server\n(404server.js)"
  fontname="Arial"
  fontsize=10
}
node Custom_HTTP_Server {
  draw=0,fill=0,stroke=1
  label "Custom HTML Server\n(htmlserver.js)"
  fontname="Arial"
  fontsize=10
}

' ==========================================
' MODULE 02 — Promises & Asynchronous
' ==========================================
node Promise_All {
  draw=0,fill=0,stroke=1
  label "Promise.all() — Parallel\nwith Ordering & Rejection"
  fontname="Arial"
  fontsize=10
}
node Then_Catch {
  draw=0,fill=0,stroke=1
  label ".then() / .catch() — Handler Attachment\nwith Chain"
  fontname="Arial"
  fontsize=10
}
node Promise_Resolve {
  draw=0,fill=0,stroke=1
  label "Promise.resolve() — Normalization\nof Plain Values & Promises"
  fontname="Arial"
  fontsize=10
}
node Bluebird {
  draw=0,fill=0,stroke=1
  label "Bluebird Library\n(promisified fs.readFile)"
  fontname="Arial"
  fontsize=10
}
node Utils {
  draw=0,fill=0,stroke=1
  label "utils.js\n(random Delay, promisifiedReadFile)"
  fontname="Arial"
  fontsize=10
}
node Colored_Log {
  draw=0,fill=0,stroke=1
  label "blue() / magenta()\nColored console.log"
  fontname="Arial"
  fontsize=10
}

' ==========================================
' MODULE 03 — Web Server (Express)
' ==========================================
node REST_API_Design {
  draw=0,fill=0,stroke=1
  label "REST API Design\n(if/else URL Branching)"
  fontname="Arial"
  fontsize=10
}
node Content_Types {
  draw=0,fill=0,stroke=1
  label "Content Types: text/html\napplication/json (JSON.stringify)"
  fontname="Arial"
  fontsize=10
}
node Route_Based_Profiling {
  draw=0,fill=0,stroke=1
  label "Route-Based Profiling\n(/api, /api/Name)"
  fontname="Arial"
  fontsize=10
}
node Template_System {
  draw=0,fill=0,stroke=1
  label "Template System\n({nombre} → variable)"
  fontname="Arial"
  fontsize=10
}
node Stateless_API {
  draw=0,fill=0,stroke=1
  label "Stateless, Uniform Interface\nREST Principles"
  fontname="Arial"
  fontsize=10
}
node Express_App {
  draw=0,fill=0,stroke=1
  label "Express App\n(app.js, server.js, routes/)"
  fontname="Arial"
  fontsize=10
}
node Express_Router {
  draw=0,fill=0,stroke=1
  label "express.Router()\nModular Route Logic"
  fontname="Arial"
  fontsize=10
}
node Body_Parser {
  draw=0,fill=0,stroke=1
  label "body-parser\nJSON / URL-encoded forms"
  fontname="Arial"
  fontsize=10
}
node Static_File_Serving {
  draw=0,fill=0,stroke=1
  label "express.static\nCSS, Images, Static Files"
  fontname="Arial"
  fontsize=10
}
node Middleware_Architecture {
  draw=0,fill=0,stroke=1
  label "Middleware Pattern\napp.use() → next() Chain"
  fontname="Arial"
  fontsize=10
}
node Path_Parameters {
  draw=0,fill=0,stroke=1
  label "req.params & req.query\nURL Extracted Parameters"
  fontname="Arial"
  fontsize=10
}

' ==========================================
' MODULE 04 — Custom Promise Library (Pledge.js)
' ==========================================
node Pledge_Constructor {
  draw=0,fill=0,stroke=1
  label "Pledge.js — Custom Promise\n($Promise constructor)"
  fontname="Arial"
  fontsize=10
}
node _internalResolve {
  draw=0,fill=0,stroke=1
  label "_internalResolve()\nState Machine: pending → fulfilled"
  fontname="Arial"
  fontsize=10
}
node _internalReject {
  draw=0,fill=0,stroke=1
  label "_internalReject()\nState Machine: pending → rejected"
  fontname="Arial"
  fontsize=10
}
node _handlerGroups {
  draw=0,fill=0,stroke=1
  label "_handlerGroups\nMultiple handlers per outcome"
  fontname="Arial"
  fontsize=10
}
node then_Catch_Public {
  draw=0,fill=0,stroke=1
  label "then() / catch()\nChaining, Return New Promise"
  fontname="Arial"
  fontsize=10
}
node Static_Resolve {
  draw=0,fill=0,stroke=1
  label "resolve() — Static Method\nresolve(value) → fulfilled Promise"
  fontname="Arial"
  fontsize=10
}
node Static_All {
  draw=0,fill=0,stroke=1
  label "all() — Static Method\nwait for multiple promises in parallel"
  fontname="Arial"
  fontsize=10
}
node Test_Coverage {
  draw=0,fill=0,stroke=1
  label "Jasmine Spec-Driven\n15 chapters, 500+ lines"
  fontname="Arial"
  fontsize=10
}

' ==========================================
' MODULE 05 — Express.js Web Application
' ==========================================
node App_Entry {
  draw=0,fill=0,stroke=1
  label "app.js\nEntry Point"
  fontname="Arial"
  fontsize=10
}
node Server_Setup {
  draw=0,fill=0,stroke=1
  label "server.js\nServer Setup with Route Handlers"
  fontname="Arial"
  fontsize=10
}
node Routes_Module {
  draw=0,fill=0,stroke=1
  label "routes/\nModular Route Definitions"
  fontname="Arial"
  fontsize=10
}
node Public_Assets {
  draw=0,fill=0,stroke=1
  label "public/\nStatic Assets (CSS, Images)"
  fontname="Arial"
  fontsize=10
}
node Views_Templates {
  draw=0,fill=0,stroke=1
  label "views/\nEJS Templates"
  fontname="Arial"
  fontsize=10
}
node Bin_Directory {
  draw=0,fill=0,stroke=1
  label "bin/www\nStandard Express Entry Point"
  fontname="Arial"
  fontsize=10
}
node Routing_Methods {
  draw=0,fill=0,stroke=1
  label "GET / POST / PUT / DELETE\nWildcard Routes, req.params, req.query"
  fontname="Arial"
  fontsize=10
}
node Middleware_Layer {
  draw=0,fill=0,stroke=1
  label "Middleware Layer\nLogging, Error Handling, Body Parsing"
  fontname="Arial"
  fontsize=10
}
node Request_Handling {
  draw=0,fill=0,stroke=1
  label "POST/JSON & POST/Form\nSupertest Integration"
  fontname="Arial"
  fontsize=10
}

' ==========================================
' MODULE 06 — Testing
' ==========================================
node Mocha_Tester {
  draw=0,fill=0,stroke=1
  label "Mocha Test Runner\n+ Chai Assertions"
  fontname="Arial"
  fontsize=10
}
node Istanbul_Coverage {
  draw=0,fill=0,stroke=1
  label "Istanbul\nCode Coverage"
  fontname="Arial"
  fontsize=10
}
node Custom_Matchers {
  draw=0,fill=0,stroke=1
  label "customMatchers.js\nChain & Promise Verification"
  fontname="Arial"
  fontsize=10
}
node Unit_Tests {
  draw=0,fill=0,stroke=1
  label "Unit Tests\nsumArray, Pledge, Express Endpoints"
  fontname="Arial"
  fontsize=10
}

' ==========================================
' ARCHITECTURAL CONNECTIONS
' ==========================================

' Core Node.js Modules — interconnected
V8Engine --> CommonJS_Modules
EventEmitter --> EventLoop
EventEmitter --> Streams_Buffers
CommonJS_Modules --> Basic_HTTP_Server
Basic_HTTP_Server --> JSON_Server
JSON_Server --> Routing_Server
Routing_Server --> Template_Server
Template_Server --> _404_Server
_404_Server --> Custom_HTTP_Server

' Promises — built on Node.js core
CommonJS_Modules --> Promise_All
Promise_All --> Then_Catch
Promise_All --> Promise_Resolve
Promise_All --> Bluebird
Then_Catch --> Utils
Utils --> Colored_Log

' Web Server — Express
Basic_HTTP_Server --> Express_App
Express_App --> Server_Setup
Express_App --> Routes_Module
Express_App --> Body_Parser
Express_App --> Static_File_Serving
Express_App --> Middleware_Architecture
Express_App --> Path_Parameters
Server_Setup --> Express_App
Routes_Module --> Express_App
Routes_Module --> Express_Router
Routes_Module --> Path_Parameters

' Custom Promise Library (Pledge.js)
Pledge_Constructor --> _internalResolve
Pledge_Constructor --> _internalReject
Pledge_Constructor --> _handlerGroups
then_Catch_Public --> Pledge_Constructor
Static_Resolve --> Pledge_Constructor
Static_All --> Pledge_Constructor

' Express — Advanced
Express_App --> Express_Router
Express_Router --> Routes_Module
Express_App --> Middleware_Layer
Express_App --> Request_Handling

' Testing — connected to all modules
Mocha_Tester --> Unit_Tests
Istanbul_Coverage --> Unit_Tests
Custom_Matchers --> Unit_Tests

' Cross-module relationships
Promise_All --> Pledge_Constructor
Then_Catch --> Pledge_Constructor
Bluebird --> Pledge_Constructor

' ==========================================
' LEGEND
' ==========================================

' --- Legend ---

' Architecture Concern: Performance
note for V8Engine, CommonJS_Modules, EventEmitter, EventLoop, Streams_Buffers, Basic_HTTP_Server, JSON_Server, Routing_Server, Template_Server, _404_Server, Custom_HTTP_Server, Promise_All, Then_Catch, Promise_Resolve, Bluebird, Utils, Colored_Log, Pledge_Constructor, _internalResolve, _internalReject, _handlerGroups, then_catch_Public, Static_Resolve, Static_All, Express_App, Server_Setup, Routes_Module, Body_Parser, Static_File_Serving, Middleware_Architecture, Path_Parameters, Mocha_Tester, Istanbul_Coverage, Custom_Matchers, Unit_Tests
  "Performance & Scalability:\nV8 Engine, Event Loop, Streams, Buffers, Promise.all, Bluebird, Middleware Chain"
end note

' Architecture Concern: Maintainability
note for CommonJS_Modules, EventEmitter, Basic_HTTP_Server, JSON_Server, Routing_Server, Template_Server, _404_Server, Custom_HTTP_Server, Promise_All, Then_Catch, Promise_Resolve, Bluebird, Utils, Colored_Log, Pledge_Constructor, _internalResolve, _internalReject, _handlerGroups, then_catch_Public, Static_Resolve, Static_All, Express_App, Server_Setup, Routes_Module, Body_Parser, Static_File_Serving, Middleware_Architecture, Path_Parameters, Mocha_Tester, Istanbul_Coverage, Custom_Matchers, Unit_Tests
  "Maintainability:\nModular Design, Separation of Concerns, Registry Pattern, Middleware Pattern, Modular Routing"
end note

' Architecture Concern: Dynamic Behavior
note for EventEmitter, Streams_Buffers, Promise_All, Then_Catch, Pledge_Constructor, _internalResolve, _internalReject, _handlerGroups, then_catch_Public, Static_Resolve, Static_All, Express_App, Server_Setup, Routes_Module, Body_Parser, Middleware_Architecture, Path_Parameters, Mocha_Tester, Istanbul_Coverage
  "Dynamic Behavior:\nEvent-driven, Streams, Promise chaining, State machine, Middleware chain"
end note

' Architecture Concern: Low Abstraction
note for Basic_HTTP_Server, JSON_Server, Routing_Server, Template_Server, _404_Server, Custom_HTTP_Server, Pledge_Constructor, _internalResolve, _internalReject, _handlerGroups, then_catch_Public, Static_Resolve, Static_All, Express_App, Server_Setup, Routes_Module, Body_Parser, Static_File_Serving, Middleware_Architecture, Path_Parameters, Mocha_Tester, Istanbul_Coverage, Custom_Matchers, Unit_Tests
  "Low Abstraction:\nDirect HTTP servers, Promise construction, Express app, Testing utilities"
end note

' Architecture Concern: Processes / Services
note for V8Engine, CommonJS_Modules, EventEmitter, EventLoop, Streams_Buffers, Basic_HTTP_Server, JSON_Server, Routing_Server, Template_Server, _404_Server, Custom_HTTP_Server, Promise_All, Then_Catch, Promise_Resolve, Bluebird, Utils, Colored_Log, Pledge_Constructor, _internalResolve, _internalReject, _handlerGroups, then_catch_Public, Static_Resolve, Static_All, Express_App, Server_Setup, Routes_Module, Body_Parser, Static_File_Serving, Middleware_Architecture, Path_Parameters, Mocha_Tester, Istanbul_Coverage, Custom_Matchers, Unit_Tests
  "Processes / Services:\nNode.js runtime, modules, HTTP servers, promise library, express app, test framework"
end note

' Architecture Concern: Control Flow
note for V8Engine, CommonJS_Modules, EventEmitter, EventLoop, Streams_Buffers, Basic_HTTP_Server, JSON_Server, Routing_Server, Template_Server, _404_Server, Custom_HTTP_Server, Promise_All, Then_Catch, Promise_Resolve, Bluebird, Utils, Colored_Log, Pledge_Constructor, _internalResolve, _internalReject, _handlerGroups, then_catch_Public, Static_Resolve, Static_All, Express_App, Server_Setup, Routes_Module, Body_Parser, Static_File_Serving, Middleware_Architecture, Path_Parameters, Mocha_Tester,