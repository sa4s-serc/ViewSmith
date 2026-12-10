from diagrams import Diagram, Cluster
from diagrams.programming.language import Cpp, Python
from diagrams.onprem.storage import RamDisk
from diagrams.generic.component import Block, Service, Engine
from diagrams.onprem.documentation import Doxygen
from diagrams.onprem.iac import CMake
from diagrams.onprem.ci import SWIG
from diagrams.programming.flowchart import Process, Decision, Document
from diagrams.generic.os import GNURadio
from diagrams.onprem.network import Network

with Diagram("inIT-HF_gr-corrsounder: Industrial Channel Sounding Architecture", show_owner=True, direction="TB"):

    # --- Documentation & Build Infrastructure Layer ---
    with Cluster("Build & Documentation Pipeline"):
        doxygen = Doxygen("Doxygen XML Gen", shape="database")
        swig = SWIG("SWIG Interface", shape="code")
        cmake = CMake("CMakeLists.txt", shape="file")
        
        doxygen << Doxygen("docs/doxygen")
        swig << SWIG("swig/corrsounder_swig.i")
        cmake << CMake("cmake/Modules")
        
        doxygen >> swig
        swig >> cmake
    
    # --- Python Backend Layer (Flexibility & Analysis) ---
    with Cluster("Python Backend (pycorrsounder)"):
        python_engine = Python("FZC/MLS Math Engine")
        python_analysis = Python("Channel Analysis & TF")
        python_bindings = SWIG("Python Bindings")
        
        python_engine << Python("pycorrsounder")
        python_analysis << Python("fzc_correlator_c.py")
        python_bindings << SWIG("python/pycorrsounder")
    
    # --- C++ Backend Layer (Performance & Real-Time) ---
    with Cluster("C++ Backend (lib/)"):
        cpp_core = Cpp("Core Signal Processing")
        cpp_safety = Cpp("Safety & Overflow Handling")
        cpp_io = Cpp("High-Throughput I/O")
        
        cpp_core << Cpp("lib/fzc_correlator_c")
        cpp_safety << Cpp("lib/sequence_gate_cc")
        cpp_io << Cpp("lib/ramdisk_file_sink_vc")
    
    # --- Hardware & Physical Layer ---
    with Cluster("Hardware Interface"):
        usrp = Network("USRP / RF Hardware")
        ram_disk = RamDisk("RAM Disk")
        
        usrp << Network("USRP Device")
        ram_disk << RamDisk("Mount: /mnt/ramdisk")
    
    # --- Logical Components & Data Flow ---
    
    # Sequence Generation
    sequence_gen = Process("Sequence Generation")
    sequence_gen.label("FZC/MLS Gen")
    
    # Transmission & Gating
    sequence_gate = Block("Sequence Gate")
    sequence_gate.label("Ring Buffer\nOverflow Check")
    
    # Correlation (FFT)
    correlator = Process("FFT Correlator")
    correlator.label("Matched Filter")
    
    # Analysis
    snr_estimator = Service("SNR Estimation")
    snr_estimator.label("CIR Analysis")
    
    # Error Correction
    error_corr = Service("Error Correction")
    error_corr.label("1-tap FFT Filter")
    
    # Data Capture
    data_sink = Document("Data Sink")
    data_sink.label("RAM Disk\nFIFO")
    
    # --- Connecting Components ---
    
    # Hardware to C++ Core
    usrp >> sequence_gate
    sequence_gate >> correlator
    
    # C++ Core to Python Analysis
    correlator >> python_bindings
    python_bindings >> python_analysis
    
    # Safety Logic
    sequence_gate >> error_corr
    error_corr >> snr_estimator
    
    # I/O Handling
    snr_estimator >> data_sink
    data_sink << ram_disk
    
    # Documentation Loop
    doxygen << Document("Source Code")
    doxygen >> python_bindings
    doxygen >> cmake

    # --- Styling ---
    python_engine.outline("blue")
    cpp_core.outline("red")
    sequence_gate.outline("green") # Highlight safety critical component
    data_sink.outline("orange")