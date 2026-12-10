from diagrams import CLD
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Selection
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import ManualLoop
from diagrams.programming.flowchart import LoopLimit
from diagrams.programming.flowchart import Action
from diagrams.programming.flowchart import Document
from diagrams.programming.flowchart import Collate
from diagrams.programming.flowchart import Sort
from diagrams.programming.flowchart import Merge
from diagrams.programming.flowchart import Parallel
from diagrams.programming.flowchart import PredefinedProcess
from diagrams.programming.flowchart import ManualInput
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import Delay
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import OffPageConnectorLeft
from diagrams.programming.flowchart import OffPageConnectorRight
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Selection
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import ManualLoop
from diagrams.programming.flowchart import LoopLimit
from diagrams.programming.flowchart import Action
from diagrams.programming.flowchart import Document
from diagrams.programming.flowchart import Collate
from diagrams.programming.flowchart import Sort
from diagrams.programming.flowchart import Merge
from diagrams.programming.flowchart import Parallel
from diagrams.programming.flowchart import PredefinedProcess
from diagrams.programming.flowchart import ManualInput
from diagrams.programming.flowchart import Delay
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import LoopLimit
from diagrams.programming.flowchart import ManualLoop
from diagrams.programming.flowchart import Action
from diagrams.programming.flowchart import Document
from diagrams.programming.flowchart import Collate
from diagrams.programming.flowchart import Sort
from diagrams.programming.flowchart import Merge
from diagrams.programming.flowchart import Parallel
from diagrams.programming.flowchart import PredefinedProcess
from diagrams.programming.flowchart import ManualInput

# Define the main architectural components
start_node = StartEnd(label="Educational Curriculum\n(quasirsg_Henry-M3)")

phase1_foundations = Process(label="01-Node: Foundations\n(V8, Streams, Buffers, FS)")
phase2_async = Process(label="02-Promises: Control Flow\n(Callbacks to Promises)")
phase3_webserver = Process(label="03-WebServer: Architecture\n(Native HTTP, REST)")
phase4_advpromises = Process(label="04-AdvancePromises: Workshop\n(Custom $Promise Lib)")
phase5_express = Process(label="05-Express: Framework\n(Middleware, Routes)")

# Directory Nodes
dir_01 = Display(label="01-Node/")
dir_02 = Display(label="02-Promises/")
dir_03 = Display(label="03-WebServer/")
dir_04 = Display(label="04-AdvancePromises/")
dir_05 = Display(label="05-Express/")
dir_extra = Display(label="extraHomework/")
dir_homework = Display(label="homework/bash.js")
dir_demo = Display(label="demo/module/")
dir_demo_pipes = Display(label="demo/pipes/")

# Internal Component Clusters
cluster_runtime = Process(label="V8 Engine, Event Loop")
cluster_streaming = Process(label="Streams, Pipelines, Compression")
cluster_module = Process(label="Module Patterns, Revealing Module")
cluster_event = Process(label="Event Emitters")

cluster_promise = Process(label="Promise Chaining, Parallel Execution")
cluster_test = Process(label="Testing (Jasmine/Chai)")

cluster_http = Process(label="Native HTTP Server, Templates")
cluster_rest = Process(label="RESTful API Design")

cluster_custom_lib = Process(label="$Promise Implementation")
cluster_manual_lib = Process(label="Manual Promise State Machine")

cluster_express = Process(label="Express Middleware, Routing")
cluster_views = Process(label="View Engines, Templates")

# Create the main learning path flow
start_node >> phase1_foundations >> phase2_async >> phase3_webserver >> phase4_advpromises >> phase5_express

# Connect phases to their respective directories
phase1_foundations >> dir_01
phase1_foundations >> dir_extra

phase2_async >> dir_02
phase2_async >> cluster_test

phase3_webserver >> dir_03
phase3_webserver >> cluster_http
phase3_webserver >> cluster_rest

phase4_advpromises >> dir_04
phase4_advpromises >> cluster_manual_lib

phase5_express >> dir_05
phase5_express >> cluster_express
phase5_express >> cluster_views

# Connect directories to the Monorepo structure
monorepo_root = StartEnd(label="Monorepo Repository\n(quasirsg_Henry-M3)")
dir_01 >> monorepo_root
dir_02 >> monorepo_root
dir_03 >> monorepo_root
dir_04 >> monorepo_root
dir_05 >> monorepo_root
dir_extra >> monorepo_root
dir_homework >> monorepo_root
dir_demo >> monorepo_root
dir_demo_pipes >> monorepo_root

# Define connections for the Bash shell project (System Design)
bash_shell = Process(label="Bash Shell (bash.js)")
bash_core = Process(label="Command Dispatcher")
bash_cmds = Process(label="Commands (ls, cat, curl)")
bash_io = Process(label="stdin/stdout")

bash_shell >> bash_core
bash_shell >> bash_io
bash_core >> bash_cmds
bash_cmds >> bash_io

# Define connections for Stream Architecture
stream_source = Process(label="Readable (Source)")
stream_transform = Process(label="Transform (Compression)")
stream_dest = Process(label="Writable (Sink)")
stream_pipelined = Parallel()
stream_source >> stream_transform
stream_transform >> stream_dest
stream_pipelined.next_item = stream_source
stream_pipelined.next_item = stream_dest

# Define connections for Custom Promise Implementation
promise_state = Process(label="State Machine (Pending/Fulfilled/Rejected)")
promise_resolve = Process(label="Resolve Function")
promise_all = Process(label="All Function (Fail-Fast)")
promise_impl = Parallel()
promise_impl.next_item = promise_state
promise_impl.next_item = promise_resolve
promise_impl.next_item = promise_all

# Add notes for specific architectural insights
note_pedagogy = Document(label="Pedagogical: Iterative Learning")
note_dry = Document(label="DRY: Separation of Concerns")
note_testing = Document(label="Testing: TDD/Light TDD")
note_evolution = Document(label="Evolution: Manual -> Framework")

note_pedagogy >> phase2_async
note_dry >> phase3_webserver
note_testing >> phase4_advpromises
note_evolution >> phase5_express

# Render the diagram
CLD("quasirsg_Henry-M3", "programming") >> start_node