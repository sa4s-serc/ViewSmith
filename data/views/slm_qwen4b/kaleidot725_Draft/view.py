from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Presentation Layer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Layer'):
        n5 = I0('NotebookRepository', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('MemoRepository', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Domain Layer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('AppDatabase', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('User')
    with Cluster('EmoMemo Subsystem'):
        n7 = I0('EmoMemo', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('MainViewModel', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 >> Edge(label='A1. Triggers Intent') >> n7
    n7 >> Edge(label='A2. Dispatches Intent') >> n8
    n8 >> Edge(label='A3. Processes Intent /\nEmits State') >> n3
    n3 >> Edge(label='A4. Executes Business\nLogic', lhead='cluster_Data Layer') >> n5
    n3 >> Edge(label='A5. Defines Models', lhead='cluster_Data Layer') >> n5
    n5 >> Edge(label='B1. Persists Data') >> n4
    n6 >> Edge(label='C1. Persists Data') >> n4
    n5 >> Edge(label='D1. Direct Persistence', ltail='cluster_Data Layer') >> n4
    n1 >> Edge(label='E1. Imports Models') >> n3
