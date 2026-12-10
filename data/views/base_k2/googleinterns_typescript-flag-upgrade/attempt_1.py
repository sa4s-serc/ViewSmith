from graphviz import Digraph

dot = Digraph(
    filename="typescript_flag_upgrade_architecture",
    format="png",
    node_attr={"shape": "box", "style": "filled,rounded", "fontname": "Helvetica"},
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

# Color/style mapping for node types
runner_style = dict(fillcolor="#4C78A8", style="filled,rounded", fontcolor="white", shape="box")
parser_style = dict(fillcolor="#F58518", style="filled,rounded", fontcolor="white", shape="box")
detector_style = dict(fillcolor="#54A24B", style="filled,rounded", fontcolor="white", shape="box")
manipulator_style = dict(fillcolor="#B279A2", style="filled,rounded", fontcolor="white", shape="box")
emitter_style = dict(fillcolor="#BB68A4", style="filled,rounded", fontcolor="white", shape="box")
logger_style = dict(fillcolor="#9C755F", style="filled,rounded", fontcolor="white", shape="box")
util_style = dict(fillcolor="#BAB0AC", style="filled,rounded", fontcolor="white", shape="box")
constraint_style = dict(fillcolor="#E45756", style="filled,rounded", fontcolor="white", shape="box")

# Core pipeline nodes
runner = dot.node("runner", "Runner\n(src/runner.ts)", **runner_style)
parser = dot.node("parser", "Parser\n(src/parser.ts)", **parser_style)
prod_detector = dot.node("prod_detector", "ProdErrorDetector\n(error codes filter + AST mapping)", **detector_style)
manipulator_base = dot.node("manipulator_base", "Manipulator (base)\nStrategy pattern", **manipulator_style)
inplace_emitter = dot.node("inplace_emitter", "InPlaceEmitter\n(src/emitters/)", **emitter_style)
outplace_emitter = dot.node("outplace_emitter", "OutOfPlaceEmitter\n(src/emitters/)", **emitter_style)
console_logger = dot.node("console_logger", "ConsoleLogger\n(src/loggers/)", **logger_style)
stub_logger = dot.node("stub_logger", "StubLogger (test)", **logger_style)

# Flag manipulators (one per compiler flag)
no_implicit_returns = dot.node("nimr", "noImplicitReturns\nfix: return undefined (7030)", **manipulator_style)
strict_null = dot.node("strict_null", "strictNullChecks\nfix: ! assertions, type expansion\n(2531-2533, 2322, 2345, 2769)", **manipulator_style)
strict_prop = dot.node("strict_prop", "strictPropertyInitialization\nfix: ! on uninitialized props (2564)", **manipulator_style)
no_implicit_any = dot.node("no_implicit_any", "noImplicitAny\nfix: dependency-graph type inference (7005-7053)", **manipulator_style)

# Utility modules
collections_util = dot.node("collections_util", "collections_util.ts\nMap helpers", **util_style)
manipulator_util = dot.node("manipulator_util", "manipulator_util.ts\ntype utils + comment-range guard", **util_style)

# Start node
start = dot.node("start", "CLI args\n-p tsconfig  -i dir  -f format", shape="ellipse", fillcolor="#58595B")

# Fix-loop / idempotency annotation node
fix_loop = dot.node("fix_loop", "Rotational fix loop\nrotateArrayLeft + isEqual check\nEdit-marker: // automated fix: <flag>", shape="note", fillcolor="#D0A0C0", fontname="Helvetica")

# Testing annotation
tests = dot.node("tests", "Testing\nunit tests + functional pipeline tests\nAngular test_app (dead scaffolding)", shape="note", fillcolor="#7BBB7B", fontname="Helvetica")

# Edge: orchestration
dot.edge(start, runner, label="invokes")
dot.edge(runner, parser, label="retrieves diagnostics")
dot.edge(runner, prod_detector, label="filters errors")
dot.edge(runner, manipulator_base, label="applies")

# Edge: manipulator composition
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

# Edge: manipulator -> manipulator_util
dot.edge(no_implicit_returns, manipulator_util, style="dashed", label="uses")
dot.edge(strict_null, manipulator_util, style="dashed", label="uses")
dot.edge(no_implicit_any, manipulator_util, style="dashed", label="uses")

# Edge: util -> manipulator base
dot.edge(collections_util, manipulator_util, style="dashed", label="helpers")

# Edge: manipulators -> emitters
dot.edge(no_implicit_returns, inplace_emitter, style="dashed")
dot.edge(strict_null, inplace_emitter, style="dashed")
dot.edge(strict_prop, inplace_emitter, style="dashed")
dot.edge(no_implicit_any, inplace_emitter, style="dashed")

# Key algorithmic edge: rotation loop
dot.edge(fix_loop, runner, label="round-robin", style="dashed")

# Testing note
dot.edge(tests, runner, style="dotted")

dot.render()