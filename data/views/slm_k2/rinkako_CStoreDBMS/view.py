from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('DBInterface'):
        n8 = I0('DBController', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('CStoreEngine'):
        n1 = I0('DBCompiler', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('DBEngine', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('FileManager', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('DBBridge', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('DBConnectionPool', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('TableManager', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('DBAllocator', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('DBLock', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Cstoreengine', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='uses engine services') >> n11
    n1 >> Edge(label='uses engine services') >> n2
    n1 >> Edge(label='uses connection pool') >> n6
    n1 >> Edge(label='uses file I/O') >> n3
    n6 >> Edge(label='uses engine services') >> n11
    n8 >> Edge(label='submits transactions\nto pool') >> n6
    n11 >> Edge(label='uses compiler for\ntransactions') >> n1
    n11 >> Edge(label='uses engine services') >> n2
    n11 >> Edge(label='uses bridge for thread\nexecution') >> n5
    n11 >> Edge(label='uses connection pool') >> n6
    n11 >> Edge(label='uses file I/O,\nexternal sort, RLE;…') >> n3
    n5 >> Edge(label='uses engine for\nexecution') >> n11
    n2 >> Edge(label='uses core engine layer') >> n11
    n2 >> Edge(label='uses file I/O') >> n3
    n11 >> Edge(label='uses engine layer') >> n7
    n11 >> Edge(label='uses engine layer') >> n9
    n11 >> Edge(label='uses engine layer') >> n10
