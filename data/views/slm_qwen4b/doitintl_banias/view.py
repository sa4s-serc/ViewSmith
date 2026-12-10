from diagrams import Diagram, Cluster, Edge, Node
from diagrams.gcp.analytics import Dataflow as I0
from diagrams.gcp.analytics import PubSub as I1
from diagrams.onprem.client import Client as I2
from diagrams.gcp.analytics import BigQuery as I3
from diagrams import Node as I4
from diagrams.onprem.monitoring import Prometheus as I5
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client Layer'):
        n3 = I2('Web Apps')
        n4 = I2('Mobile Apps')
    with Cluster('Ingestion Service'):
        n6 = I4('banias-frontend', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Event Broker'):
        n2 = I1('Google Pub/Sub')
    with Cluster('Processing Cluster'):
        n1 = I0('Dataflow Cluster')
    with Cluster('Data Storage'):
        n5 = I3('BigQuery')
    with Cluster('Observability'):
        n7 = I5('Prometheus')
    n3 >> Edge(label='sends events') >> n6
    n4 >> Edge(label='sends events') >> n6
    n6 >> Edge(label='publishes events') >> n2
    n6 >> Edge(label='monitors metrics') >> n7
    n2 >> Edge(label='streams events') >> n1
    n1 >> Edge(label='aggregates data') >> n5
    n6 >> Edge(label='queries data') >> n5
