from diagrams import Diagram, Node, Edge, Group
from diagrams.global_types import Connection

with Diagram("TypeScript CLI Tool: Automatic Compiler Flag Upgrades", show=False, title="Architectural View", nodes=[], edges=[]):
    # Core Infrastructure
    with Group("Core Infrastructure", node_type="box"):
        runner = Node("Runner", shape="box", color="#1A237E", fillcolor="#E8EAF6")
        parser = Node("Parser", shape="box", color="#3F51B5", fillcolor="#E8EAF6")
        error_detector = Node("ErrorDetector", shape="box", color="#FF5722", fillcolor="#E8F5E9")
        manipulator = Node("Manipulator", shape="box", color="#4CAF50", fillcolor="#E8F5E9")
        emitter = Node("Emitter", shape="box", color="#2196F3", fillcolor="#E3F2FD")
        logger = Node("Logger", shape="box", color="#FF9800", fillcolor="#FFF3E0")

    # Test Infrastructure
    with Group("Test Infrastructure", node_type="box"):
        test_dir = Node("test/", shape="box", color="#BDBDBD", fillcolor="#F5F5F5")
        test_app = Node("test/test_app/", shape="box", color="#BDBDBD", fillcolor="#F5F5F5")
        test_files = Node("test/test_files/", shape="box", color="#BDBDBD", fillcolor="#F5F5F5")
        source_file_matcher = Node("source_file_matcher.ts", shape="box", color="#BDBDBD", fillcolor="#F5F5F5")

    # Notable Design Patterns
    with Group("Notable Design Patterns", node_type="box"):
        strategy = Node("Strategy Pattern", shape="box", color="#9C27B0", fillcolor="#F3E5F5")
        dependency_injection = Node("Dependency Injection", shape="box", color="#9C27B0", fillcolor="#F3E5F5")
        template_method = Node("Template Method Pattern", shape="box", color="#9C27B0", fillcolor="#F3E5F5")
        observer = Node("Observer Pattern", shape="box", color="#9C27B0", fillcolor="#F3E5F5")
        post_order_dfs = Node("Post-order DFS", shape="box", color="#9C27B0", fillcolor="#F3E5F5")
        topological_sort = Node("Topological Sort", shape="box", color="#9C27B0", fillcolor="#F3E5F5")
        double_ended_processing = Node("Double-ended Processing", shape="box", color="#9C27B0", fillcolor="#F3E5F5")

    # Architecture description
    architecture_desc = Node("Architecture Description", shape="box", color="#607D8B", fillcolor="#ECEFF1")

    # Main Relationships
    Edge(runner, parser, style="dashed", label="orchestrates")
    Edge(runner, error_detector, style="dashed", label="filters diagnostics")
    Edge(runner, manipulator, style="dashed", label="runs manipulators")
    Edge(runner, emitter, style="dashed", label="emits changes")
    Edge(runner, logger, style="dashed", label="provides output")
    Edge(error_detector, parser, style="dashed", label="detects")
    Edge(manipulator, parser, style="dashed", label="applies fixes")
    Edge(emitter, parser, style="dashed", label="writes back")
    Edge(manipulator, emitter, style="dashed", label="modifies")
    Edge(manipulator, error_detector, style="dashed", label="filters")
    Edge(manipulator, logger, style="dashed", label="logs")
    Edge(manipulator, emitter, style="dashed", label="emits")
    Edge(architecture_desc, runner, style="dashed", label="describes")
    Edge(architecture_desc, architecture_desc, label="describes")
    Edge(architecture_desc, architecture_desc, label="describes")

    # Test relationships
    Edge(test_dir, source_file_matcher, style="dashed", label="unit tests")
    Edge(test_app, source_file_matcher, style="dashed", label="test app")
    Edge(test_files, source_file_matcher, style="dashed", label="test files")
    Edge(architecture_desc, test_dir, style="dashed", label="test infrastructure")

    # Design patterns
    Edge(strategy, runner, style="dotted", label="strategy")
    Edge(dependency_injection, runner, style="dotted", label="DI")
    Edge(template_method, manipulator, style="dotted", label="template method")
    Edge(observer, runner, style="dotted", label="observer")
    Edge(post_order_dfs, error_detector, style="dotted", label="DFS")
    Edge(topological_sort, manipulator, style="dotted", label="topological sort")
    Edge(double_ended_processing, manipulator, style="dotted", label="double-ended")