from diagrams import Diagram, Edge
from diagrams.generic.network import Switch
from diagrams.onprem.client import User
from diagrams.firebase.develop import RealtimeDatabase
from diagrams.aws.network import APIGateway
from diagrams.gcp.storage import Storage
from diagrams.gcp.ml import STT

with Diagram("abel-gr_warehouse-robot — Consolidated Repository Analysis", filename="warehouse_robot_arch", direction="LR"):
    # ── Web Layer ─────────────────────────────────────────────────────────────
    web = Switch("Web Layer\nwebsite/index.html + js/ + css/\nBootstrap 4.5, jQuery 3.5.1\n20/60/20 grid:\n  map (shelves) | order form | voice panel")
    speech = User("speech_to_text.js\n(voice order capture)")
    order_form = Switch("createOrder.js\n(order form, validation)")
    shelves = Switch("shelves.js\n(state model, 6×3 grid,\n72 shelves)")

    # ── Cloud Layer ───────────────────────────────────────────────────────────
    cloud_functions = APIGateway("GCP Cloud Functions\n(Speech-to-Text Cloud Function)")
    realtime_db = RealtimeDatabase("Firebase Realtime DB\n(warehousewaiter)\nusers / tasks / orders")
    cloud_storage = Storage("Google Cloud Storage\n(WAV recordings)")
    stt = STT("GCP Speech-to-Text")
    vertex_ai = Switch("Vertex AI\n(order disambiguation\nof shelf/product IDs)")

    # ── Simulation Layer ──────────────────────────────────────────────────────
    unity = Switch("Unity Warehouse Simulation\n5-robot swarm · 72 shelves\nstate machine · GA training\nWarehouse_orders.cs · OptimalRoute.cs")
    coppelia = Switch("CoppeliaSim (Python)\nmain.py → robot.py → sim.py\nIK control · OCR perception")
    ico = Switch("3D Components/\nSTL parts (arm, base, basket,\nmarkers / test fixtures)")

    # ── Hardware ──────────────────────────────────────────────────────────────
    hardware = Switch("Physical 3D-Printed\nMobile Manipulator\n(7-DOF arm, base, basket)")

    # ── Users / input ─────────────────────────────────────────────────────────
    user = User("Web User\n(voice order / manual order)")

    # ── Edges: Web layer ──────────────────────────────────────────────────────
    user >> Edge(label="speak / click") >> speech
    speech >> Edge(label="REST: saveVoiceOrderToDB") >> order_form
    order_form >> Edge(label="submit") >> cloud_functions
    user >> Edge(label="view / place order") >> web
    web >> Edge(label="REST") >> cloud_functions
    web >> Edge(label="fetch shelves/orders") >> realtime_db
    shelves << Edge(label="state model", style="dashed") << realtime_db

    # ── Edges: Cloud layer ────────────────────────────────────────────────────
    cloud_functions >> Edge(label="task data / assignment") >> unity
    cloud_functions >> Edge(label="order + target IDs") >> realtime_db
    speech >> Edge(label="WAV → GCS") >> cloud_storage
    cloud_storage >> Edge(label="transcribe") >> stt
    stt >> Edge(label="transcript") >> vertex_ai
    vertex_ai >> Edge(label="disambiguated task") >> cloud_functions

    # ── Edges: Simulation → Hardware ──────────────────────────────────────────
    unity >> Edge(label="physical analog / fabrication") >> ico
    coppelia >> Edge(label="motion reference / control") >> ico
    unity >> Edge(label="robot motion reference") >> hardware
    coppelia >> Edge(label="robot control") >> hardware

    # ── Sub-component annotations (strategy / control stacks) ─────────────────
    Edge("", "", label="↳ CoppeliaSim control stack:\n   main.py → robot.py → sim.py → simConst.py\n   cinematica_inversa.ipynb → IK matrices in robot.py")
    Edge("", "", label="↳ CoppeliaSim perception (strategy pattern):\n   OCR use.py (full) vs OCR_Lite.py (lightweight)\n   LabelingRegions.py · LettersNumbersClassification.py (MLP.joblib)")
    Edge("", "", label="↳ Unity internal:\n   Robot.prefab (4-wheel + 3-DOF arm + suction)\n   state machine: NotReady → Available → OnWayToPick → PickingUp\n   Warehouse_node.cs / NodesRow.cs (directed one-way corridors)")