import graphviz

dot = graphviz.Digraph("PolicyGuruArchitecture", format="png")
dot.attr(rankdir="LR")
dot.attr("graph", fontname="Arial", fontsize="14")
dot.attr("node", fontname="Arial")
dot.attr("edge", fontname="Arial")

# Title
with dot.subgraph(name="cluster_title") as title:
    title.attr(kind="table")
    title.node("title", "Policy Guru Insurance Chatbot — Microservice RAG Architecture", shape="box", style="filled", fillcolor="#1f4e79", fontcolor="white", fontsize="16")

# Legend
with dot.subgraph(name="cluster_legend") as legend:
    legend.attr(label="Legend", style="rounded", fontsize="12", fontname="Arial", fillcolor="#f2f2f2", color="#808080")
    legend.node("leg_db", "Vector DB (Qdrant)", shape="cylinder", fillcolor="#dbe9f9", style="filled", fontsize="11")
    legend.node("leg_svc", "Microservice (Docker)", shape="box", fillcolor="#e2efda", style="filled", fontsize="11")
    legend.node("leg_data", "Data Asset (PDFs / Embeddings)", shape="folder", fillcolor="#fff2cc", style="filled", fontsize="11")
    legend.node("leg_ext", "External Service (LLM / Web / S3)", shape="ellipse", fillcolor="#f8cecc", style="filled", fontsize="11")
    legend.node("leg_flow", "Flow / Dependency", shape="none", fillcolor="none")
    legend.edge("leg_flow", "leg_db", style="dashed", arrowhead="none")
    legend.edge("leg_db", "leg_flow", style="dashed", arrowhead="none")

# External / LLM / S3
dot.node("llm", "OpenAI GPT\n(LLM Generation)", shape="ellipse", fillcolor="#f8cecc", style="filled", fontsize="11")
dot.node("google", "Google News\n(Web Search)", shape="ellipse", fillcolor="#f8cecc", style="filled", fontsize="11")
dot.node("aws_s3", "AWS S3\n(Policy PDFs)", shape="ellipse", fillcolor="#f8cecc", style="filled", fontsize="11")

# Qdrant (Two Collections)
with dot.subgraph(name="cluster_qdrant") as qdrant:
    qdrant.attr(label="Qdrant Vector Database", style="rounded", fillcolor="#f2f2f2", color="#808080", fontsize="12")
    dot.node("qdrant", "Qdrant", shape="cylinder", fillcolor="#dbe9f9", style="filled", fontsize="12", fontweight="bold")
    dot.node("coll_chunks", "Collection: chunks\n(Deep Retrieval, k=10)", shape="box", fillcolor="#deebf7", style="filled", fontsize="10")
    dot.node("coll_summary", "Collection: summary\n(Metadata, Top-1 Retrieval)", shape="box", fillcolor="#deebf7", style="filled", fontsize="10")
    dot.edge("qdrant", "coll_chunks", style="invis")
    dot.edge("qdrant", "coll_summary", style="invis")

# Docker services (Microservices)
with dot.subgraph(name="cluster_app") as app:
    app.attr(label="Docker Services (Microservices)", style="rounded", fillcolor="#f2f2f2", color="#808080", fontsize="12")
    dot.node("data_preloader", "data_preloader\n(Async Init Service)", shape="box", fillcolor="#e2efda", style="filled", fontsize="11")
    dot.node("db_healthcheck", "db_healthcheck\n(Readiness Gateway)", shape="box", fillcolor="#e2efda", style="filled", fontsize="11")
    dot.node("app_svc", "app\n(Chainlit UI + Agent Runtime)", shape="box", fillcolor="#e2efda", style="filled", fontsize="11")
    dot.node("feedback_file", "feedback.txt\n(User Feedback)", shape="file", fillcolor="#fff2cc", style="filled", fontsize="10")

# Data assets
dot.node("policy_pdfs", "Policy PDFs\n(Downloaded from S3)", shape="folder", fillcolor="#fff2cc", style="filled", fontsize="10")
dot.node("dataset", "Shared Volume\n./data_preloader/dataset", shape="folder", fillcolor="#fff2cc", style="filled", fontsize="10")

