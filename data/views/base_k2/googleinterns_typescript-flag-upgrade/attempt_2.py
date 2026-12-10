from graphviz import Digraph

dot = Digraph(
    filename="typescript_flag_upgrade_architecture",
    format="png",
    node_attr={
        "shape": "box",
        "style": "filled,rounded",
        "fontname": "Helvetica",
        "fontsize": "11",
    },
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

# Color/style mapping for node types
runner_style = dict(fillcolor="#4C78A8", fontcolor="white", shape="box")
parser_style = dict(fillcolor="#F58518", fontcolor="white", shape="box")
detector_style = dict(fillcolor="#54A24B", fontcolor="white", shape="box")
manipulator_style = dict(fillcolor="#B279A2", fontcolor="white", shape="box")
emitter_style = dict(fillcolor="#BB68A4", fontcolor="white", shape="box")
logger_style = dict(fillcolor="#9C755F", fontcolor="white", shape="box")
util_style = dict(fillcolor="#BAB0AC", fontcolor="black", shape="box")
constraint_style = dict(fillcolor="#E45756", fontcolor="white", shape="note")
loop_style = dict(fillcolor="#D0A0C0", fontcolor="black", shape="note")
test_style = dict(fillcolor="#7BBB7B", fontcolor="black", shape="note")
start_style = dict(fillcolor="#58595B", fontcolor="white", shape="ellipse")

# Core pipeline nodes
runner = dot.node("runner", "Runner\n(src/runner.ts)\norchestrates fix loop + emission", **runner_style)
parser = dot.node("parser", "Parser\n(src/parser.ts)\npre-emit diagnostics", **parser_style)
prod_detector = dot.node("prod_detector", "ProdErrorDetector\nerror codes + AST mapping", **detector_style)
manipulator_base = dot.node("manipulator_base", "Manipulator (abstract base)\nStrategy Pattern", **manipulator_style)
inplace_emitter = dot.node("inplace_emitter", "InPlaceEmitter\nwrites to source files", **emitter_style)
outplace_emitter = dot.node("outplace_emitter", "OutOfPlaceEmitter\ncopies to output dir", **emitter_style)
console_logger = dot.node("console_logger", "ConsoleLogger\n(src/loggers/)", **logger_style)
stub_logger = dot.node("stub_logger", "StubLogger (test)", **logger_style)

# Flag manipulators (one per compiler flag)
no_implicit_returns = dot.node("nimr", "noImplicitReturns\nreturn undefined (7030)", **manipulator_style)
strict_null = dot.node("strict_null", "strictNullChecks\n! assertions, type expansion\n(2531-2533, 2322, 2345, 2769)", **manipulator_style)
strict_prop = dot.node("strict_prop", "strictPropertyInitialization\n! on uninitialized props (2564)", **manipulator_style)
no_implicit_any = dot.node("no_implicit_any", "noImplicitAny\ndependency-graph type inference\n(7005-7010, 7053)", **manipulator_style)

# Utility modules
collections_util = dot.node("collections_util", "collections_util.ts\ngeneric Map helpers", **util_style)
manipulator_util = dot.node("manipulator_util", "manipulator_util.ts\ntype utils + comment-range guard", **util_style)

# Pattern / behavior annotation nodes
mvc_note = dot.node("mvc_note", "MVC-like separation\nParser/Detector analyze (controller)\nManipulators transform (model)\nRunner retrieves files (view)", **constraint_style)
fix_loop = dot.node("fix_loop", "Rotational fix loop\nrotateArrayLeft, isEqual check\nEdit-marker: // automated fix: <flag>", **loop_style)
tests = dot.node("tests", "Testing\nunit + functional pipeline tests\ngolden files, SourceFileComparer\nAngular test_app (dead scaffolding)", **test_style)

# Start node
start = dot.node("start", "CLI args\n-p tsconfig  -i dir  -f format", shape="ellipse", **start_style)

# Edge: orchestration
dot.edge(start, runner, label="invokes")
dot.edge(runner, parser, label="retrieves diagnostics")
dot.edge(runner, prod_detector, label="filters errors")
dot.edge(runner, manipulator_base, label="applies")

# Edge: manipulator composition (Strategy Pattern)
dot.edge(manipulator_base, no_implicit_returns, label="implements")
dot.edge(manipulator_base, strict_null, label="implements")
dot.edge(manipulator_base, strict_prop, label="implements")
dot.edge(manipulator_base, no_implicit_any, label="implements")

# Edge: emitters
dot.edge(runner, inplace_emitter, label="writes source files")
dot.edge(runner, outplace_emitter, label="copies to output dir")

# Edge: loggers
dot.edge(runner, console_logger, label="logs to console")
dot.edge(runner, stub_logger, label="test logging")

# Edge: manipulator -> util
dot.edge(no_implicit_returns, manipulator_util, style="dashed", label="uses")
dot.edge(strict_null, manipulator_util, style="dashed", label="uses")
dot.edge(no_implicit_any, manipulator_util, style="dashed", label="uses")
dot.edge(collections_util, manipulator_util, style="dashed", label="helpers")

# Edge: manipulators -> emitters (surgical fixes)
for m in (no_implicit_returns, strict_null, strict_prop, no_implicit_any):
    dot.edge(m, inplace_emitter, style="dashed")

# Key algorithmic edge: rotational loop
dot.edge(fix_loop, runner, label="round-robin", style="dashed")

# MVC pattern note
dot.edge(mvc_note, runner, style="dotted")

# Testing note
dot.edge(tests, runner, style="dotted")

# Layout hints: keep pipeline top-to-bottom
dot.attr(rankdir="TB")
dot.render()