from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Gateway Layer'):
        n1 = I0('NettyGatewayServer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('ProducerManager', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('ConsumerManager', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Netty Transport\nLayer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('HTTP Callback\nHandler', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Core Library'):
        n9 = I0('Src', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Services'):
        n3 = I0('RocketMQ\nNameserver', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('RocketMQ Broker', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Clients'):
        n5 = I1('Client')
    n5 >> Edge(label='sends HTTP requests to') >> n1
    n1 >> Edge(label='manages network\nconnections for') >> n7
    n1 >> Edge(label='exposes entry point\nfor') >> n2
    n1 >> Edge(label='exposes entry point\nfor') >> n4
    n1 >> Edge(label='handles incoming\ncallbacks for') >> n8
    n7 >> Edge(label='imports for validation') >> n9
    n2 >> Edge(label='imports for logic') >> n9
    n2 >> Edge(label='uses as entry point') >> n1
    n2 >> Edge(label='depends on for\ndiscovery') >> n3
    n2 >> Edge(label='sends messages to') >> n6
    n4 >> Edge(label='uses as entry point') >> n1
    n4 >> Edge(label='depends on for\ndiscovery') >> n3
    n4 >> Edge(label='subscribes to topics\non') >> n6
    n8 >> Edge(label='imports for logic') >> n9