# Agent loop components
dot.node("custom_parser", "CustomOutputParser\n(Final Answer detection)", shape="component", fillcolor="#e2efda", style="filled", fontsize="9")
dot.node("custom_prompt", "CustomPromptTemplate\n(Agent step formatting)", shape="component", fillcolor="#e2efda", style="filled", fontsize="9")
dot.node("chatbot", "ChatBOT class\n(chat / achat)", shape="component", fillcolor="#e2efda", style="filled", fontsize="9")

# Data pipeline components (internal to preloader)
dot.node("download", "Download Resources\n(get_filepaths, download_resources)", shape="component", fillcolor="#fff2cc", style="filled", fontsize="9")
dot.node("split", "Split by Index\n(get_policies_index, split_by_index)", shape="component", fillcolor="#fff2cc", style="filled", fontsize="9")
dot.node("create_splitter", "Tokenizer Splitter\n(tiktoken)", shape="component", fillcolor="#fff2cc", style="filled", fontsize="9")
dot.node("embed_load", "HF Embeddings + Qdrant Load\n(load_from_docs_qdrant)", shape="component", fillcolor="#fff2cc", style="filled", fontsize="9")

# Key flows / connectors
# Preloader -> Qdrant collections
dot.edge("embed_load", "coll_chunks", label="store chunks", style="solid", color="#2e75b6", fontsize="9")
dot.edge("embed_load", "coll_summary", label="store summaries", style="solid", color="#2e75b6", fontsize="9")
dot.edge("policy_pdfs", "download", label="download", style="dashed", color="#bf8f00", fontsize="9")
dot.edge("split", "policy_pdfs", label="split PDFs", style="dashed", color="#bf8f00", fontsize="9")
dot.edge("split", "create_splitter", label="tokenize", style="dashed", color="#bf8f00", fontsize="9")
dot.edge("create_splitter", "embed_load", label="feed docs", style="dashed", color="#bf8f00", fontsize="9")

# AWS S3 -> policy PDFs
dot.edge("aws_s3", "policy_pdfs", label="get_filepaths", style="dashed", color="#bf8f00", fontsize="9")

# Shared volume between preloader and app
dot.edge("dataset", "data_preloader", label="mount", style="dotted", color="#808080", fontsize="9")
dot.edge("data_preloader", "dataset", style="invis")
dot.edge("dataset", "app_svc", label="mount", style="dotted", color="#808080", fontsize="9")

# Healthcheck -> Qdrant readiness
dot.edge("db_healthcheck", "qdrant", label="wait readiness", style="dashed", color="#2e75b6", fontsize="9")

# App -> Qdrant (retrieval)
dot.edge("app_svc", "coll_chunks", label="retrieve chunks", style="solid", color="#2e75b6", fontsize="9")
dot.edge("app_svc", "coll_summary", label="top-1 metadata", style="solid", color="#2e75b6", fontsize="9")

# App -> LLM / Google News
dot.edge("app_svc", "llm", label="generate", style="solid", color="#c00000", fontsize="9")
dot.edge("app_svc", "google", label="web search", style="solid", color="#c00000", fontsize="9")

# Agent loop inside app
dot.edge("app_svc", "custom_prompt", label="inject tools", style="dotted", color="#2e75b6", fontsize="9")
dot.edge("app_svc", "custom_parser", label="parse output", style="dotted", color="#2e75b6", fontsize="9")
dot.edge("custom_parser", "chatbot", label="AgentAction/Finish", style="dotted", color="#2e75b6", fontsize="9")
dot.edge("chatbot", "custom_parser", style="dotted", color="#2e75b6", label="chat/achat", fontsize="9")

# Feedback
dot.edge("app_svc", "feedback_file", label="save 👍/👎", style="dashed", color="#808080", fontsize="9")
dot.edge("feedback_file", "app_svc", style="invis")

# Trigger edges (data_preloader -> download/split)
dot.edge("data_preloader", "download", style="invis")
dot.edge("download", "split", style="invis")
dot.edge("data_preloader", "embed_load", style="invis")

# Save output
dot.render("policy_guru_architecture", cleanup=False)