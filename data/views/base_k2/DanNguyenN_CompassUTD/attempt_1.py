from graphviz import Digraph

dot = Digraph(comment="CompassUTD Architecture", format="png")
dot.attr(rankdir="TB", bgcolor="white")
dot.attr("node", fontname="Helvetica", fontsize="11", style="rounded,filled", margin="0.2,0.15")
dot.attr("edge", fontname="Helvetica", fontsize="9", color="#555555")

# Styling per element type
CLIENT_STYLE = "fillcolor:#dbe9f6,fontcolor:#1a5276"
API_STYLE = "fillcolor:#ffe9d6,fontcolor:#7e5109"
COMPONENT_STYLE = "fillcolor:#d5f5e3,fontcolor:#1e8449"
DB_STYLE = "fillcolor:#f9e2d0,fontcolor:#943126"
EXTERNAL_STYLE = "fillcolor:#fadbd8,fontcolor:#943126"

# Nodes
client = dot.node("client", "Client\n(Web/Chat UI)", **CLIENT_STYLE)

fastapi = dot.node("fastapi", "FastAPI\nBackend API", **API_STYLE)
frontend = dot.node("frontend", "Frontend\nRequest Flow", **COMPONENT_STYLE)

inference = dot.node("inference", "CompassInference\n(Orchestrator)", **COMPONENT_STYLE)
filter_llm = dot.node("filter_llm", "Filter LLM\n(PaLM 2 / Vertex AI)", **COMPONENT_STYLE)
agent = dot.node("agent", "CompassAgent\n(ReAct AgentExecutor)", **COMPONENT_STYLE)
chat_llm = dot.node("chat_llm", "Chat LLM\n(PaLM 2 / Vertex AI)", **COMPONENT_STYLE)
memory = dot.node("memory", "ReadOnlySharedMemory\n(ConversationBufferWindowMemory)", **COMPONENT_STYLE)
mongo = dot.node("mongo", "MongoDB\n(Conversation History)", **DB_STYLE)
tools = dot.node("tools", "Tool Toolkit\n(5 LangChain BaseTools)", **COMPONENT_STYLE)
search = dot.node("google_search", "Google Programmable\nSearch Engine", **EXTERNAL_STYLE)
rate = dot.node("rate_my_prof", "RateMyProfessors\nAPI", **EXTERNAL_STYLE)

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
dot.edge(inference, chat_llm, label="7b. Final response", style="dashed")
dot.edge(memory, mongo, label="8. Persist history")
dot.edge(fastapi, memory, label="9. Retrieve history", style="dotted")

# Deployment annotation
dot.attr("cluster", label="Deployment: Docker / Google Cloud Run", fontcolor="#555555")
dot.node("deploy", "Containerized API\n(Docker / Cloud Run)", **API_STYLE)

if __name__ == "__main__":
    dot.render("compass_UTD_architecture", cleanup=True)