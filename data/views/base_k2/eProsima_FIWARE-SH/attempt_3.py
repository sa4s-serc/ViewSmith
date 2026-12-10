import graphviz

dot = graphviz.Digraph(
    comment="FIWARE-SH eProsima Integration Service",
    filename="fiware_sh_architecture",
    format="svg",
    graph_attr={
        "rankdir": "LR",
        "bgcolor": "white",
        "splines": "true",
        "nodesep": 0.6,
        "ranksep": 0.8,
    },
    node_attr={
        "shape": "box",
        "style": "rounded,filled",
        "fontname": "Helvetica",
        "fontsize": "11",
    },
)


def node(name, label, shape="box", style="rounded,filled", fillcolor="#f8fafc",
         color="#334155", penwidth="1.5", fontsize="11"):
    dot.node(
        name,
        label=label,
        shape=shape,
        style=style,
        fillcolor=fillcolor,
        color=color,
        penwidth=penwidth,
        fontsize=fontsize,
    )


# ---- Core IS plugin components (nodes) ----
system_handle = node(
    "SystemHandle",
    "SystemHandle\n(Plugin Entry)\nIS::TopicSystem",
    fillcolor="#dbeafe",
    color="#1e40af",
    penwidth=2,
)

ngsiv2_connector = node(
    "NGSIV2Connector",
    "NGSIV2Connector\n(HTTP Client)\nEntity CRUD, Type Discovery",
    fillcolor="#fef3c7",
    color="#a16207",
)

listener = node(
    "Listener",
    "Listener\n(Asio TCP Server)\nInbound HTTP Notifications",
    fillcolor="#dcfce7",
    color="#166534",
)

publisher = node(
    "Publisher",
    "Publisher\n(xtypes -> NGSIv2 JSON)",
    fillcolor="#fee2e2",
    color="#991b1b",
)

subscriber = node(
    "Subscriber",
    "Subscriber\n(NGSIv2 JSON -> xtypes)",
    fillcolor="#ffedd5",
    color="#9a3412",
)

conversion = node(
    "conversion",
    "conversion.hpp\nType Mapping Layer",
    shape="cylinder",
    style="filled",
    fillcolor="#e2e8f0",
    color="#334155",
)

# ---- External FIWARE Context Broker ----
context_broker = node(
    "ContextBroker",
    "FIWARE Context Broker\n(Orion)\nNGSIv2 REST API",
    shape="cylinder",
    style="filled",
    fillcolor="#f1f5f9",
    color="#475569",
    penwidth=2,
    fontsize=12,
)

# ---- ROS 2 publishers/subscribers (data sources) ----
ros2_pub = node(
    "ROS2Publisher",
    "ROS 2 Publisher\n(xTypes DynamicData)",
    shape="ellipse",
    style="filled",
    fillcolor="#ede9fe",
    color="#4338ca",
)

ros2_sub = node(
    "ROS2Subscriber",
    "ROS 2 Subscriber\n(xTypes DynamicData)",
    shape="ellipse",
    style="filled",
    fillcolor="#ede9fe",
    color="#4338ca",
)

# ---- Edges: control flow & data flow ----
# SystemHandle orchestrates plugin components (internal, bidirectional)
for comp in (ngsiv2_connector, listener, publisher, subscriber, conversion):
    edge = dot.edge(system_handle, comp, color="#1e40af", style="dashed",
                    label="configure / advertise / subscribe / spin_once", penwidth=1.5)
    edge.attr["dir"] = "both"

# Publisher -> conversion translation step
dot.edge(publisher, conversion, color="#991b1b", style="dotted", label="convert()")

# Publisher -> NGSIV2Connector -> ContextBroker (entity creation/update)
dot.edge(publisher, ngsiv2_connector, color="#a16207", style="solid", label="POST entities")
dot.edge(ngsiv2_connector, context_broker, color="#a16207", style="solid",
         label="REST API", penwidth=2)

# ContextBroker -> NGSIV2Connector (type discovery, subscriptions)
dot.edge(context_broker, ngsiv2_connector, color="#475569", style="dashed",
         label="Type Discovery", penwidth=1.5)

# Listener <-> ContextBroker (TCP notifications) and -> Subscriber
listener_conn = dot.edge(listener, context_broker, color="#166534", style="solid",
                         label="TCP POST notifications", penwidth=2)
listener_conn.attr["dir"] = "both"
dot.edge(listener, subscriber, color="#166534", style="dashed",
         label="invoke callbacks", penwidth=1.5)

# ROS 2 Publisher -> Publisher (topic data)
dot.edge(ros2_pub, publisher, color="#4338ca", style="solid",
         label="xTypes DynamicData", penwidth=1.5)

# Publisher -> Subscriber (IS data flow within plugin)
dot.edge(publisher, subscriber, color="#9a3412", style="dotted",
         label="topic data", penwidth=1.5)

# ROS 2 Subscriber <- Subscriber (IS callback)
dot.edge(subscriber, ros2_sub, color="#4338ca", style="solid",
         label="xTypes DynamicData", penwidth=1.5)

# ---- Legend / annotations ----
legend = node(
    "Legend",
    "Legend\n"
    "  - - - -  Control flow (dashed)\n"
    "  - - - -  Bidirectional\n"
    "  - - - -  Request/Response (REST, HTTP)\n"
    "  ....  Translation (xtypes <-> NGSIv2 JSON)\n"
    "  [ ]   Component (plugin)\n"
    "  ( )   External system (FIWARE Context Broker, ROS 2)",
    fillcolor="#fafafa",
    color="#94a3b8",
    fontsize=10,
)

dot.render(cleanup=False)