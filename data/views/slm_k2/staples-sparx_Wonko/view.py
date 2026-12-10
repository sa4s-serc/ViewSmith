from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Prometheus', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('wonko-client')
    n3 = I0('wonko-alerts topic', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('PagerDuty', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I2('Staples SparX\nservices')
    n6 = I0('Central Kafka\ncluster', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Consumer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Producer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Alert subsystem', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('Zookeeper', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I2('krikkit')
    n12 = I0('clj-http.client', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='A1. uses') >> n2
    n2 >> Edge(label='A2. sends metrics to') >> n8
    n8 >> Edge(label='A3. publishes metrics\nto') >> n6
    n7 >> Edge(label='B1. sends topics') >> n6
    n7 >> Edge(label='B2. consumes') >> n3
    n7 >> Edge(label='B3. consumes') >> n3
    n7 >> Edge(label='B4. depends on\n(coordination)') >> n10
    n7 >> Edge(label='B5. sends alerts to') >> n9
    n9 >> Edge(label='B6. sends pager-duty\nalerts to') >> n4
    n3 >> Edge(label='B7. carries alert\nevents for') >> n4
    n7 >> Edge(label='B8. creates metric\nobjects for') >> n1
    n1 >> Edge(label='B9. exposes endpoints\nvia') >> n12
    n12 >> Edge(label='B10. exposes\nper-service endpoints…') >> n1
    n8 >> Edge(label='C1. uses as producer\nlibrary') >> n11
