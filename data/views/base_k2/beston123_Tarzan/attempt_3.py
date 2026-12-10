Looking at the error, the issue is that `dot.edge(c1, r2, ...)` was called with `c1` and `r2` being the return values of `dot.node()`. However, `dot.node()` returns a `Node` object, not the string name. Actually, looking at the code, `dot.node()` should return the node object, but the error says `'NoneType' object has no attribute 'partition'` when trying to quote the edge name.

Wait, the error is in `quote_edge` - it's trying to partition the tail_name by `:` but tail_name is None. This means `c1` is None. But `dot.node()` should return a Node object...

Actually, looking more carefully - the error occurs at line 71 with `dot.edge(c1, r2, ...)`. The issue is that `dot.node()` returns a Node object, but when we pass it to `dot.edge()`, the `tail_name` becomes... hmm.

Actually, wait. Let me re-read. The error says `tail_name = self._quote_edge(tail_name)` and then `node, _, rest = identifier.partition(':')` where `identifier` is None. So `tail_name` is None.

Hmm, but `dot.node("ClientController", ...)` should work... unless the issue is that the `**client_style` dict contains `shape="box"` and other kwargs, and something is wrong.

Actually, I think the real issue might be that `dot.node()` returns a Node object, and when you pass a Node object to `dot.edge()`, the code does `tail_name = self._quote_edge(tail_name)` where tail_name is the Node object... but the error says it's None.

Wait, let me look at the graphviz library code. In `dot.py`, `edge()` method:
```python
def edge(self, tail_name, head_name, **kwargs):
    ...
    tail_name = self._quote_edge(tail_name)
```

And `_quote_edge`:
```python
def _quote_edge(self, identifier):
    if identifier is None:
        return None
    ...
```

Hmm, actually I don't have the exact code. But the error trace shows `quote_edge` is being called and `identifier` is None. So `tail_name` passed to `edge()` was None.

But we passed `c1` which should be a Node object from `dot.node()`. Unless... `dot.node()` returns None in this version? Let me check - in graphviz Python library, `Graph.node()` returns a `Node` object. So `c1 = dot.node(...)` gives a Node.

But wait - maybe the issue is that the `**client_style` kwarg dict has a key conflict. `client_style` includes `fillcolor=C_CLIENT, penwidth="1.2", shape="box", style="filled,rounded"`. These are all valid node attributes.

Hmm, actually, I wonder if the issue is that when calling `dot.node()`, the kwargs include positional args issue. Let me look:

```python
c1 = dot.node("ClientController", "ClientController\n(singleton facade)", **client_style)
```

This passes the name and label as positional, then style kwargs. That should be fine.

Actually, I think I need to just re-examine. The error is at line 71 which is:
```python
dot.edge(c1, r2, label="[PREPARE] / [COMMIT] / [ROLLBACK]\nResult<T> (msgId deprecated)", ...)
```

And `c1` is the result of `dot.node(...)`. If `dot.node()` returned None, then `c1` would be None, and `edge(None, r2, ...)` would fail with `quote_edge` getting None.

Wait, but `r2` is also a result of `dot.node()`. If both returned None, then... hmm.

Actually, I bet the issue is different. Let me look at the graphviz library more carefully. In recent versions of graphviz, `Graph.node()` returns a Node object. But maybe there's an issue with how kwargs are handled.

Actually, I just realized - maybe the problem is that `dot.node()` is not being called correctly because of shadowing. No...

Let me think about this differently. The simplest fix is to NOT use the return value of `dot.node()` and instead use string names directly. Instead of:

```python
c1 = dot.node("ClientController", ...)
```

Use just the string identifier:

```python
dot.node("ClientController", ...)
```

And then use string literals in `dot.edge()` calls.

This is the safest approach and avoids any issues with the return value of `dot.node()`.

Let me rewrite the code to use string names directly in edges, not the return values of node() calls.

