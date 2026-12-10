from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Relayer Layer (Orchestration)'):
        n8 = I0('Packet Routing', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Relayer Algorithms', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Application Layer (Services)'):
        n3 = I0('NFT Transfer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('TIBC/APP', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Relayer Layer (Logic)'):
        n12 = I0('Chain Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Client Subsystems'):
        n2 = I0('Tendermint Client', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('BSC Client', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Ethereum Client', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Core Infrastructure'):
        n1 = I0('Client Semantics', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Host Environments', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 >> Edge(label='depends on', ltail='cluster_Relayer Layer (Orchestration)') >> n2
    n8 >> Edge(label='depends on', ltail='cluster_Relayer Layer (Orchestration)') >> n5
    n8 >> Edge(label='depends on', ltail='cluster_Relayer Layer (Orchestration)') >> n6
    n8 >> Edge(label='depends on', ltail='cluster_Relayer Layer (Orchestration)') >> n4
    n12 >> Edge(label='executes', ltail='cluster_Relayer Layer (Logic)') >> n9
    n12 >> Edge(label='directs', ltail='cluster_Relayer Layer (Logic)') >> n8
    n2 >> Edge(label='implements') >> n1
    n5 >> Edge(label='implements') >> n1
    n6 >> Edge(label='implements') >> n1
    n3 >> Edge(label='encodes') >> n7
    n3 >> Edge(label='verifies', decorate="true") >> n1
    n7 >> Edge(label='routes') >> n8
    n7 >> Edge(label='interacts') >> n12
