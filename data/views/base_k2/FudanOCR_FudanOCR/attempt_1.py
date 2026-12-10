from diagrams import Diagram, Cluster, Edge
from diagrams.generic.os import Linux
from diagrams.generic.blank import Blank
from diagrams.onprem.programming import Python
from diagrams.custom import Custom


def custom_node(graphviz, label, color=None, shape="box"):
    """Register a plain box node with the given label, returning a node handle."""
    if color:
        return Custom(graphviz, label, color=color, shape=shape)
    return Custom(graphviz, label, shape=shape)


with Diagram("FudanOCR: Model-Zoo OCR Research Framework", direction="LR", show=False) as diag:

    # ----- Top-level entry points -----
    train = custom_node(diag.graph, "model/train/\n(train scripts)", "lightsteelblue")
    test = custom_node(diag.graph, "model/test/\n(test scripts)", "lightsteelblue")
    model_dict = custom_node(diag.graph, "modelDict.py\n(model registry)", "lightsteelblue")

    # ----- Detection model zoo -----
    with Cluster("model/detection_model/") as det:
        east = custom_node(diag.graph, "EAST / AdvancedEAST\nFCN + RBOX decoding", "lightcoral")
        pixellink = custom_node(diag.graph, "PixelLink\n8-neighbour polygon linking", "lightcoral")
        pse = custom_node(diag.graph, "PSENet\nFPN + OHE loss", "lightcoral")
        lsn = custom_node(diag.graph, "LSN\nU-Net + circle proposals", "lightcoral")
        textsnake = custom_node(diag.graph, "TextSnake\nGCN multi-scale detection", "lightcoral")
        maskrcnn = custom_node(diag.graph, "Mask Scoring R-CNN", "lightcoral")

    # ----- Rotation-aware RRPN pipeline -----
    with Cluster("RRPN / Rotation-Faster-RCNN") as rrpn:
        anchors = custom_node(diag.graph, "5D anchors\n(x,y,w,h,θ) + RBoxList/Coder", "gold")
        gpu_nms = custom_node(diag.graph, "GPU NMS\n(Cython/CUDA, 64-thread blocks)", "gold")
        rroi = custom_node(diag.graph, "RROIAlign\nrotation-aware ROI pooling", "gold")

    # ----- Recognition model zoo -----
    with Cluster("model/recognition_model/") as rec:
        crnn = custom_node(diag.graph, "CRNN / CRANN\nVGG + BiLSTM + CTC", "lightsalmon")
        grcnn = custom_node(diag.graph, "GRCNN\nGRCL + BiLSTM", "lightsalmon")
        moran = custom_node(diag.graph, "MORAN / MORAN_V2\npixel-correction + BiLSTM", "lightsalmon")
        rare = custom_node(diag.graph, "RARE family\nBiLSTM + GRUCell attention", "lightsalmon")
        sar = custom_node(diag.graph, "SAR\nResNet + BiLSTM attention", "lightsalmon")
        aon_caps = custom_node(diag.graph, "AON / CAPSOCR / DAN\nattention decoders", "lightsalmon")

    # ----- Super-resolution subsystem -----
    with Cluster("model/super_resolution_model/") as sr:
        doc_sr = custom_node(diag.graph, "DocumentSRModel\nSRCNN → SRResNet → UnitNet", "wheat")

    # ----- Evaluation infrastructure -----
    detval = custom_node(diag.graph, "utils/Detval.py\npolygon matching (σ>0.7, fsc=0.8)", "lightgray")
    pascal = custom_node(diag.graph, "utils/Pascal_VOC.py\nIoU = 0.5 eval", "lightgray")
    polygon_w = custom_node(diag.graph, "polygon_wrapper.py\nskimage rasterization", "lightgray")

    # ----- End-to-end demo -----
    demo = custom_node(diag.graph, "demo/e2e_demo.py\nTCP client/server", "seagreen")

    # ----- Shared infrastructure -----
    yacs_cfg = custom_node(diag.graph, "Yacs CfgNode\nconfig loading + CLI overrides", "seagreen")
    lmdb = custom_node(diag.graph, "LMDB dataset\nrandomSequentialSampler", "seagreen")
    alphabet = custom_node(diag.graph, "alphabet/\n3000–6000 Chinese chars", "seagreen")

    # ----- Dispatch relationships -----
    train >> model_dict
    test >> model_dict
    model_dict >> det >> east
    model_dict >> det >> pixellink
    model_dict >> det >> pse
    model_dict >> det >> lsn
    model_dict >> det >> textsnake
    model_dict >> det >> maskrcnn
    model_dict >> rec >> crnn
    model_dict >> rec >> grcnn
    model_dict >> rec >> moran
    model_dict >> rec >> rare
    model_dict >> rec >> sar
    model_dict >> rec >> aon_caps
    det >> rrpn >> anchors
    rrpn >> gpu_nms
    rrpn >> rroi
    detval >> det
    pascal >> det
    polygon_w >> detval
    demo >> maskrcnn
    demo >> crnn
    yacs_cfg >> train
    yacs_cfg >> test
    lmdb >> train
    lmdb >> test
    alphabet >> train
    alphabet >> test

    # End-to-end pipeline: detection → recognition
    demo >> Edge(label="text polygons over TCP", color="navy", style="dashed") >> crnn
    crnn >> Edge(label="recognized text over TCP", color="navy", style="dashed") >> demo

    # Super-resolution cascade
    doc_sr >> Edge(label="4x enhanced input", color="darkgoldenrod", style="dashed") >> crnn

    # Legend / metadata annotation
    legend = custom_node(diag.graph, "Legend:\nblue=entry/ops  coral=detection\ngold=RRPN  salmon=recognition\nwheat=super-res  gray=evaluation", "gray")
    diag.node("legend", label="")
    diag.edge(diag.node("legend", shape="cylinder"), diag.node("top", shape="cylinder"))

print(diag)