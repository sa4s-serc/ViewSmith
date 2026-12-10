from diagrams import Cloud, Box, Node, Shape, Edge, EdgeStyle, Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.compute import Lambda
from diagrams.programming.language import C, Cpp
from diagrams.programming.language import Python
from diagrams.programming.framework import Swig
from diagrams.onprem.network import Switch
from diagrams.programming.flowchart import InputOutput, Decision, Process
from diagrams.custom import Custom

# Define custom node shapes based on metadata
# 1. Core C++ Library (Performance Layer)
# 2. Python Frontend (Scripting Layer)
# 3. GRC Configuration (Modular Block Design)
# 4. Applications (High-level scripts)
# 5. Testing (QA)
# 6. Build System (CMake)

import sys

# Create a custom shape for the C++ Library to represent the heavy lifting
cpp_library = Shape(
    text="C++ Core Library (lib/)",
    shape="cylinder",
    fill_color="#d9534f",
    text_color="white",
    width=4,
    height=3,
    border_color="black"
)

# Create a custom shape for the Python Frontend
python_frontend = Shape(
    text="Python Frontend (python/)",
    shape="cylinder",
    fill_color="#5bc0de",
    text_color="white",
    width=4,
    height=3,
    border_color="black"
)

# Create a custom shape for GRC Configurations
grc_config = Shape(
    text="GRC Configurations (xml/grc)",
    shape="cylinder",
    fill_color="#f0ad4e",
    text_color="white",
    width=4,
    height=3,
    border_color="black"
)

# Create a custom shape for Applications
apps = Shape(
    text="Applications (apps/)",
    shape="cylinder",
    fill_color="#5cb85c",
    text_color="white",
    width=4,
    height=3,
    border_color="black"
)

# Create a custom shape for Testing
qa = Shape(
    text="Testing (qa_)",
    shape="cylinder",
    fill_color="#58d68d",
    text_color="white",
    width=4,
    height=3,
    border_color="black"
)

# Create a custom shape for Build System
build_system = Shape(
    text="CMake Build System",
    shape="cylinder",
    fill_color="#d9534f",
    text_color="white",
    width=4,
    height=3,
    border_color="black"
)

# Define specific C++ blocks mentioned in the summary
fzc_source = Node("fzc_source_c (FZC Gener)", fill_color="#f0ad4e")
fzc_correlator = Node("fzc_correlator_c (Correlator)", fill_color="#f0ad4e")
sequence_gate = Node("sequence_gate_cc (Synchronization)", fill_color="#f0ad4e")
overflow_detect = Node("corrsounder_detect_overflow", fill_color="#d9534f")
overflow_skip = Node("corrsounder_skip_overflow", fill_color="#d9534f")
error_correction = Node("error_correction_cc", fill_color="#d9534f")
uhd_usrp = Node("uhd_usrp_source (USRP)", fill_color="#5bc0de")

# Define Python bindings and utilities
corrsounder_py = Node("corrsounder.py (Bindings)", fill_color="#5bc0de")
fzc_py = Node("fzc_source_c.py (Utils)", fill_color="#5bc0de")

# Define Build and Documentation
swig_i = Node("corrsounder_swig.i", fill_color="#d9534f")
cmake = Node("CMakeLists.txt", fill_color="#d9534f")

# Define Example Workflows
grc_example = Node("fzc.grc (Example Flowgraph)", fill_color="#f0ad4e")

diagram = Diagram("inIT-HF_gr-corrsounder Architecture", render_type="svg", scale=1.5)

# Layer 1: Input/Source Layer
diagram += Switch("Industrial Envrionment")
diagram += Edge(Switch, uhd_usrp, style="dashed", label="Raw RF Capture")

# Layer 2: Performance Layer (C++)
diagram += cpp_library
diagram += Edge(uhd_usrp, cpp_library, label="Data Stream")

# Layer 3: Core C++ Components
diagram += fzc_source
diagram += fzc_correlator
diagram += sequence_gate
diagram += overflow_detect
diagram += overflow_skip
diagram += error_correction

# Connections within C++ Core
diagram += Edge(cpp_library, fzc_source, label="Implementation")
diagram += Edge(cpp_library, fzc_correlator, label="Implementation")
diagram += Edge(cpp_library, sequence_gate, label="Implementation")
diagram += Edge(cpp_library, overflow_detect, label="Implementation")
diagram += Edge(cpp_library, overflow_skip, label="Implementation")
diagram += Edge(cpp_library, error_correction, label="Implementation")

# Connection between C++ components (Signal Flow)
diagram += Edge(fzc_source, fzc_correlator, label="Correlated Data", arrow="classic")
diagram += Edge(sequence_gate, fzc_correlator, label="Synced Data", arrow="classic")
diagram += Edge(overflow_detect, overflow_skip, label="Filtering", arrow="classic", style="dashed")

# Layer 4: Build and Integration Mechanism
diagram += swig_i
diagram += cmake
diagram += Edge(cpp_library, swig_i, label="SWIG Binding Generation")
diagram += Edge(swig_i, python_frontend, label="Generated Code")

# Layer 5: Scripting Layer (Python)
diagram += python_frontend
diagram += corrsounder_py
diagram += fzc_py
diagram += Edge(python_frontend, corrsounder_py, label="API Interface")
diagram += Edge(python_frontend, fzc_py, label="Utility Functions")

# Layer 6: Applications and Workflows
diagram += grc_example
diagram += apps
diagram += Edge(corrsounder_py, grc_example, label="Configuration")
diagram += Edge(corrsounder_py, apps, label="Workflow Orchestration")
diagram += Edge(cpp_library, grc_example, label="Block Definition")

# Layer 7: Testing and Documentation
diagram += qa
diagram += diagram + Edge(cpp_library, qa, label="Unit Tests (CppUnit)")
diagram += diagram + Edge(python_frontend, qa, label="Integration Tests")
diagram += diagram + Edge(swig_i, qa, label="Binding Tests")

# Layer 8: Output/Analysis
diagram += Node("IR SNR / Analysis", fill_color="#5cb85c")
diagram += Edge(fzc_correlator, "IR SNR / Analysis", label="Channel Estimation")
diagram += Edge(error_correction, "IR SNR / Analysis", label="Calibrated Data")

# Layout and connections
diagram += Edge(Switch, cpp_library, style="dashed", label="High-Speed I/O (RAMdisk)")
diagram += Edge(uhd_usrp, cpp_library, label="Capture")
diagram += Edge(fzc_source, fzc_correlator, label="Correlation")
diagram += Edge(sequence_gate, fzc_correlator, label="Synchronization")
diagram += Edge(overflow_detect, overflow_skip, label="Overflow Recovery")
diagram += Edge(error_correction, "IR SNR / Analysis", label="Error Correction")
diagram += Edge(cpp_library, python_frontend, label="SWIG Interface")
diagram += Edge(python_frontend, grc_example, label="GRC Configuration")
diagram += Edge(grc_example, apps, label="Workflow Execution")
diagram += Edge(cpp_library, qa, label="Unit Tests")
diagram += Edge(python_frontend, qa, label="Test Suite")