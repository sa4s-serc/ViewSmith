import io
from graphviz import Digraph

# Define the graph
d = Digraph(comment='Tarzan Distributed Transaction System - Reliable Event Flow')

# Set global attributes for layout and styling
d.attr(rankdir='TB', compound='TRUE')
d.attr(node_shape='box', style='rounded,filled')

# Define Colors based on metadata roles
# RPC Layer: Orange
# Registry Layer: Purple
# Server Layer: Blue
# Store Layer: Green
# External Technologies: Cyan/Gray
# ZOOKEEPER: Brown
# REDIS: Pink

# --- Nodes ---

# 1. Client Layer (Producers)
producer = d.node('producer', 'Producer Application', 
                  color='black', fillcolor='lightyellow', style='dashed', fontname='Arial')

# 2. RPC Layer (Tarzan-rpc)
rpc_layer = d.node('rpc_layer', 'Tarzan RPC Layer', 
                   color='orange', fillcolor='lightyellow', shape='box')

# 3. Registry Layer (Tarzan-registry)
registry_layer = d.node('registry_layer', 'Tarzan Registry Layer', 
                        color='purple', fillcolor='lightpink', shape='box')

# 4. App Server (Tarzan-server)
app_server = d.node('app_server', 'Tarzan Application Server', 
                    color='blue', fillcolor='lightblue', shape='box')

# 5. Storage Layer (Tarzan-store)
store_layer = d.node('store_layer', 'Tarzan Storage Layer', 
                     color='green', fillcolor='lightgreen', shape='box')

# 6. Message Broker (RocketMQ)
rocket_mq = d.node('rocket_mq', 'RocketMQ Broker', 
                   color='cyan', fillcolor='lightcyan', shape='box')

# 7. Coordination Services
zookeeper = d.node('zookeeper', 'ZooKeeper', 
                   color='brown', fillcolor='wheat', shape='box')
redis = d.node('redis', 'Redis Cluster', 
               color='pink', fillcolor='lavender', shape='box')

# --- Edges & Relationships ---

# High-level Flow: Producer -> RPC
d.edge(producer, rpc_layer, label='PREPARE', style='dashed', dir='back', fontname='Arial')
d.edge(rpc_layer, app_server, label='Process Request', style='solid', dir='back', fontname='Arial')
d.edge(app_server, rocket_mq, label='Message Queue', style='solid', dir='back', fontname='Arial')

# Background Job Flow: RPC -> Registry -> Server
d.edge(rpc_layer, registry_layer, label='Service Discovery (ZK)', style='dotted', dir='back', fontname='Arial')
d.edge(registry_layer, app_server, label='Weighted Selection', style='solid', dir='back', fontname='Arial')

# Consumer Flow: RocketMQ -> Consumer
consumer = d.node('consumer', 'Consumer Application', 
                  color='black', fillcolor='lightyellow', shape='box', style='dashed')
d.edge(rocket_mq, consumer, label='Message Delivery', style='solid', dir='back', fontname='Arial')

# Internal Logic Flow (State Machine)
# RPC <-> Store (State checks)
d.edge(rpc_layer, store_layer, label='Query Message State', style='dotted', dir='back', fontname='Arial')
d.edge(store_layer, rpc_layer, label='Return State', style='solid', dir='back', fontname='Arial')

# Final Resolution: RPC <-> MQ (Commit/Rollback)
d.edge(rpc_layer, rocket_mq, label='COMMIT/ROLLBACK (Final)', style='solid', dir='back', fontname='Arial')

# Coordination Services Dependencies
d.edge(app_server, redis, label='Distributed Locking (SETNX)', style='dashed', dir='back', fontname='Arial', label_fontsize='10')
d.edge(app_server, zookeeper, label='Master Election / Discovery', style='solid', dir='back', fontname='Arial', label_fontsize='10')

# Sub-system internal detail (Optional, to show structure)
# We can add subgraphs to group layers visually
# But for clarity in a single file, we rely on positioning.

# Render the graph
# Using StringIO to capture the output, though graphviz usually renders directly or to a file
# Since the constraint asks for executable code that generates the diagram, we will use graphviz's render capability.
output = io.StringIO()
d.render('tarzan_arch_view', format='png', encoding='utf-8', cleanup=True)

print("Architectural view diagram generated successfully as 'tarzan_arch_view.png'")