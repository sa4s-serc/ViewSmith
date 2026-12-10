from graphs import Graph
import io
from graphviz import Source

# Define the graph
G = Graph()

# Define nodes
tarzan_server = G.node('tarzan_server', 'Tarzan Server', shape='box', style='rounded', color='blue', fillcolor='lightblue')
tarzan_rpc = G.node('tarzan_rpc', 'tarzan-rpc (RPC Layer)', shape='box', style='rounded', color='orange', fillcolor='lightyellow')
tarzan_registry = G.node('tarzan_registry', 'tarzan-registry (Discovery)', shape='box', style='rounded', color='purple', fillcolor='lightpink')
tarzan_store = G.node('tarzan_store', 'tarzan-store (Storage)', shape='box', style='rounded', color='green', fillcolor='lightgreen')
producer = G.node('producer', 'Producer Application', shape='box', style='dashed', color='red', fillcolor='salmon')
consumer = G.node('consumer', 'Consumer Application', shape='box', style='dashed', color='red', fillcolor='salmon')
rocket_mq = G.node('rocket_mq', 'RocketMQ Broker', shape='box', style='rounded', color='cyan', fillcolor='lightcyan')
zookeeper = G.node('zookeeper', 'ZooKeeper', shape='box', style='rounded', color='brown', fillcolor='wheat')
redis = G.node('redis', 'Redis Cluster', shape='box', style='rounded', color='pink', fillcolor='lavender')

# Define edges with labels
G.edge(producer, tarzan_rpc, label='PREPARE', style='dashed', dir='back')
G.edge(tarzan_server, tarzan_rpc, label='Process Request', style='solid', dir='back')
G.edge(tarzan_rpc, producer, label='CHECK_TRANSACTION_STATE (RPC)', style='dotted', dir='back')
G.edge(tarzan_rpc, tarzan_store, label='Query Message State')
G.edge(tarzan_store, tarzan_rpc, label='Return State', style='solid', dir='back')
G.edge(tarzan_rpc, rocket_mq, label='SEND COMMIT/ROLLBACK', style='solid', dir='back')
G.edge(rocket_mq, consumer, label='Message Delivery', style='solid', dir='back')
G.edge(producer, consumer, label='Eventual Consistency', style='dotted', dir='back')
G.edge(zookeeper, tarzan_registry, label='Serve Discovery', style='solid', dir='back')
G.edge(redis, tarzan_registry, label='Cluster Coordination', style='solid', dir='back')
G.edge(redis, tarzan_rpc, label='Distributed Locking (SETNX)', style='dashed', dir='back')

# Render the graph
output = io.StringIO()
G.render(format='png', output=output)
graph_image = output.getvalue()

# Save the graph image
with open('tarzan_architecture_view.png', 'wb') as f:
    f.write(graph_image)

print("Architectural view diagram generated successfully as 'tarzan_architecture_view.png'")