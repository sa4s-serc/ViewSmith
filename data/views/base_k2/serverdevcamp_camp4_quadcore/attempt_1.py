import graphviz

dot = graphviz.Digraph(
    comment="BTS Twitter Analytics Platform Architecture",
    format="png",
    graph_attr={"rankdir": "TB", "bgcolor": "white"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

# Color palette
COLOR_CLIENT = "#4A90E2"   # Blue - React frontend
COLOR_GATEWAY = "#5B9BD5"  # Light blue - API Gateway
COLOR_BACKEND = "#8B0000"  # Dark red - Spring Boot services
COLOR_PIPELINE = "#2E7D32" # Green - Data pipeline
COLOR_DB = "#F39C12"       # Orange - Databases
COLOR_AUTH = "#E74C3C"     # Red - Auth
COLOR_GENERIC = "#34495E"   # Dark gray - generic

def add_node(name, label, fillcolor, shape="box", style=None):
    """Add a node with consistent styling."""
    if style is None:
        style = "rounded,filled"
    dot.node(name, label, fillcolor=fillcolor, shape=shape, style=style)

def add_edge(from_node, to_node, label=None, color=None, style=None, arrowstyle="-|>"):
    """Add an edge with optional label and styling."""
    if label:
        edge_label = f'"{label}"'
    else:
        edge_label = None
    if color:
        edge_color = color
    else:
        edge_color = "gray"
    dot.edge(from_node, to_node, label=edge_label, color=edge_color, style=style, arrowstyle=arrowstyle)

# ============================
# 1. CLIENT / FRONTEND LAYER
# ============================

add_node("client", "React Dashboard\n(BTSdeck)", COLOR_CLIENT)
add_node("login", "Login.jsx / Register.jsx", COLOR_CLIENT)
add_node("main", "Main.jsx - 4 Columns", COLOR_CLIENT)
add_node("search_col", "SearchColumn.jsx", COLOR_CLIENT)
add_node("bts_col", "BtsColumn.jsx\n(WebSocket + REST)", COLOR_CLIENT)
add_node("rank_col", "RankingColumn.jsx", COLOR_CLIENT)
add_node("trend_col", "TrendColumn.jsx", COLOR_CLIENT)

# ============================
# 2. API GATEWAY
# ============================

add_node("gateway", "API Gateway\n(Spring Cloud Gateway)\nport 5000", COLOR_GATEWAY)

# ============================
# 3. BACKEND SERVICES
# ============================

add_node("auth_server", "Auth Server\n(Spring Boot)\nport 8083\nJWT HS512 auth", COLOR_AUTH)
add_node("data_sending", "Data-Sending Server\n(Spring Boot)\nport 8888\nCassandra + WebSocket", COLOR_BACKEND)
add_node("follow_server", "User-Activity Server\n(Spring Boot)\nport 8086", COLOR_BACKEND)
add_node("trend_api", "Trend API\n(Express.js)\nport 3888", COLOR_BACKEND)
add_node("twitter_api", "Twitter API (Tweepy)", COLOR_PIPELINE)

# ============================
# 4. DATA PIPELINE
# ============================

add_node("kafka", "Kafka\ntopics: tweets, retweets", COLOR_PIPELINE)
add_node("spark_streams", "Spark Streaming\ntweets, retweets consumers", COLOR_PIPELINE)
add_node("spark_batch", "Spark Batch Jobs\n(~20s loop)\nRedis rankings", COLOR_PIPELINE)

# ============================
# 5. DATABASES
# ============================

add_node("cassandra", "Cassandra\nkeyspace: bts", COLOR_DB)
add_node("redis", "Redis\nhashtags, tweetRank, tokens", COLOR_DB)
add_node("mysql", "MySQL\nusers auth", COLOR_DB)
add_node("mongodb", "MongoDB\nfollows", COLOR_DB)

# ============================
# 6. CONNECTORS / DATA FLOW
# ============================

# Twitter ingestion
add_edge("twitter_api", "kafka", label="streams tweets", color=COLOR_PIPELINE)
add_edge("kafka", "spark_streams", label="topics", color=COLOR_PIPELINE)
add_edge("spark_streams", "cassandra", label="writes", color=COLOR_PIPELINE)

# Spark batch -> Redis
add_edge("spark_batch", "cassandra", label="reads", color=COLOR_PIPELINE)
add_edge("spark_batch", "redis", label="writes rankings", color=COLOR_PIPELINE)

# Auth database
add_edge("auth_server", "mysql", label="users", color=COLOR_DB, style="dashed")

# Follow database
add_edge("follow_server", "mongodb", label="follows", color=COLOR_DB, style="dashed")

# Redis token storage
add_edge("auth_server", "redis", label="refresh tokens", color=COLOR_DB, style="dashed")

# ============================
# 7. API GATEWAY ROUTES
# ============================

add_edge("client", "gateway", label="HTTPS/REST", color="black", style="solid")
add_edge("client", "gateway", label="WebSocket STOMP", color="black", style="dashed", arrowstyle="-|>")

# Gateway routes
add_edge("gateway", "auth_server", label="/auth/**", color="black")
add_edge("gateway", "follow_server", label="/follow/**", color="black")
add_edge("gateway", "data_sending", label="/data/**", color="black")
add_edge("gateway", "trend_api", label="/trend/**", color="black")
add_edge("gateway", "data_sending", label="/wscn/**", color="black", style="dashed")

# ============================
# 8. FRONTEND -> BACKEND DATA
# ============================

add_edge("main", "search_col", label="renders", color="gray", style="dotted")
add_edge("main", "bts_col", label="renders", color="gray", style="dotted")
add_edge("main", "rank_col", label="renders", color="gray", style="dotted")
add_edge("main", "trend_col", label="renders", color="gray", style="dotted")

add_edge("login", "gateway", label="/auth/login", color="black", style="solid")
add_edge("search_col", "gateway", label="POST /data/search/**", color="black", style="solid")
add_edge("bts_col", "gateway", label="WebSocket /wscn + GET /data/pastbts/**", color="black", style="dashed")
add_edge("rank_col", "gateway", label="GET /trend/hashtag", color="black", style="solid")
add_edge("trend_col", "gateway", label="GET /trend/tweet", color="black", style="solid")

# ============================
# 9. BACKEND INTERNAL CONNECTIONS
# ============================

# Auth server internal
add_edge("auth_server", "redis", label="token validation", color=COLOR_DB, style="dotted")

# Data-Sending -> Redis (token validation)
add_edge("data_sending", "redis", label="validate st-{user} token", color=COLOR_DB, style="dotted")

# Follow server -> Auth (user lookups)
add_edge("follow_server", "auth_server", label="user info", color="gray", style="dotted")

# Trend API -> Redis
add_edge("trend_api", "redis", label="reads rankings", color=COLOR_DB, style="solid")

# Data-Sending -> Cassandra
add_edge("data_sending", "cassandra", label="reads tweet_dataset", color=COLOR_DB, style="solid")

# ============================
# 10. LEGEND
# ============================

legend = dot.subgraph(
    graph_attr={"label": "Legend", "style": "rounded", "bgcolor": "#F8F8F8", "color": "#999999"}
)
legend.node("legend_client", "Client", fillcolor=COLOR_CLIENT)
legend.node("legend_gateway", "API Gateway", fillcolor=COLOR_GATEWAY)
legend.node("legend_backend", "Backend Service", fillcolor=COLOR_BACKEND)
legend.node("legend_pipeline", "Data Pipeline", fillcolor=COLOR_PIPELINE)
legend.node("legend_db", "Database", fillcolor=COLOR_DB)
legend.node("legend_edge", "WebSocket / Event (dashed)", shape="box")
legend.edge("legend_edge", "legend_client", label="", style="dashed", color="black")

# Render the diagram
dot.render("bts_architecture", cleanup=True)
dot.save("bts_architecture")