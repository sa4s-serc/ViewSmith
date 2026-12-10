from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n2 = I1('Client (React SPA)')
    with Cluster('Edge / Ingress'):
        n6 = I0('API Gateway\n(nginx)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('GKE Ingress (API\nGateway)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Application Services'):
        n1 = I0('Arclytics Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('SimCCT Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Celery Worker', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Stores'):
        n5 = I0('MongoDB', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Redis', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Elasticsearch', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Observability'):
        n9 = I0('Swagger-UI', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Kibana', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('APM Server\n(Elastic APM)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('Fluentd', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='HTTP API requests') >> n6
    n2 >> Edge(label='HTTPS traffic', decorate="true") >> n13
    n2 >> Edge(label='User data', decorate="true") >> n5
    n2 >> Edge(label='Cache') >> n7
    n2 >> Edge(label='Search') >> n8
    n2 >> Edge(label='API docs') >> n9
    n2 >> Edge(label='Background task calls') >> n4
    n3 >> Edge(label='HTTP API requests') >> n6
    n3 >> Edge(label='HTTPS traffic', decorate="true") >> n13
    n3 >> Edge(label='User data', decorate="true") >> n5
    n3 >> Edge(label='Cache / task queue', decorate="true") >> n7
    n3 >> Edge(label='Shared functionality') >> n1
    n1 >> Edge(label='HTTP API requests') >> n6
    n1 >> Edge(label='HTTPS traffic', decorate="true") >> n13
    n1 >> Edge(label='User data', decorate="true") >> n5
    n1 >> Edge(label='Cache') >> n7
    n1 >> Edge(label='Search index') >> n8
    n1 >> Edge(label='Log shipping') >> n12
    n11 >> Edge(label='APM instrumentation', decorate="true") >> n3
    n10 >> Edge(label='Log access') >> n6
