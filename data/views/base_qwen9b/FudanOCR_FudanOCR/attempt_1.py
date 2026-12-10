from diagrams import Diagram, Cluster
from diagrams.onprem import container, database, network, storage, web
from diagrams.programming import framework
from diagrams.gis import server as gis_server
from diagrams.onprem import workflow, monitoring, machinelearning
from diagrams.aws import machine as aws_machine
from diagrams import Label

set_attrs(Diagram, show=False)

with Diagram("FudanOCR: Modular OCR Architecture", show=False, direction="TB", ranker="network"):
    
    # 1. Input & Preprocessing Layer
    with Cluster("Layer 1: Input & Enhancement"):
        client = web.Client(name="Input Image / Document")
        doc_sr = container.Container("DocumentSR\n(Super-Resolution)") >> Label("SRCNN/SRResNet")
        client >> doc_sr
    
    # 2. Data Pipeline Layer (LMDB, Augmentation)
    with Cluster("Layer 2: Optimized Data Pipeline"):
        lmdb_db = database.LMDB(name="LMDB Storage")
        data_loader = container.Container("Data Loader\n(LMDB/Cython)")
        augmentation = workflow.Airflow(name="Geometric Augmentation\n(Rotate/Crop)")
        
        lmdb_db >> data_loader >> augmentation
    
    # 3. Detection Engine Layer (Model Zoo)
    with Cluster("Layer 3: Detection Engine"):
        # Base Engine
        engine = container.Container("Core Engine\n(yacs Config / Trainer)")
        
        # Model Zoo Cluster
        with Cluster("Detection Models"):
            east = web.Flask(name="EAST/AdvancedEAST") >> Label("ResNet-50 + FANet")
            textsnake = web.Flask(name="TextSnake") >> Label("TCL + Radius Map")
            pixel_link = web.Flask(name="PixelLink") >> Label("Mask + Adjacency Graph")
            lsn = container.Container("LSN")
            morn = container.Container("MORN")
            
            # OR Logic as per metadata (Dynamic Instantiation)
            engine >> east
            engine >> textsnake
            engine >> pixel_link
            engine >> lsn
            engine >> morn
            
            # Shared Data Input
            augmentation >> east
            augmentation >> textsnake
            augmentation >> pixel_link
            augmentation >> lsn
            augmentation >> morn

    # 4. Post-Processing & Optimization Layer (Cython/CUDA)
    with Cluster("Layer 4: Low-Level Optimization"):
        cython_nms = container.Container("Rotated NMS\n(Cython/CUDA)") >> Label("Zero-Copy Memory")
        roi_align = container.Container("RROIAlign\n(CUDA Kernel)")
        
        # Connection from Models to Post-processing
        east >> cython_nms
        textsnake >> cython_nms
        pixel_link >> cython_nms
        lsn >> cython_nms
        morn >> cython_nms
        
        # Specialized Kernel Usage
        morn >> roi_align
        roi_align >> engine
    
    # 5. Recognition Engine Layer
    with Cluster("Layer 5: Recognition & Output"):
        recognition_head = container.Container("Recognition Head\n(Attention/CTC)")
        
        model_types = web.Flask(name="Model Zoo\n(CRNN/DAN/HORN/CapsNet)")
        
        cython_nms >> recognition_head
        roi_align >> recognition_head
        
        recognition_head >> model_types
        model_types >> gis_server.MapServer(name="OCR Output\n(Polygons/Text)")

    # Cross-layer Config Flow
    with Cluster("Configuration & Orchestration"):
        config = web.YAMLC(name="YACS Config")
        factory = workflow.Airflow(name="Factory/Strategy")
        
        config >> factory
        factory >> engine
        factory >> data_loader