Actually, I just realized the real issue! Looking at the graphviz library source code for `Node.__init__` or similar... 

Actually, you know what, I bet the issue is that `dot.node()` in the version being used returns None or the Node object's string representation causes issues. The safest fix is to use string names directly.

Let me rewrite the code completely, using string names for edges instead of node return values.

Also, I notice the previous code has some issues with the `**style` dicts being passed to `dot.node()` - the `style` key in the dict might conflict. Let me be careful.

Let me rewrite the entire code to be safe, using string names directly in edge calls.

Actually, I want to double-check one thing. In graphviz Python library, `Graph.node(name, label=None, **attrs)` returns a `Node` object. The Node object stores the name. When you do `dot.edge(node1, node2)`, the library might expect string names. Let me check...

Looking at the graphviz source code (from memory), `edge()` does:
```python
def edge(self, tail_name, head_name, **kwargs):
    ...
    self._quote_edge(tail_name)
```

Actually, `_quote_edge` should handle Node objects too since it checks for `:` in the string. But if the Node object's `__str__` or string conversion returns something unexpected...

You know what, let me just look at what the actual fix should be. The error clearly shows that `identifier` is None in `quote_edge`. This means `tail_name` passed to `edge()` was None. But we passed `c1` which was assigned from `dot.node()`.

OH WAIT. I think I see it now! The issue might be that `dot.node()` returns None in this particular version, OR the issue is that the `**client_style` dict has a key that's being interpreted as positional.

Actually no, `**dict` always passes as keyword args.

Hmm, let me look at this from another angle. The error trace shows:
```
File "attempt_2.py", line 71, in <module>
    dot.edge(c1, r2, label="[PREPARE] / [COMMIT] / [ROLLBACK]\nResult<T> (msgId deprecated)",
File "graphviz/dot.py", line 232, in edge
    tail_name = self._quote_edge(tail_name)
File "graphviz/quoting.py", line 105, in quote_edge
    node, _, rest = identifier.partition(':')
```

So `quote_edge` is called with `tail_name` = None. This means `c1` is None.

Why would `c1` be None? Because `dot.node()` returned None. 

Let me check the graphviz library version... Actually, in some versions of graphviz, `Graph.node()` might return None if there's an error, but that seems unlikely.

Actually, I just realized - maybe the issue is that `dot.node()` returns a Node object, but when you pass a Node object to `edge()`, the `_quote_edge` function tries to do `identifier.partition(':')` where `identifier` is the Node object... and Node objects might not have a `.partition` method, so it would raise AttributeError on `identifier.partition`, not on `identifier` being None.

But the error says `'NoneType' object has no attribute 'partition'`, which means `identifier` is None.

So `tail_name` (which is `c1`) is None. This means `dot.node("ClientController", "ClientController\n(singleton facade)", **client_style)` returned None.

Hmm, this is strange. Let me check if maybe the issue is with the `**client_style` dict containing `style="filled,rounded"` - maybe `style` is a reserved parameter in `node()`?

Actually, I don't think so. `node()` accepts `**attrs` for any Graphviz attribute.

Let me just try a different approach - I'll use string names directly and not rely on the return value of `dot.node()`. This is the safest and most common pattern for graphviz Python code.

Let me rewrite the entire code:

