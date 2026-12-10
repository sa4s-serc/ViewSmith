from diagrams import Diagram, Edge
from diagrams.generic.network import EdgeRouter, Switch
from diagrams.generic.storage import Storage
from diagrams.onprem.network import Nginx
from diagrams.onprem.client import User
from diagrams.firebase.develop import RealtimeDatabase
from diagrams.aws.network import APIGateway
from diagrams.aws.compute import Lambda
from diagrams.gcp.network import CloudLoadBalancing
from diagrams.onprem.client import Mobile


with Diagram("abel-gr_warehouse-robot — Consolidated Repository Analysis", filename="warehouse_robot_arch"):
    # ── Web Layer ─────────────────────────────────────────────────────────────
    web = Nginx("Web Layer\nwebsite/index.html + js/ + css/\nBootstrap 4.5, jQuery 3.5.1\n20/60/20 grid:\n  map (72 shelves) | order form | voice panel")
    speech = Mobile("speech_to_text.js\nRecorder.js → base64 WAV")
    order_form = "createOrder.js\n(validate form)"
    shelves = "shelves.js\n(state model, 6×3 grid)"

    # ── Cloud Layer ───────────────────────────────────────────────────────────
    api = APIGateway("GCP Cloud Functions\n(Speech-to-Text Cloud Function)")
    realtime_db = RealtimeDatabase("Firebase Realtime DB\n(warehousewaiter)\nusers / tasks / orders")
    cloud_stt = "GCP Speech-to-Text"
    vertex_ai = "Vertex AI\n(order disambiguation\n(shelf/product IDs)"

    # ── Simulation Layer ──────────────────────────────────────────────────────
    unity = CloudLoadBalancing("Unity Warehouse Simulation\n5-robot swarm · 72 shelves\nstate machine · GA training\nWarehouse_orders.cs · OptimalRoute.cs")
    coppelia = EdgeRouter("CoppeliaSim (Python)\nmain.py → robot.py → sim.py\nIK · OCR pipeline\ncommand-queue control")
    ico = "3D Components/\nSTL parts (arm, base, basket,\nmarkers / test fixtures)"

    # ── Hardware ──────────────────────────────────────────────────────────────
    hardware = Switch("Physical 3D-Printed\nMobile Manipulator\n(7-DOF arm, base, basket)")

    # ── Users / input ─────────────────────────────────────────────────────────
    user = User("Web User\n(voice order / manual order)")

    # ── Edges: Web layer ──────────────────────────────────────────────────────
    user >> Edge(label="speak / click") >> speech
    speech >> Edge(label="REST: saveVoiceOrderToDB") >> order_form
    order_form >> Edge(label="submit") >> api
    user >> Edge(label="view / place order") >> web
    web >> Edge(label="REST") >> api
    web >> Edge(label="fetch shelves/orders") >> realtime_db

    # ── Edges: Cloud layer ────────────────────────────────────────────────────
    api >> Edge(label="task data / assignment") >> unity
    api >> Edge(label="order + target IDs") >> realtime_db
    speech >> Edge(label="WAV → GCS") >> cloud_stt
    cloud_stt >> Edge(label="transcript") >> vertex_ai
    vertex_ai >> Edge(label="disambiguated task") >> api

    # ── Edges: Simulation → Hardware ──────────────────────────────────────────
    unity >> Edge(label="physical analog / fabrication") >> ico
    coppelia >> Edge(label="motion reference") >> ico
    unity >> Edge(label="robot motion reference") >> hardware
    coppelia >> Edge(label="robot control") >> hardware

    # ── Sub-component annotations (strategy / control stacks) ─────────────────
    Edge("", "", label="↳ strategy: full OCR vs OCR_Lite\n   LabelingRegions / LettersNumbersClassification (MLP.joblib)")
    Edge("", "", label="↳ control: main.py → robot.py → sim.py\n   cinematica_inversa.ipynb → robot.py IK matrices")