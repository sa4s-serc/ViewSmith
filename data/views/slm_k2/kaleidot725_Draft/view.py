from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('MVI ViewModel subsystem'):
        n1 = I0('ViewModels', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Presentation Layer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Business Logic\nLayer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Data Access Layer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('AppDatabase', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('UI subsystem'):
        n5 = I0('Compose UI', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Actor'):
        n7 = I1('User')
    n7 >> Edge(label='1. creates/deletes\nnotebooks & memos') >> n5
    n5 >> Edge(label='2. renders / observes\nstate') >> n1
    n1 >> Edge(label='3. navigation & UI\ncomposition') >> n2
    n2 >> Edge(label='4. navigation/screens\ncall use cases') >> n3
    n2 >> Edge(label='5. direct DB access\n(navigation state)') >> n6
    n1 >> Edge(label='6. use cases') >> n3
    n3 >> Edge(label='7. use cases call\nrepositories') >> n4
    n4 >> Edge(label='8. Room queries') >> n6
