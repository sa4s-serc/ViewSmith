import io
from diagrams import Cloud
from diagrams.aws.general import Client
from diagrams.aws.network import ELB
from diagrams.aws.compute import EC2
from diagrams.onprem.queue import RocketMQ
from diagrams.onprem.database import MySQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import Zookeeper

# Define the graph
d = Cloud(comment='Tarzan Distributed Transaction System - Reliable Event Flow', cloud_shape='cloud', cloud_color='#f0f0f0')

# Set global attributes for layout and styling
d.attr(rankdir='TB', direction='LR')

# Define Colors based on metadata roles
# Client: White
# RPC Layer (Tarzan-rpc): Orange
# Registry Layer (Tarzan-registry): Purple
# App Server (Tarzan-server): Blue
# Store Layer (Tarzan-store): Green
# MQ Broker: Cyan
# Coordination Services: Brown/Gray

# --- Nodes ---

# 1. Client Layer (Producers)
producer = d.node('producer', 'Producer App', 
                  cloud_shape='cloud', cloud_color='#ffffff', style='filled', fillcolor='#e6e6fa', fontname='Arial')

# 2. RPC Layer (Tarzan-rpc)
rpc_layer = d.node('rpc_layer', 'Tarzan RPC Layer (Netty)', 
                   shape='cube', color='orange', fillcolor='orange', style='filled', fontname='Arial')

# 3. Registry Layer (Tarzan-registry)
registry_layer = d.node('registry_layer', 'Tarzan Registry (ZooKeeper)', 
                        shape='cube', color='purple', fillcolor='purple', style='filled', fontname='Arial')

# 4. App Server (Tarzan-server)
app_server = d.node('app_server', 'Tarzan Application Server', 
                    shape='cube', color='blue', fillcolor='blue', style='filled', fontname='Arial')

# 5. Storage Layer (Tarzan-store)
store_layer = d.node('store_layer', 'Tarzan Store (ShardingSphere)', 
                     shape='cube', color='green', fillcolor='green', style='filled', fontname='Arial')

# 6. Message Broker (RocketMQ)
rocket_mq = d.node('rocket_mq', 'RocketMQ Broker', 
                   shape='cube', color='cyan', fillcolor='cyan', style='filled', fontname='Arial')

# 7. Coordination Services
zookeeper = d.node('zookeeper', 'ZooKeeper', 
                   shape='circle', color='brown', fillcolor='wheat', style='filled', fontname='Arial')
redis = d.node('redis', 'Redis Cluster', 
               shape='cube', color='pink', fillcolor='lavender', style='filled', fontname='Arial')

# --- Edges & Relationships ---

# High-level Flow: Producer -> RPC
d.edge(producer, rpc_layer, label='PREPARE Msg', style='dashed', dir='LR', fontname='Arial', fontsize=12)
d.edge(rpc_layer, app_server, label='Process Request', style='solid', dir='LR', fontname='Arial', fontsize=12)

# Background Job Flow: RPC -> Registry -> Server (via ZooKeeper)
d.edge(rpc_layer, registry_layer, label='Service Discovery', style='dotted', dir='LR', fontname='Arial', fontsize=12)
d.edge(registry_layer, app_server, label='Weighted Selection', style='solid', dir='LR', fontname='Arial', fontsize=12)

# Consumer Flow: RocketMQ -> Consumer
consumer = d.node('consumer', 'Consumer App', 
                  cloud_shape='cloud', cloud_color='#ffffff', style='filled', fillcolor='#e6e6fa', fontname='Arial')
d.edge(rocket_mq, consumer, label='Message Delivery', style='solid', dir='LR', fontname='Arial', fontsize=12)

# Internal Logic Flow (State Machine)
# RPC <-> Store (State checks)
d.edge(rpc_layer, store_layer, label='Query State (Async)', style='dotted', dir='LR', fontname='Arial', fontsize=12)
d.edge(store_layer, rpc_layer, label='Return State', style='solid', dir='LR', fontname='Arial', fontsize=12)

# Final Resolution: RPC <-> MQ (Commit/Rollback)
d.edge(rpc_layer, rocket_mq, label='COMMIT/ROLLBACK', style='solid', dir='LR', fontname='Arial', fontsize=12)

# Coordination Services Dependencies
d.edge(app_server, redis, label='Distributed Locking (SETNX)', style='dashed', dir='LR', fontname='Arial', fontsize=12)
d.edge(app_server, zookeeper, label='Master Election / Discovery', style='solid', dir='LR', fontname='Arial', fontsize=12)

# Sub-system internal detail (Optional, to show structure)
# We can add subgraphs to group layers visually
# But for clarity in a single file, we rely on positioning.

# Render the graph
output = io.StringIO()
d.render('tarzan_arch_view', format='png', encoding='utf-8', cleanup=True)

print("Architectural view diagram generated successfully as 'tarzan_arch_view.png'")