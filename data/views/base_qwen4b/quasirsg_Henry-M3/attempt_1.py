from diagrams import CLD
from diagrams.aws.general import Client
from diagrams.programming.language import NodeJS
from diagrams.k8s.controlplane import K8S
from diagrams.onprem.vcs import Github
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.monitoring import Prometheus
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.generic.network import Subnet
from diagrams.aws.network import Route53
from diagrams.programming.framework import Express
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision

# Create the main learning path flow
start_node = StartEnd()
start_node.label = "Student"

# Initialize the learning phases
phase1 = NodeJS()
phase1.label = "Phase 1: Node.js Foundations\n(V8, Streams, Buffers, FS)"

phase2 = NodeJS()
phase2.label = "Phase 2: Async Control Flow\n(Events, Promises, Callbacks)"

phase3 = NodeJS()
phase3.label = "Phase 3: Web Server Architecture\n(Native HTTP, Routing, Templates)"

phase4 = NodeJS()
phase4.label = "Phase 4: Advanced Asynchrony\n(Custom Promise Library)"

phase5 = Express()
phase5.label = "Phase 5: Framework Integration\n(Express, Middleware, REST)"

# Create the monorepo structure nodes
monorepo = Client()
monorepo.label = "Monorepo Repository\n(quasirsg_Henry-M3)"

# Create directory nodes
dir_01 = Client()
dir_01.label = "01-Node/ (Foundations)"

dir_extra = Client()
dir_extra.label = "extraHomework/ (Deep Dives)"

dir_02 = Client()
dir_02.label = "02-Promises/ (Control Flow)"

dir_03 = Client()
dir_03.label = "03-WebServer/ (Server Arch)"

dir_04 = Client()
dir_04.label = "04-AdvancePromises/ (Implementation)"

dir_05 = Client()
dir_05.label = "05-Express/ (Framework)"

dir_homework = Client()
dir_homework.label = "homework/bash.js (System Design)"

dir_demo = Client()
dir_demo.label = "demo/module/ (Pattern Ref)"

dir_demo_pipes = Client()
dir_demo_pipes.label = "demo/pipes/ (Stream Arch)"

# Create internal component clusters for phases
cluster_01 = NodeJS()
cluster_01.label = "Core Concepts\n(Event Loop, V8, Streams)"

cluster_02 = NodeJS()
cluster_02.label = "Control Flow\n(Promise Chaining, Fail-Fast)"

cluster_03 = NodeJS()
cluster_03.label = "Web Arch\n(Routing, Template, REST)"

cluster_04 = NodeJS()
cluster_04.label = "Custom Lib\n($Promise Implementation)"

cluster_05 = Express()
cluster_05.label = "Express App\n(Middleware, Routes, Views)"

# Create testing nodes
test_jasmine = Prometheus()
test_jasmine.label = "Testing (Jasmine/Chai)"

# Define connections
start_node >> phase1 >> phase2 >> phase3 >> phase4 >> phase5
start_node >> dir_homework
start_node >> dir_demo
start_node >> dir_demo_pipes

# Connect phases to directories
phase1 >> dir_01
phase1 >> cluster_01
phase1 >> dir_extra

phase2 >> dir_02
phase2 >> cluster_02
phase2 >> dir_02.test

phase3 >> dir_03
phase3 >> cluster_03

phase4 >> dir_04
phase4 >> cluster_04

phase5 >> dir_05
phase5 >> cluster_05

# Connect directories to the Monorepo
dir_01 >> monorepo
dir_02 >> monorepo
dir_03 >> monorepo
dir_04 >> monorepo
dir_05 >> monorepo
dir_extra >> monorepo
dir_homework >> monorepo
dir_demo >> monorepo
dir_demo_pipes >> monorepo

# Connect external dependencies
monorepo >> Github
monorepo >> Gitlab
monorepo >> Route53
monorepo >> Prometheus
monorepo >> Elasticsearch

# Add notes for specific architectural insights
from diagrams.programming.flowchart import Note
note1 = Note("Pedagogical: Iterative Learning")
note2 = Note("DRY: Separation of Concerns")
note3 = Note("Testing: TDD/Light TDD")

note1 >> phase2
note2 >> phase3
note3 >> phase4

# Render the diagram
CLD("quasirsg_Henry-M3", "onprem") >> start_node