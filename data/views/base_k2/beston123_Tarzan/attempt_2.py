from graphviz import Digraph

dot = Digraph(comment="Tarzan Distributed Transaction System", format="png")
dot.attr(rankdir="TB", bgcolor="#f7f7f7")
dot.attr("graph", splines="true", nodesep="0.6", ranksep="0.8")

# ---------- palette ----------
C_CLIENT = "#dbeafe"   # client layer
C_RPC    = "#fef3c7"   # rpc layer
C_REGISTRY = "#dcfce7" # registry layer
C_MQ     = "#e0f2fe"   # mq layer
C_STORE  = "#ffedd5"   # store layer
C_EXTERNAL = "#f3e8ff" # external infra
C_MASTER = "#fde68a"

# ---------- helper ----------
def layer(name, color, label):
    dot.node(name, label=label, shape="box3d", style="filled,rounded",
             penwidth="1.4", fillcolor=color, width="1.6", height="0.5")

# ---------- layers ----------
layer("client_layer", C_CLIENT, "Client Layer (tarzan-client)")
layer("rpc_layer", C_RPC, "RPC Layer (tarzan-rpc)")
layer("registry_layer", C_REGISTRY, "Registry Layer (tarzan-registry)")
layer("mq_layer", C_MQ, "MQ Layer (tarzan-mq) — RocketMQ")
layer("store_layer", C_STORE, "Persistence Layer (tarzan-store)")
layer("external_layer", C_EXTERNAL, "External Infrastructure")

# ---------- client nodes ----------
client_style = dict(fillcolor=C_CLIENT, penwidth="1.2", shape="box", style="filled,rounded")
c1 = dot.node("ClientController", "ClientController\n(singleton facade)", **client_style)
c2 = dot.node("ServerManager", "ServerManager\n(heartbeat batching \u226464)", **client_style)
c3 = dot.node("ClusterClient", "ClusterClient\nFailfast / Failover\n+ load balancing\n(Random / RR / Weighted)", **client_style)
c4 = dot.node("NettyRpcClient", "Netty RPC Client\n(connection pool, semaphore\nflow control, response table)", **client_style)
c5 = dot.node("RocketMQMessageSender", "RocketMQMessageSender\n(async transaction-state checks)", **client_style)
c6 = dot.node("TarzanExample", "Example / Tests\n(TarzanTestCase, consumers,\nbenchmarks)", **client_style)

# ---------- rpc nodes ----------
rpc_style = dict(fillcolor=C_RPC, penwidth="1.2", shape="box", style="filled,rounded")
r1 = dot.node("Protocol", "Protocol.java\n(length-prefixed frames)", **rpc_style)
r2 = dot.node("NettyRpcServer", "NettyRpcServer\n(processor table, event\nexecutor)", **rpc_style)
r3 = dot.node("RpcHook", "RpcHook proxy\n(metrics / tracing)", **rpc_style)

# ---------- registry nodes ----------
reg_style = dict(fillcolor=C_REGISTRY, penwidth="1.2", shape="box", style="filled,rounded")
rg1 = dot.node("ZooKeeperRegistry", "AbstractZooKeeperRegistry\n(root /tarzan, ephemeral\nsequential registration)", **reg_style)
rg2 = dot.node("ClientZooKeeperRegistry", "ClientZooKeeperRegistry\n(discovered servers, failover\ndetection)", **reg_style)
rg3 = dot.node("MasterElection", "Master election\n(lowest serverId = master)\nisMaster() gating", **reg_style)

# ---------- mq nodes ----------
mq_style = dict(fillcolor=C_MQ, penwidth="1.2", shape="box", style="filled,rounded")
m1 = dot.node("RocketMQHandler", "RocketMQHandler\n(persists msg, async MQ send)", **mq_style)
m2 = dot.node("RocketMQConsumeRecorder", "RocketMQConsumeRecorder\n(CONSUME_SUCCESS /\nRECONSUME_LATER)", **mq_style)
m3 = dot.node("RocketMQTransactionChecker", "RocketMQTransactionChecker\n(checkTransactionState\nasync sampled callback)", **mq_style)
m4 = dot.node("KafkaHandler", "KafkaHandler\n(stub \u2014 returns null)", **mq_style)

# ---------- store nodes ----------
store_style = dict(fillcolor=C_STORE, penwidth="1.2", shape="box", style="filled,rounded")
s1 = dot.node("RocketMQStore", "RocketMQStoreService\n5 logical tables \u00d7 64 physical\nshards (PreciseTableSharding256_64)", **store_style)
s2 = dot.node("ToCheckToSend", "MessageToCheckJob / MessageToSendJob\n(idempotent retries, Redis\ndistributed lock, 600s windows)", **store_style)
s3 = dot.node("Aggregator", "MessageAggregateScheduledService\n(Template Method: pagination +\naggregation plan)", **store_style)

