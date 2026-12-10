from diagrams import Box, Node, Edge, EdgeStyle, Diagram
from diagrams.programming.language import C, Cpp, Python
from diagrams.programming.framework import Swig
from diagrams.onprem.network import Switch
from diagrams.programming.flowchart import InputOutput, Process, Decision
from diagrams.custom import Custom

# Define custom node styles based on metadata
# Performance Layer (C++)
cpp_library = Node("lib/ (C++ Core)", shape="cubic", text_color="black", fill_color="#f0ad4e")
cpp_source = Node("fzc_source_c (FZC Source)", shape="cubic", text_color="black", fill_color="#f0ad4e")
cpp_correlator = Node("fzc_correlator_c (Correlator)", shape="cubic", text_color="black", fill_color="#f0ad4e")
cpp_gate = Node("sequence_gate_cc (Sync Gate)", shape="cubic", text_color="black", fill_color="#f0ad4e")
cpp_overflow = Node("corrsounder_skip_overflow (Overflow Recv)", shape="cubic", text_color="black", fill_color="#f0ad4e")
cpp_correction = Node("error_correction_cc (Error Corr)", shape="cubic", text_color="black", fill_color="#f0ad4e")

# Scripting Layer (Python)
python_api = Node("python/ (Bindings)", shape="cubic", text_color="black", fill_color="#5bc0de")
python_utils = Node("fzc_source_c.py (Utils)", shape="cubic", text_color="black", fill_color="#5bc0de")

# Integration & Build
swig_binding = Node("swig/corrsounder_swig.i", shape="cubic", text_color="black", fill_color="#f0ad4e")
cmake_build = Node("CMakeLists.txt", shape="cubic", text_color="black", fill_color="#d9534f")

# Applications & Testing
apps_scripts = Node("apps/ (Workflows)", shape="cubic", text_color="black", fill_color="#5cb85c")
qa_tests = Node("qa_ (Tests)", shape="cubic", text_color="black", fill_color="#58d68d")
grc_examples = Node("examples/grc (Flowgraphs)", shape="cubic", text_color="black", fill_color="#f0ad4e")

# External Components
ussrp = Node("uhd_usrp_source (USRP)", shape="cubic", text_color="black", fill_color="#5bc0de")
ramdisk = Node("ramdisk_file_sink_vc (I/O)", shape="cubic", text_color="black", fill_color="#d9534f")
output_analysis = Node("IR SNR / Analysis", shape="cubic", text_color="black", fill_color="#5cb85c")

# Diagram Setup
diagram = Diagram("inIT-HF_gr-corrsounder Architecture", render_type="svg", scale=1.5)

# Layer 1: Input
diagram += Switch("Industrial RF Environment")
diagram += Edge(Switch, ussid, label="Raw RF Capture")

# Layer 2: Build System & Binding
diagram += cmake_build
diagram += Edge(cmake_build, swig_binding, label="Generate Bindings")
diagram += Edge(swig_binding, python_api, label="SWIG Interface")

# Layer 3: Core C++ Library
diagram += cpp_library
diagram += Edge(swig_binding, cpp_library, label="Binding Target")
diagram += Edge(cpp_library, cpp_source, label="Defines")
diagram += Edge(cpp_library, cpp_correlator, label="Defines")
diagram += Edge(cpp_library, cpp_gate, label="Defines")
diagram += Edge(cpp_library, cpp_overflow, label="Defines")
diagram += Edge(cpp_library, cpp_correction, label="Defines")

# Layer 4: Core Components - Signal Flow
diagram += Edge(cpp_source, cpp_correlator, label="Sequence -> Correlation", arrow="classic")
diagram += Edge(cpp_gate, cpp_correlator, label="Synchronized Data", arrow="classic")
diagram += Edge(cpp_overflow, cpp_correlator, label="Cleaned Stream", arrow="classic", style="dashed")
diagram += Edge(cpp_correction, cpp_correlator, label="Calibrated Data", arrow="classic")

# Layer 5: Python Scripting Layer
diagram += python_api
diagram += python_utils
diagram += Edge(python_api, python_utils, label="Orchestration")
diagram += Edge(python_api, grc_examples, label="Config via GRC")

# Layer 6: Applications & Workflows
diagram += apps_scripts
diagram += Edge(python_api, apps_scripts, label="Workflow Execution")
diagram += Edge(cpp_correlator, apps_scripts, label="Output Data")

# Layer 7: Testing
diagram += qa_tests
diagram += Edge(cpp_source, qa_tests, label="CppUnit Tests")
diagram += Edge(python_api, qa_tests, label="Integration Tests")

# Layer 8: Output & Analysis
diagram += output_analysis
diagram += Edge(cpp_correlator, output_analysis, label="IR Estimation")
diagram += Edge(cpp_correction, output_analysis, label="SNR Analysis")

# Layer 9: I/O Handling
diagram += ramdisk
diagram += Edge(cpp_correlator, ramdisk, label="High-Throughput I/O (RAMdisk)")

# Layout connections (explicit)
diagram += Edge(Switch, ussid, style="dashed", label="RF Stream")
diagram += Edge(ussrp, cpp_library, label="Capture")
diagram += Edge(cpp_library, cpp_source, label="Impl")
diagram += Edge(cpp_source, cpp_correlator, label="Correlation")
diagram += Edge(cpp_gate, cpp_correlator, label="Sync Gate")
diagram += Edge(cpp_overflow, cpp_correlator, label="Overflow Filter")
diagram += Edge(cpp_correction, cpp_correlator, label="Error Corr")
diagram += Edge(cpp_correlator, output_analysis, label="IR & SNR")
diagram += Edge(cpp_correlator, ramdisk, label="Data Sink")
diagram += Edge(python_api, apps_scripts, label="Orchestration")