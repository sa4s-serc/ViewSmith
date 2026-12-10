from diagrams import Diagram, Cluster
from diagrams.onprem import container, database, workflow, monitoring, machinelearning
from diagrams.programming import framework, language, runtime
from diagrams.gis import server as gis_server
from diagrams.k8s import controlplane
from diagrams.onprem import network
from diagrams.aws import machine as aws_machine

set_attrs(Diagram, show=False)

with Diagram("FudanOCR: Modular OCR Architecture", show=False, direction="TB", ranker="network"):
    
    # 1. Input & Preprocessing Layer
    with Cluster("Layer 1: Input & Enhancement"):
        input_img = container.Container("Input Image / Document")
        doc_sr = container.Container("DocumentSR\n(Super-Resolution)") >> Label("SRCNN/SRResNet")
        input_img >> doc_sr

    # 2. Data Pipeline Layer (LMDB, Augmentation)
    with Cluster("Layer 2: Optimized Data Pipeline"):
        lmdb_db = database.LMDB(name="LMDB Storage")
        data_loader = container.Container("Data Loader\n(LMDB/Cython)")
        augmentation = workflow.Airflow(name="Geometric Augmentation\n(Rotate/Crop)")
        
        lmdb_db >> data_loader >> augmentation

    # 3. Engine & Orchestration Layer
    with Cluster("Layer 3: Core Engine & Orchestration"):
        config = container.Container("YACS Config\n(Hierarchical YAML)")
        factory = framework.FastAPI(name="Factory/Strategy Pattern")
        trainer = container.Container("Trainer Base Class\n(Training Loop)")
        
        config >> factory
        factory >> trainer
        augmentation >> trainer

    # 4. Detection Model Zoo Layer
    with Cluster("Layer 4: Detection Model Zoo"):
        # Base Models
        east = container.Container("EAST/AdvancedEAST") >> Label("ResNet-50 + FANet")
        lsn = container.Container("LSN\n(Line Segment Network)")
        textsnake = container.Container("TextSnake") >> Label("TCL + Radius Map")
        pixel_link = container.Container("PixelLink") >> Label("Mask + Adjacency Graph")
        morn = container.Container("MORN\n(Multi-order Rectification)")
        
        # Input to Models
        trainer >> east
        trainer >> lsn
        trainer >> textsnake
        trainer >> pixel_link
        trainer >> morn

    # 5. Low-Level Optimization Layer (Cython/CUDA)
    with Cluster("Layer 5: Low-Level Optimization"):
        cython_nms = container.Container("Rotated NMS\n(Cython/CUDA)") >> Label("Zero-Copy Memory")
        roi_align = container.Container("RROIAlign\n(CUDA Kernel)")
        
        # Models -> Post-Processing
        east >> cython_nms
        lsn >> cython_nms
        textsnake >> cython_nms
        pixel_link >> cython_nms
        morn >> cython_nms
        
        # Specialized Kernel Usage
        morn >> roi_align
        roi_align >> trainer

    # 6. Recognition Engine Layer
    with Cluster("Layer 6: Recognition & Output"):
        recognition_head = container.Container("Recognition Head\n(Attention/CTC)")
        model_impl = runtime.Docker(name="Model Implementation\n(CRNN/DAN/HORN/CapsNet)")
        output = gis_server.MapServer(name="OCR Output\n(Polygons/Text)")
        
        cython_nms >> recognition_head
        roi_align >> recognition_head
        
        recognition_head >> model_impl
        model_impl >> output

    # Cross-layer feedback for continuous training
    output >> lmdb_db