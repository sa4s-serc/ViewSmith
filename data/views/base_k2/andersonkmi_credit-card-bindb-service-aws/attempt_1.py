from graphviz import Digraph


def generate_architecture_diagram(output_path="architecture"):
    """
    Generate an architectural diagram for the Sakura MK I platform.

    The diagram visualizes the event-driven serverless data processing pipeline:
      S3 (CSV upload) -> SQS/Kinesis (queue) -> Lambda consumers -> DynamoDB -> API Gateway

    Components are drawn as boxes in a left-to-right flow with distinct colors
    per layer (ingestion, messaging, processing, storage, access), and annotations
    capture key design concerns (decoupling, scalability, cost optimization).
    """
    dag = Digraph(
        name="sakura-bindb-service-aws",
        format="png",
        graph_attr={
            "rankdir": "LR",
            "bgcolor": "white",
            "fontname": "Helvetica",
            "fontsize": "12",
            "label": "Sakura MK I \\u2014 Credit Card Bindb Service on AWS\nEvent-Driven Serverless Data Processing Pipeline",
            "labelloc": "t",
            "labeljust": "center",
            "nodesep": "0.6",
            "ranksep": "1.2",
        },
        node_attr={
            "shape": "box",
            "style": "rounded,filled",
            "fontname": "Helvetica",
            "fontsize": "11",
        },
        edge_attr={
            "fontname": "Helvetica",
            "fontsize": "10",
            "arrowhead": "vee",
            "color": "#555555",
        },
    )

    # --- Title / context annotation node ------------------------------------
    title = dag.node(
        "title",
        "Event-Driven Pipeline:\nS3 Upload \\u2192 Message Queue \\u2192 Lambda Processing \\u2192 DynamoDB \\u2192 API Gateway",
        shape="note",
        style="filled,rounded",
        fillcolor="#f0f4f8",
        color="#2b5876",
        fontsize="10",
        fontcolor="#123",
    )
    title.attr(label="", visible=True)

    # --- Layer 1: Ingestion (S3) ---------------------------------------------
    s3 = dag.node(
        "s3",
        "S3\nCSV File Upload\n(CSV Processing Repo:\nsakura-csv-reader-aws-lambda)",
        shape="cylinder",
        fillcolor="#dbe9f9",
        color="#2b75bb",
        fontsize="10",
    )

    # --- Layer 2: Messaging (SQS / Kinesis) -----------------------------------
    queue = dag.node(
        "queue",
        "SQS / Kinesis\nMessage Queue\n(Decoupled buffering\nfor async processing)",
        shape="cylinder",
        fillcolor="#fff3cd",
        color="#d9a400",
        fontsize="10",
    )

    # --- Layer 3: Processing (Lambda consumers) ------------------------------
    consumer = dag.node(
        "consumer",
        "Lambda Consumer\n(Scala)\n(Repo: sakura-bindb-consumer-aws-lambda)\nLoads BindB info into persistent store",
        shape="box",
        fillcolor="#e2f0d9",
        color="#538135",
        fontsize="10",
    )

    # --- Layer 4: Storage (DynamoDB) ------------------------------------------
    dynamodb = dag.node(
        "dynamodb",
        "DynamoDB\nPersistent Storage\n(BindB records)",
        shape="cylinder",
        fillcolor="#e2d5f1",
        color="#8064a2",
        fontsize="10",
    )

    # --- Layer 5: API Gateway / Access ----------------------------------------
    apigw = dag.node(
        "apigw",
        "API Gateway\nExternal Access\n(Lambda functions + custom\nauth authorizer)",
        shape="box",
        fillcolor="#fde9d9",
        color="#b45f06",
        fontsize="10",
    )

    # --- Future improvement annotation ---------------------------------------
    future = dag.node(
        "future",
        "Cost Optimization:\nReplace DynamoDB reads with\nin-memory cache (ElastiCache/Memcached)\nAPI Gateway reads bins directly from cache",
        shape="note",
        style="filled,dashed",
        fillcolor="#f2f2f2",
        color="#999999",
        fontsize="9",
        fontcolor="#555555",
    )

    # --- Edges: main data flow (event-driven, unidirectional) -----------------
    dag.edge("s3", "queue", label="publish batch messages", color="#2b75bb", penwidth="1.5")
    dag.edge("queue", "consumer", label="consume records", color="#d9a400", penwidth="1.5")
    dag.edge("consumer", "dynamodb", label="persist BindB data", color="#8064a2", penwidth="1.5")
    dag.edge("dynamodb", "apigw", label="read via API", color="#b45f06", penwidth="1.5")

    # --- Annotations for architectural qualities -----------------------------
    dag.edge("title", "s3", style="invis", color="white", penwidth="0")
    dag.edge("title", "queue", style="invis", color="white", penwidth="0")
    dag.edge("title", "consumer", style="invis", color="white", penwidth="0")
    dag.edge("title", "dynamodb", style="invis", color="white", penwidth="0")
    dag.edge("title", "apigw", style="invis", color="white", penwidth="0")

    # --- Future-state dashed reference (not part of current flow) ------------
    dag.edge(
        "dynamodb",
        "future",
        style="dashed",
        color="#999999",
        label="current state",
        constraint="false",
        fontsize="8",
    )
    dag.edge(
        "future",
        "apigw",
        style="dashed",
        color="#999999",
        label="target state",
        constraint="false",
        fontsize="8",
    )

    dag.render(output_path, cleanup=True)
    print(f"Diagram rendered to {output_path}.png")
    return output_path


if __name__ == "__main__":
    generate_architecture_diagram()