from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n14 = I0('Swagger UI')
    with Cluster('Kubernetes Cluster'):
        n1 = I0('arc-client')
        n2 = I1('Arclytics API\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I1('nginx', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I1('SimCCT Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I1('dask-worker', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I1('mongodb', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I1('redis', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I1('elasticsearch', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I1('kibana', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I1('apm-server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I1('Fluentd', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n15 = I1('kubernetes', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n16 = I1('gce-ingress', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n17 = I1('Users Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='routes traffic') >> n3
    n1 >> Edge(label='orchestration\ndependency', decorate="true") >> n15
    n1 >> Edge(label='caching') >> n9
    n1 >> Edge(label='data access') >> n8
    n1 >> Edge(label='logging/search') >> n10
    n1 >> Edge(label='core simulation logic') >> n4
    n1 >> Edge(label='observability\ndependency') >> n13
    n14 >> Edge(label='API gateway') >> n3
    n14 >> Edge(label='entry point') >> n16
    n14 >> Edge(label='data access') >> n8
    n14 >> Edge(label='caching') >> n9
    n17 >> Edge(label='imports logic') >> n2
    n17 >> Edge(label='imports logic') >> n4
    n17 >> Edge(label='user data') >> n8
    n17 >> Edge(label='session/cache', decorate="true") >> n9
    n17 >> Edge(label='deployment') >> n15
    n4 >> Edge(label='simulation data') >> n8
    n4 >> Edge(label='task queue/cache') >> n9
    n4 >> Edge(label='internal routing') >> n3
    n4 >> Edge(label='orchestration') >> n15
    n4 >> Edge(label='entry point') >> n16
    n2 >> Edge(label='app data') >> n8
    n7 >> Edge(label='imports tasks') >> n2
