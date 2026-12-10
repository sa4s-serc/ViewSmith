from plantuml import PlantUML

plantuml = PlantUML(url="https://www.plantuml.com/plantuml")

plantuml.preamble("""
@startuml
!theme plain
title fcgi-function Architecture Overview

skinparam componentStyle rectangle
skinparam defaultTextAlignment center
skinparam linetype ortho

' Diagram legend
legend
    |= Component Type | =|
    | <#masterblue>Master/Worker Process</>
    | <#threadgreen>pthread Worker Thread</>
    | <#dynablue>Dynamic Dispatch Table</>
    | <#handlerpurple>Handler Function</>
    | <#poolgrey>Memory Pool / Utilities</>
    | <#clientorange>External Client</>
    | <#fciynblue>FastCGI IO</>
    
    |= Control Flow | =|
    | ->> | Invoke / Call
    | --> | Return / Data Flow
    | (*) | Start
    | [| | Loop / Continuation
    
    Key: Master-Child IPC via waitpid() + read() pipe handshake (INIT/DONE)
endlegend

' External client
clientorange[Nginx or Apache Client] as nginx

' Master process
masterblue[Master Process] as master
master -[#F4B183]-> masterblue[Daemonize via fork+setsid (optional)] as daemonize
masterblue[Master Process] -[#F4B183]-> masterblue[argv[0] suffix rewrite:\n_master / _worker] as suffix

' Worker process
masterblue[Forked Worker Process] as worker
master -[#F4B183]-> worker
worker -[#F4B183]-> workerblue[Worker Handshake:\nFCGX_Init -> ffunc_init -> bind -> DONE] as handshake
worker -[#F4B183]-> workerblue[INIT/DONE pipe:\nwaitpid() + read() monitoring] as ipc

' Worker threads
threadgreen[pthread Worker 1] as t1
threadgreen[pthread Worker N] as tN
worker -[#F4B183]-> t1
worker -[#F4B183]-> tN
t1 -[#F4B183]-> tN

' Dispatch table
dynablue[Dynamic Dispatch Table\ndyna_funcs[] (name+len+pointer)] as dispatch
t1 -[#F4B183]-> dispatch

' Dispatch to handlers
handlerpurple[getProfile] as h1
handlerpurple[postProfile] as h2
handlerpurple[postError] as h3
dispatch -[#7B44A1]-> h1
dispatch -[#7B44A1]-> h2
dispatch -[#7B44A1]-> h3

' Default fallback
handlerpurple[ffunc_default_direct_consume\n(404 fallback)] as fallback
dispatch -[#7B44A1]-> fallback

' Memory pool allocator
poolgrey[ffunc_create_pool /\nrecreate_pool /\n_alloc] as pool
h1 -[#6E8B3D]-> pool
h2 -[#6E8B3D]-> pool
h3 -[#6E8B3D]-> pool
pool -[#6E8B3D]-> poolgrey[ffunc_get_fit_pool\n(coalescing)] as fitpool

' Request parsing utilities
poolgrey[ffunc_get_query_param /\nffunc_read_body /\nffunc_read_body_limit /\nffunc_strdup] as utils
h1 -[#6E8B3D]-> utils
h2 -[#6E8B3D]-> utils
h3 -[#6E8B3D]-> utils

' FastCGI protocol stack
fciynblue[FastCGI Protocol Stack\nFCGX_Accept_r / Finish_r] as fcgi
t1 -[#F0A0E0]-> fcgi
tN -[#F0A0E0]-> fcgi
fcgi -[#F0A0E0]-> nginx

' Signal handlers
masterblue[Signal Handlers\nSIGABRT/SIGFPE/SIGILL/SIGSEGV/SIGBUS\nbacktrace dump via sigaction] as signals
worker -[#8B0000]-> signals

' dlsym resolution
masterblue[ffunc_parse_function /\ndlsym resolution\n(dlopen -rdynamic)] as dlsym
masterblue[Master Process] -[#6A5ACD]-> dlsym
dlsym -[#6A5ACD]-> dynablue[Dynamic Dispatch Table\ndyna_funcs[] (name+len+pointer)] as dispatch2
dispatch = dispatch2

@enduml
""")

diagram = plantuml.build()
with open("fcgi_function_architecture.png", "wb") as f:
    f.write(diagram)
print("Diagram generated: fcgi_function_architecture.png")