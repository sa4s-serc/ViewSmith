from diagrams import Diagram
from diagrams.onprem.compute import Server
from diagrams.programming.language import Java
from diagrams.programming.flowchart import Decision
from diagrams.generic.device import Laptop

graph_attr = {"rankdir": "TB", "splines": "ortho", "fontsize": 16}
node_attr = {"shape": "box", "style": "rounded,filled", "fontsize": 9}
edge_attr = {"fontsize": 8}

with Diagram("ARGAEL - Layered MVC Architecture (Java 17 Swing Desktop Tool + ArgRecSys Data Corpus)",
             filename="argael_arch", direction="TB", show=False,
             outformat="png", graph_attr=graph_attr, node_attr=node_attr, edge_attr=edge_attr):

    # --- User / entry points ---
    desktop = Laptop("User Desktop")
    argael_entry = Java("Argael.java (program entry)")

    # --- GUI layer ---
    argael_form = Java("ArgaelForm (Swing tabbed UI)")
    init_params = Java("InitParams")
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
    corpus = Server("ArgRecSys Data Corpus (~90 Madrid proposal JSONL files + ~70k comments)")
    hierarchy_csv = Java("comment_hierarchy.csv (nested threading)")
    annotation_db = Java("annotation DB (stubbed)")
    params_json = Java("params.json (config-driven annotation schema)")

    # --- Edges: User -> Entry -> GUI ---
    desktop >> argael_entry
    argael_entry >> argael_form

    # --- Edges: GUI -> Data / I/O / Utils ---
    argael_form >> data_manager
    argael_form >> io_manager
    argael_form >> report_formatter
    data_manager >> argument_model

    # --- Edges: I/O -> Utils / Data sources ---
    io_manager >> file_utils
    io_manager >> hierarchy_csv
    io_manager >> params_json
    file_utils >> string_utils
    file_utils >> function_utils

    # --- Edges: Data -> storage ---
    data_manager >> annotation_db

    # --- Notes describing architecture ---
    argael_form.note("MVC: view logic; delegates to utils and DataManager", fontsize=8)
    data_manager.note("stores per-user results as *_arg_comp.csv / *_arg_rel.csv", fontsize=8)
    io_manager.note("loads report templates (proposal-info, comment-info, proposal-list)", fontsize=8)
    hierarchy_csv.note("Composite pattern: TreeNode builds nested comment threads for indentation rendering", fontsize=8)
    params_json.note("Configuration-driven: 15 relation categories, intents (support/attack), quality metrics", fontsize=8)
    report_formatter.note("Template substitution renders highlighted annotations into HTML", fontsize=8)