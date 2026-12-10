from diagrams import Cloud, Node, Edge, EdgeStyle, Diagram
from diagrams.custom import Custom
from diagrams.programming.language import C, Cpp, Python
from diagrams.programming.framework import Swig
from diagrams.onprem.network import Switch
from diagrams.programming.flowchart import InputOutput, Process
from diagrams.custom import Custom

# Define custom node styles based on metadata
# Performance Layer (C++)
cpp_library = Node("lib/ (C++ Core)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="2.0")
cpp_source = Node("fzc_source_c (FZC Source)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.5")
cpp_correlator = Node("fzc_correlator_c (Correlator)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.5")
cpp_gate = Node("sequence_gate_cc (Sync Gate)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.5")
cpp_overflow = Node("corrsounder_skip_overflow (Overflow Recv)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.5")
cpp_correction = Node("error_correction_cc (Error Corr)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.5")

# Scripting Layer (Python)
python_api = Node("python/ (Bindings)", shape="cubic", text_color="black", fill_color="#5bc0de", size="2.0")
python_utils = Node("fzc_source_c.py (Utils)", shape="cubic", text_color="black", fill_color="#5bc0de", size="1.5")

# Integration & Build
swig_binding = Node("swig/corrsounder_swig.i", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.8")
cmake_build = Node("CMakeLists.txt", shape="cubic", text_color="black", fill_color="#d9534f", size="1.8")

# Applications & Testing
apps_scripts = Node("apps/ (Workflows)", shape="cubic", text_color="black", fill_color="#5cb85c", size="1.8")
qa_tests = Node("qa_ (Tests)", shape="cubic", text_color="black", fill_color="#58d68d", size="1.8")
grc_examples = Node("examples/grc (Flowgraphs)", shape="cubic", text_color="black", fill_color="#f0ad4e", size="1.8")

# External Components
ussrp = Node("uhd_usrp_source (USRP)", shape="cubic", text_color="black", fill_color="#5bc0de", size="1.5")
ramdisk = Node("ramdisk_file_sink_vc (I/O)", shape="cubic", text_color="black", fill_color="#d9534f", size="1.5")
output_analysis = Node("IR SNR / Analysis", shape="cubic", text_color="black", fill_color="#5cb85c", size="1.5")

# Diagram Setup
diagram = Diagram("inIT-HF_gr-corrsounder Architecture", render_type="svg", scale=1.2)

# Layer 1: Input
diagram += Switch("Industrial RF Environment")
diagram += Edge(Switch, ussrp, label="Raw RF Capture", style="dashed")
diagram += Edge(ussrp, cpp_library, label="Capture", style="dashed")

# Layer 2: Build System & Binding
diagram += cmake_build
diagram += Edge(cmake_build, swig_binding, label="Generate Bindings", style="dashed")
diagram += Edge(swig_binding, python_api, label="SWIG Interface", style="dashed")

# Layer 3: Core C++ Library
diagram += cpp_library
diagram += Edge(swig_binding, cpp_library, label="Binding Target")
diagram += Edge(cpp_library, cpp_source, label="Impl")
diagram += Edge(cpp_library, cpp_correlator, label="Impl")
diagram += Edge(cpp_library, cpp_gate, label="Impl")
diagram += Edge(cpp_library, cpp_overflow, label="Impl")
diagram += Edge(cpp_library, cpp_correction, label="Impl")

# Layer 4: Core Components - Signal Flow (C++)
# Sequence Generation
diagram += Edge(cpp_source, cpp_correlator, label="Sequence Generation", style="dashed", arrow="classic")
# Synchronization Gate
diagram += Edge(cpp_gate, cpp_correlator, label="Sync Data", style="dashed", arrow="classic")
# Overflow Handling
diagram += Edge(cpp_overflow, cpp_correlator, label="Cleaned Stream", style="dashed", arrow="classic")
# Error Correction
diagram += Edge(cpp_correction, cpp_correlator, label="Calibrated Data", style="dashed", arrow="classic")

# Layer 5: Python Scripting Layer
diagram += python_api
diagram += python_utils
diagram += Edge(python_api, python_utils, label="Orchestration", style="dashed")
diagram += Edge(python_api, grc_examples, label="Config via GRC", style="dashed")

# Layer 6: Applications & Workflows
diagram += apps_scripts
diagram += Edge(python_api, apps_scripts, label="Workflow Execution", style="dashed")
diagram += Edge(cpp_correlator, apps_scripts, label="Output Data", style="dashed")

# Layer 7: Testing
diagram += qa_tests
diagram += Edge(cpp_source, qa_tests, label="CppUnit Tests", style="dashed")
diagram += Edge(python_api, qa_tests, label="Integration Tests", style="dashed")

# Layer 8: Output & Analysis
diagram += output_analysis
diagram += Edge(cpp_correlator, output_analysis, label="IR Estimation", style="dashed")
diagram += Edge(cpp_correction, output_analysis, label="SNR Analysis", style="dashed")

# Layer 9: I/O Handling
diagram += ramdisk
diagram += Edge(cpp_correlator, ramdisk, label="High-Throughput I/O (RAMdisk)", style="dashed")

# Layout connections (explicit)
diagram += Edge(Switch, ussrp, style="dashed", label="RF Stream")
diagram += Edge(ussrp, cpp_library, label="Capture")
diagram += Edge(cpp_library, cpp_source, label="Impl")
diagram += Edge(cpp_source, cpp_correlator, label="Correlation")
diagram += Edge(cpp_gate, cpp_correlator, label="Sync Gate")
diagram += Edge(cpp_overflow, cpp_correlator, label="Overflow Filter")
diagram += Edge(cpp_correction, cpp_correlator, label="Error Corr")
diagram += Edge(cpp_correlator, output_analysis, label="IR & SNR")
diagram += Edge(cpp_correlator, ramdisk, label="Data Sink")
diagram += Edge(python_api, apps_scripts, label="Orchestration")