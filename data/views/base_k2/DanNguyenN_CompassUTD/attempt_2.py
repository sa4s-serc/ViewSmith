from graphviz import Digraph

dot = Digraph(comment="CompassUTD Architecture", format="png")
dot.attr(rankdir="TB", bgcolor="white")
dot.attr("node", fontname="Helvetica", fontsize="11", style="rounded,filled", margin="0.2,0.15")
dot.attr("edge", fontname="Helvetica", fontsize="9", color="#555555")

# Styling per element type
CLIENT_STYLE = dict(fillcolor="#dbe9f6", fontcolor="#1a5276")
API_STYLE = dict(fillcolor="#ffe9d6", fontcolor="#7e5109")
COMPONENT_STYLE = dict(fillcolor="#d5f5e3", fontcolor="#1e8449")
DB_STYLE = dict(fillcolor="#f9e2d0", fontcolor="#943126")
EXTERNAL_STYLE = dict(fillcolor="#fadbd8", fontcolor="#943126")
CLUSTER_STYLE = dict(fillcolor="#fff3d6", fontcolor="#7d6608", style="rounded,filled")

# Nodes
client = dot.node("client", "Client\n(Web/Chat UI)", **CLIENT_STYLE)

with dot.subgraph(name="cluster_api") as api_cluster:
    api_cluster.attr(label="FastAPI Backend (Docker / Google Cloud Run)", **CLUSTER_STYLE)
    fastapi = api_cluster.node("fastapi", "FastAPI\nBackend API", **API_STYLE)
    inference = api_cluster.node("inference", "CompassInference\n(Orchestrator)", **COMPONENT_STYLE)

with dot.subgraph(name="cluster_pipeline") as pipeline_cluster:
    pipeline_cluster.attr(label="Inference Pipeline", **CLUSTER_STYLE)
    frontend = pipeline_cluster.node("frontend", "Request Flow", **COMPONENT_STYLE)
    filter_llm = pipeline_cluster.node("filter_llm", "Filter LLM\n(PaLM 2 / Vertex AI)", **COMPONENT_STYLE)
    agent = pipeline_cluster.node("agent", "CompassAgent\n(ReAct AgentExecutor)", **COMPONENT_STYLE)
    chat_llm = pipeline_cluster.node("chat_llm", "Chat LLM\n(PaLM 2 / Vertex AI)", **COMPONENT_STYLE)
    memory = pipeline_cluster.node("memory", "ReadOnlySharedMemory\n(ConversationBufferWindowMemory)", **COMPONENT_STYLE)
    tools = pipeline_cluster.node("toolkit", "LangChain Toolkit\n(5 BaseTools)", **COMPONENT_STYLE)

with dot.subgraph(name="cluster_external") as external_cluster:
    external_cluster.attr(label="External Services", **CLUSTER_STYLE)
    google_search = external_cluster.node("google_search", "Google Programmable\nSearch Engine", **EXTERNAL_STYLE)
    rate_my_prof = external_cluster.node("rate_my_prof", "RateMyProfessors\nAPI", **EXTERNAL_STYLE)

mongo = dot.node("mongo", "MongoDB\n(Conversation History)", **DB_STYLE)

# Edges: data flow
dot.edge(client, fastapi, label="HTTPS POST /inference/")
dot.edge(fastapi, frontend, label="1. Request flow")
dot.edge(frontend, inference, label="2. Route to pipeline")
dot.edge(inference, filter_llm, label="3. Security filter")
dot.edge(inference, agent, label="4. Execute agent loop")
dot.edge(agent, tools, label="5. Tool calls", style="dashed")
dot.edge(agent, chat_llm, label="6. LLM reasoning", style="dashed")
dot.edge(agent, memory, label="7. Session memory", style="dashed")
dot.edge(tools, google_search, label="Search", style="dashed")
dot.edge(tools, rate_my_prof, label="Ratings", style="dashed")
dot.edge(inference, chat_llm, label="8. Final response", style="dashed")
dot.edge(memory, mongo, label="9. Persist history", style="dotted")
dot.edge(fastapi, memory, label="10. Retrieve history", style="dotted")

if __name__ == "__main__":
    dot.render("compass_UTD_architecture", cleanup=True)