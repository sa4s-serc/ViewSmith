import diagrams.aws.network as NW
import diagrams.aws.compute as AC
import diagrams.programming.framework as PF
import diagrams.programming.language as PL
import diagrams.generic.virtualization as GV
from diagrams import Cls, Box
from diagrams.aws.network import Client, Server
from diagrams.programming.framework import NextJs, React, Flask
from diagrams.programming.language import TypeScript, Python
from diagrams.generic.virtualization import Docker

pyjailbreak = Box("PyJailBreak Architecture View")

# Frontend Layer
frontend_node = Cls("NextJs", "React", "TypeScript")
frontend_node.l = "TypeScript (Next.js)"
frontend_node.r = "React UI"

# Backend Layer
backend_node = Cls("Flask", "Python")
backend_node.l = "Flask API"
backend_node.r = "Python Backend"

# Network Layer
network_node = Cls("Server", "Docker")
network_node.l = "uWSGI + Docker"
network_node.r = "Reverse Proxy (nginx)"

# Emulation Mode
emulation_node = Cls("Box", "Emulated Mode")
emulation_node.l = "Simulated Targets"
emulation_node.r = "Safe Testing"

pyjailbreak << frontend_node
pyjailbreak >> backend_node
pyjailbreak >> network_node

# Backend to Frontend communication
frontend_node == backend_node
frontend_node == network_node

# Backend internal logic
backend_node == emulation_node

# Add labels for dual-mode execution
NW.Client("Target Server")
AC.Server("uWSGI/Python")
PF.FastAPI("Flask API")
PL.Python("Logic Execution")
GV.Docker("Containerization")

pyjailbreak << PF.NextJs
pyjailbreak >> PF.Flask
pyjailbreak >> PL.Python
pyjailbreak >> GV.Docker
pyjailbreak << NW.Client
pyjailbreak >> AC.Server

pyjailbreak << PF.NextJs
pyjailbreak >> PF.Flask
pyjailbreak >> PL.Python
pyjailbreak >> GV.Docker
pyjailbreak << NW.Client
pyjailbreak >> AC.Server