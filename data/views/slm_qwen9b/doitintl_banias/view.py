from diagrams import Diagram, Cluster, Edge, Node
from diagrams.gcp.analytics import BigQuery as I0
from diagrams.k8s.network import Ingress as I1
from diagrams.gcp.analytics import PubSub as I2
from diagrams import Node as I3
from diagrams.onprem.monitoring import Prometheus as I4
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Google Cloud Dataflow'):
        n2 = I0('BigQuery')
        n4 = I2('Google Pub/Sub')
    n3 = I1('banias-ingress')
    with Cluster('GKE cluster'):
        n5 = I3('banias-frontend', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I4('Prometheus')
    n3 >> Edge(label='uses') >> n5
    n3 >> Edge(label='uses', lhead='cluster_Google Cloud Dataflow') >> n2
    n5 >> Edge(label='sends to') >> n4
    n5 >> Edge(label='uses') >> n2
    n5 >> Edge(label='uses') >> n7
