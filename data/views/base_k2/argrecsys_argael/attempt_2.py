from diagrams import Diagram
from diagrams.onprem.compute import Server
from diagrams.onprem.database import MySQL
from diagrams.onprem.vcs import Git
from diagrams.programming.language import Java
from diagrams.generic.device import Tablet

graph_attr = {"rankdir": "TB", "splines": "ortho", "fontsize": 16}
node_attr = {"shape": "box", "style": "rounded,filled", "fontsize": 9}
edge_attr = {"fontsize": 8}

with Diagram("ARGAEL - Layered MVC Architecture (Java 17 Swing Desktop Tool + ArgRecSys Data Corpus)",
             filename="argael_arch", direction="TB", show=False,
             outformat="png", graph_attr=graph_attr, node_attr=node_attr, edge_attr=edge_attr):

    # --- User / entry points ---
    desktop = Tablet("User Desktop")
    argael_entry = Java("Argael.java (program entry)")

    # --- GUI layer ---
    argael_form = Java("ArgaelForm (Swing tabbed UI)")
    report_formatter = Java("ReportFormatter (HTML reports)")

    # --- Data layer ---
    data_manager = Java("DataManager (CSV persistence)")
    argument_model = Java("ArgumentModel (annotation schema)")

    # --- I/O layer ---
    io_manager = Java("IOManager (load users/annotations/evaluations)")

    # --- Utils layer ---
    file_utils = Java("FileUtils (CSV/YAML I/O, comment hierarchy)")
    string_utils = Java("StringUtils (normalization)")
    function_utils = Java("FunctionUtils")

    # --- Data sources ---
    corpus = Git("ArgRecSys Data Corpus")
    corpus.note("~90 Madrid proposal JSONL files", fontsize=8)
    db = MySQL("annotation DB (stub)")

    # --- Edges: GUI -> Data/I/O ---
    desktop >> argael_entry
    argael_entry >> argael_form
    argael_form >> data_manager
    argael_form >> io_manager
    argael_form >> report_formatter

    # --- Edges: Data layer ---
    data_manager >> argument_model
    data_manager >> db

    # --- Edges: I/O layer -> Utils ---
    io_manager >> file_utils
    file_utils >> string_utils
    file_utils >> function_utils
    io_manager >> corpus

    # --- Notes describing architecture ---
    argael_form.note("MVC: view logic; delegates to utils and DataManager", fontsize=8)
    data_manager.note("stores per-user results as *_arg_comp.csv / *_arg_rel.csv", fontsize=8)
    io_manager.note("loads report templates (proposal-info, comment-info, proposal-list)", fontsize=8)
    corpus.note("comment_hierarchy.csv enables nested threading (Composite: TreeNode)", fontsize=8)