import diagrams
from diagrams import Diagram
from diagrams.onprem.network import Internet
from diagrams.onprem.network import Switch
from diagrams.onprem.network import Router
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.network import Firewall
from diagrams.onprem.analytics import Logstash
from diagrams.onprem.analytics import Kibana
from diagrams.onprem.compute import Server
from diagrams.onprem.compute import VirtualMachine
from diagrams.onprem.database import Cassandra
from diagrams.onprem.database import MongoDB
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.messaging import ActiveMQ
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.storage import MinIO
from diagrams.onprem.container import Docker
from diagrams.onprem.container import Kubernetes
from diagrams.onprem.vcs import Git
from diagrams.generic.blank import Blank
from diagrams.generic.device import Desktop
from diagrams.generic.device import Server as GenericServer
from diagrams.generic.network import Internet as GenericInternet
from diagrams.generic.storage import Disk as GenericDisk
from diagrams.generic.monitor import Camera as GenericCamera
from diagrams.generic.group import Group
from diagrams.generic.blank import Blank as BlankNode


class ApplicationNode(Blank):
    pass


class FlowgraphNode(Blank):
    pass


class AnalysisNode(Blank):
    pass


class CoreLibraryNode(Blank):
    pass


class BuildSystemNode(Blank):
    pass


class TestNode(Blank):
    pass


class DocumentationNode(Blank):
    pass


class SDRNode(Blank):
    pass


class ChannelModelNode(Blank):
    pass


class SequenceGeneratorNode(Blank):
    pass


class CorrelationNode(Blank):
    pass


class ErrorCorrectionNode(Blank):
    pass


class OverflowHandlingNode(Blank):
    pass


class StatisticsNode(Blank):
    pass


class AnalysisLibraryNode(Blank):
    pass


class AppNode(Blank):
    pass


class GRCBlockNode(Blank):
    pass


class QAEnvironmentNode(Blank):
    pass


class EmbeddedTargetNode(Blank):
    pass


with Diagram("GNU Radio CORRSOUNDER Module: Complete Repository Analysis", filename="corrsounder_architecture.png", direction="TB"):

    build = BuildSystemNode("CMake Build System\n(min 2.6, GNU Radio 3.7.2+,\nCppUnit, PyBOMBS)")

    # Core C++ library layer
    core_library = CoreLibraryNode("Core C++ Block Library\n(include/, lib/)\n\nBlocks:\n- fzc_correlator_c / fzc_source_c\n- sequence_gate_cc\n- error_correction_cc\n- ir_snr\n- moving_average_vcc\n- ramdisk_file_sink_vc")

    # SWIG bindings layer
    swig = ApplicationNode("SWIG Python Bindings\n(swig/corrsounder_swig.i)")

    # Analysis library
    py_analysis = AnalysisLibraryNode("pycorrsounder/\nPure-Python Analysis Library\n\n- corr sounder.py: FZC/MLS sequences, cross/auto-correlate\n- utils.py: DFT/IFFT, dB conversion\n- error_correction.py: systematic error handling")

    # GRC blockset
    grc_blocks = GRCBlockNode("GRC Blockset (8 blocks)\n- corrsounder_seq_source_c\n- corrsounder_seq_correlator_c\n- corrsounder_seq_gate_cc\n- corrsounder_error_correction_cc\n- corrsounder_ir_snr\n- corrsounder_moving_average_vcc\n- corrsounder_ramdisk_file_sink_vc\n- corrsounder_detect_overflow")

    # Application suite
    apps = ApplicationNode("Application Suite (apps/)\n- channel_sounding.py\n- sequence_correlation.py\n- sequence_stimulation.py\n- calibration.py\n- overflowdetection / captureoverflow (GRC)")

    # Testing infrastructure
    testing = TestNode("Testing Infrastructure\n- C++ tests: lib/test_corrsounder.cc, lib/qa_corrsounder.cc\n- Python QA: qa_* suites per block\n- Fixtures: *fzc-capture*.dat, overflow.dat")

    # SDR hardware
    sdr = SDRNode("SDR Hardware (UHD source variants)")

    # Channel model
    channel_model = ChannelModelNode("Channel Model (AWGN)")

    # Analysis results
    results = StatisticsNode("Channel Characterization Results\n- SNR / Impulse Response\n- Correlation outputs")

    # Embedded target
    embedded = EmbeddedTargetNode("Embedded Deployment\n(i7-5600U, Ubuntu 16.04,\n>400 MHz avg process rate)")

    # Build relationships
    build >> core_library
    swig >> core_library
    py_analysis >> core_library
    grc_blocks >> swig
    apps >> grc_blocks
    apps >> py_analysis
    testing >> core_library
    testing >> swig
    embedded << build

    # Data flow relationships
    sequence_gen = SequenceGeneratorNode("FZC Sequence Generation\n(seq_len=255, q=7,\nmaximally-flat)")
    correlation = CorrelationNode("FFT-based Sequence Correlation\n(real-time, no FFT delay)")
    error_corr = ErrorCorrectionNode("Systematic Error Correction\n(FFT filtering)")
    overflow = OverflowHandlingNode("Tag-based Overflow Handling\n(sequence_gate_cc, skip-overflow)")

    sequence_gen >> correlation
    correlation >> overflow
    error_corr >> overflow
    overflow >> results
    channel_model >> correlation
    py_analysis >> correlation

    # Analysis library usage by apps
    py_analysis >> apps
    py_analysis >> sequence_gen

    # Embedded platform relationship
    embedded << sequence_gen
    embedded << correlation

    # External SDR input
    sdr >> channel_model

    # Documentation
    docs = DocumentationNode("Documentation Tooling\n(Doxygen pipeline, docs/doxygen/)")

    # QA environment with test tooling
    qa_env = QAEnvironmentNode("QA Environment\n(CppUnit, doctest, Python QA)")

    qa_env >> testing
    qa_env >> core_library

    # Documentation relationship
    docs << core_library
    docs << py_analysis