```python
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
client_style = dict(fillcolor=C_CLIENT, penwidth="1.2", shape="box", style="filled")
dot.node("ClientController", "ClientController\n(singleton facade)", **client_style)
dot.node("ServerManager", "ServerManager\n(heartbeat batching \u226464)", **client_style)
dot.node("ClusterClient", "ClusterClient\nFailfast / Failover\n+ load balancing\n(Random / RR / Weighted)", **client_style)
dot.node("NettyRpcClient", "Netty RPC Client\n(connection pool, semaphore\nflow control, response table)", **client_style)
dot.node("RocketMQMessageSender", "RocketMQMessageSender\n(async transaction-state checks)", **client_style)
dot.node("TarzanExample", "Example / Tests\n(TarzanTestCase, consumers,\nbenchmarks)", **client_style)

# ---------- rpc nodes ----------
rpc_style = dict(fillcolor=C_RPC, penwidth="1.2", shape="box", style="filled")
dot.node("Protocol", "Protocol.java\n(length-prefixed frames)", **rpc_style)
dot.node("NettyRpcServer", "NettyRpcServer\n(processor table, event\nexecutor)", **rpc_style)
dot.node("RpcHook", "RpcHook proxy\n(metrics / tracing)", **rpc_style)

# ---------- registry nodes ----------
reg_style = dict(fillcolor=C_REGISTRY, penwidth="1.2", shape="box", style="filled")
dot.node("ZooKeeperRegistry", "AbstractZooKeeperRegistry\n(root /tarzan, ephemeral\nsequential registration)", **reg_style)
dot.node("ClientZooKeeperRegistry", "ClientZooKeeperRegistry\n(discovered servers, failover\ndetection)", **reg_style)
dot.node("MasterElection", "Master election\n(lowest serverId = master)\nisMaster() gating", **reg_style)

# ---------- mq nodes ----------
mq_style = dict(fillcolor=C_MQ, penwidth="1.2", shape="box", style="filled")
dot.node("RocketMQHandler", "RocketMQHandler\n(persists msg, async MQ send)", **mq_style)
dot.node("RocketMQConsumeRecorder", "RocketMQConsumeRecorder\n(CONSUME_SUCCESS /\nRECONSUME_LATER)", **mq_style)
dot.node("RocketMQTransactionChecker", "RocketMQTransactionChecker\n(checkTransactionState\nasync sampled callback)", **mq_style)
dot.node("KafkaHandler", "KafkaHandler\n(stub \u2014 returns null)", **mq_style)

# ---------- store nodes ----------
store_style = dict(fillcolor=C_STORE, penwidth="1.2", shape="box", style="filled")
dot.node("RocketMQStore", "RocketMQStoreService\n5 logical tables \u00d7 64 physical\nshards (PreciseTableSharding256_64)", **store_style)
dot.node("ToCheckToSend", "MessageToCheckJob / MessageToSendJob\n(idempotent retries, Redis\ndistributed lock, 600s windows)", **store_style)
dot.node("Aggregator", "MessageAggregateScheduledService\n(Template Method: pagination +\naggregation plan)", **store_style)

# ---------- external nodes ----------
ext_style = dict(fillcolor=C_EXTERNAL, penwidth="1.2", shape="cylinder", style="filled")
dot.node("zookeeper", "ZooKeeper\n(ZK session 5s, connect 3s)", **ext_style)
dot.node("rocketmq", "RocketMQ", **ext_style)
dot.node("redis", "Redis\n(ShardedJedisPool \u2014 locks only)", **ext_style)
dot.node("mysql", "MySQL / MyBatis +\nDruid + ShardingJDBC\nResult<T> error codes", **ext_style)

# ---------- edges: client -> rpc ----------
dot.edge("ClientController", "NettyRpcServer", label="[PREPARE] / [COMMIT] / [ROLLBACK]\nResult<T> (msgId deprecated)",
         arrowhead="normal", color="#2563eb", penwidth="1.6",
         constraint=False, style="solid")
dot.edge("ClientController", "RpcHook", label="doBeforeRequest /\ndoAfterResponse", color="#7c3aed",
         arrowhead="normal", style="dashed", constraint=False)
dot.edge("NettyRpcClient", "NettyRpcServer", label="Netty frames\n(length + protocolType\n+ headerLength + body)",
         color="#2563eb", arrowhead="normal", penwidth="1.4",
         constraint=False, style="solid")
dot.edge("ClusterClient", "ClientController", label="invokeSync(timeout, retryTimes, list, arg)\nTemplate Method",
         color="#059669", arrowhead="normal", penwidth="1.3", style="dashed",
         constraint=False)
dot.edge("ClientController", "ServerManager", label="sends heartbeats\n(HeartbeatData: clientId +\nproducer groups, 30s interval)",
         color="#059669", arrowhead="normal", penwidth="1.2", style="dashed",
         constraint=False)
dot.edge("ClusterClient", "NettyRpcClient", label="RPC invocations", color="#2563eb",
         arrowhead="normal", penwidth="1.2", style="dashed", constraint=False)

# ---------- edges: client -> mq (async) ----------
dot.edge("RocketMQMessageSender", "RocketMQHandler", label="RocketMQ send / async\ntransaction-state checks", color="#0891b2",
         arrowhead="open", penwidth="1.4", style="dashed",
         constraint=False)

# ---------- edges: rpc <-> store ----------
dot.edge("NettyRpcServer", "RocketMQStore", label="store persistence\n(synchronous, before MQ send)",
         color="#c2410c", arrowhead="normal", penwidth="1.4",
         constraint=False)
dot.edge("NettyRpcServer", "ToCheckToSend", label="reads / writes\nto-check & to-send", color="#c2410c",
         arrowhead="normal", penwidth="1.2", style="dashed",
         constraint=False)
dot.edge("Aggregator", "RocketMQStore", label="aggregation plan\npowers check/send jobs",
         color="#c2410c", arrowhead="normal", penwidth="1.2",
         style="dashed", constraint=False)
dot.edge("ToCheckToSend", "Aggregator", label="scheduled jobs\n(600s windows)", color="#c2410c",
         arrowhead="normal", penwidth="1.2", style="dashed",
         constraint=False)

# ---------- edges: store <-> external ----------
dot.edge("RocketMQStore", "mysql", label="JDBC / Druid", color="#7c3aed",
         arrowhead="both", penwidth="1.4", constraint=False)
dot.edge("ToCheckToSend", "redis", label="distributed lock", color="#7c3aed",
         arrowhead="both", penwidth="1.2", style="dashed",
         constraint=False)

# ---------- edges: registry <-> external ----------
dot.edge("ZooKeeperRegistry", "zookeeper", label="ZooKeeper", color="#7c3aed",
         arrowhead="normal", penwidth="1.4", constraint=False)
dot.edge("MasterElection", "ZooKeeperRegistry", label="isMaster() gating", color="#8a8a8a",
         arrowhead="normal", penwidth="1.2", style="dashed", constraint=False)

# ---------- edges: registry <-> client ----------
dot.edge("ClientController", "ClientZooKeeperRegistry", label="registry client\n(discover servers, pool)",
         color="#059669", arrowhead="normal", penwidth="1.3", style="dashed",
         constraint=False)

# ---------- edges: mq <-> external ----------
dot.edge("RocketMQHandler", "rocketmq", label="async fire-and-forget", color="#0891b2",
         arrowhead="open", penwidth="1.4", constraint=False)
dot.edge("RocketMQConsumeRecorder", "rocketmq", label="CONSUME_SUCCESS /\nRECONSUME_LATER", color="#0891b2",
         arrowhead="open", penwidth="1.2", style="dashed", constraint=False)
dot.edge("RocketMQTransactionChecker", "rocketmq", label="transaction state\ncallback", color="#0891b2",
         arrowhead="open", penwidth="1.2", style="dashed", constraint=False)
dot.edge("KafkaHandler", "rocketmq", label="(stub)", color="#94a3b8", arrowhead="open",
         penwidth="1.0", style="dashed", constraint=False)

# ---------- cross-layer annotations ----------
dot.node("legend", label="Legend:\n  solid = synchronous RPC / persistence\n  dashed = async / callback / lifecycle\n  open arrow = fire-and-forget MQ",
         shape="note", fillcolor="#ffffff", fontsize="