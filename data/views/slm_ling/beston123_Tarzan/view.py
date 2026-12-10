from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('host'):
        n1 = I0('Admin', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I1('Client')
        n3 = I0('Store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('RPC', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I2('User')
        n6 = I0('Registry', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('RocketMQ', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('ZooKeeper', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Cluster', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='1. initiates\ntransaction messages') >> n2
    n2 >> Edge(label='2. sends transaction\nmessages') >> n7
    n7 >> Edge(label='3. persists\ntransaction state') >> n3
    n7 >> Edge(label='4. manages transaction\nstate') >> n11
    n11 >> Edge(label='5. uses registration\nand auto-discovery') >> n6
    n2 >> Edge(label='6. uses registration\nand auto-discovery') >> n6
    n2 >> Edge(label='7. uses service and\nmessage monitoring') >> n1
    n2 >> Edge(label='8. uses remote\ncommunication…') >> n4
    n2 >> Edge(label='9. uses message queue\nsystem') >> n8
    n2 >> Edge(label='10. uses distributed\ncoordination service') >> n10
    n2 >> Edge(label='11. uses data\npersistence store') >> n3
    n1 >> Edge(label='12. monitors services\nand messages') >> n7
    n11 >> Edge(label='13. uses service and\nmessage monitoring') >> n1
    n2 >> Edge(label='14. persists message\ndata') >> n3
    n2 >> Edge(label='15. integrates to\napplication') >> n8