# ---------- external nodes ----------
ext_style = dict(fillcolor=C_EXTERNAL, penwidth="1.2", shape="cylinder", style="filled,rounded")
z = dot.node("zookeeper", "ZooKeeper\n(ZK session 5s, connect 3s)", **ext_style)
r = dot.node("rocketmq", "RocketMQ", **ext_style)
d = dot.node("redis", "Redis\n(ShardedJedisPool \u2014 locks only)", **ext_style)
db = dot.node("mysql", "MySQL / MyBatis +\nDruid + ShardingJDBC\nResult<T> error codes", **ext_style)

# ---------- edges: client -> rpc ----------
dot.edge(c1, r2, label="[PREPARE] / [COMMIT] / [ROLLBACK]\nResult<T> (msgId deprecated)",
         arrowhead="normal", color="#2563eb", penwidth="1.6",
         constraint=False, style="solid")
dot.edge(c1, r3, label="doBeforeRequest /\ndoAfterResponse", color="#7c3aed",
         arrowhead="normal", style="dashed", constraint=False)
dot.edge(c4, r2, label="Netty frames\n(length + protocolType\n+ headerLength + body)",
         color="#2563eb", arrowhead="normal", penwidth="1.4",
         constraint=False, style="solid")
dot.edge(c3, c1, label="invokeSync(timeout, retryTimes, list, arg)\nTemplate Method",
         color="#059669", arrowhead="normal", penwidth="1.3", style="dashed",
         constraint=False)
dot.edge(c1, c2, label="sends heartbeats\n(HeartbeatData: clientId +\nproducer groups, 30s interval)",
         color="#059669", arrowhead="normal", penwidth="1.2", style="dashed",
         constraint=False)
dot.edge(c3, c4, label="RPC invocations", color="#2563eb",
         arrowhead="normal", penwidth="1.2", style="dashed", constraint=False)

# ---------- edges: client -> mq (async) ----------
dot.edge(c5, m1, label="RocketMQ send / async\ntransaction-state checks", color="#0891b2",
         arrowhead="open", penwidth="1.4", style="dashed",
         constraint=False)

# ---------- edges: rpc <-> store ----------
dot.edge(r2, s1, label="store persistence\n(synchronous, before MQ send)",
         color="#c2410c", arrowhead="normal", penwidth="1.4",
         constraint=False)
dot.edge(r2, s2, label="reads / writes\nto-check & to-send", color="#c2410c",
         arrowhead="normal", penwidth="1.2", style="dashed",
         constraint=False)
dot.edge(s3, s1, label="aggregation plan\npowers check/send jobs",
         color="#c2410c", arrowhead="normal", penwidth="1.2",
         style="dashed", constraint=False)
dot.edge(s2, s3, label="scheduled jobs\n(600s windows)", color="#c2410c",
         arrowhead="normal", penwidth="1.2", style="dashed",
         constraint=False)

# ---------- edges: store <-> external ----------
dot.edge(s1, db, label="JDBC / Druid", color="#7c3aed",
         arrowhead="both", penwidth="1.4", constraint=False)
dot.edge(s2, d, label="distributed lock", color="#7c3aed",
         arrowhead="both", penwidth="1.2", style="dashed",
         constraint=False)

# ---------- edges: registry <-> external ----------
dot.edge(rg1, z, label="ZooKeeper", color="#7c3aed",
         arrowhead="normal", penwidth="1.4", constraint=False)
dot.edge(rg3, rg1, label="isMaster() gating", color="#8a8a8a",
         arrowhead="normal", penwidth="1.2", style="dashed", constraint=False)

# ---------- edges: registry <-> client ----------
dot.edge(c1, rg2, label="registry client\n(discover servers, pool)",
         color="#059669", arrowhead="normal", penwidth="1.3", style="dashed",
         constraint=False)

# ---------- edges: mq <-> external ----------
dot.edge(m1, r, label="async fire-and-forget", color="#0891b2",
         arrowhead="open", penwidth="1.4", constraint=False)
dot.edge(m2, r, label="CONSUME_SUCCESS /\nRECONSUME_LATER", color="#0891b2",
         arrowhead="open", penwidth="1.2", style="dashed", constraint=False)
dot.edge(m3, r, label="transaction state\ncallback", color="#0891b2",
         arrowhead="open", penwidth="1.2", style="dashed", constraint=False)
dot.edge(m4, r, label="(stub)", color="#94a3b8", arrowhead="open",
         penwidth="1.0", style="dashed", constraint=False)

# ---------- cross-layer annotations ----------
dot.node("legend", label="Legend:\n  solid = synchronous RPC / persistence\n  dashed = async / callback / lifecycle\n  open arrow = fire-and-forget MQ",
         shape="note", fillcolor="#ffffff", fontsize="10",
         penwidth="1.0", fontname="Helvetica")

dot.render("tarzan_architecture", cleanup=True)