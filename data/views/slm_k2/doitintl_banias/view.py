from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams.onprem.network import Apache as I1
from diagrams.k8s.network import Ingress as I2
from diagrams.gcp.analytics import PubSub as I3
from diagrams.gcp.analytics import BigQuery as I4
from diagrams.generic.database import SQL as I5
from diagrams.onprem.monitoring import Prometheus as I6
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('banias-frontend'):
        n2 = I0('Producers (web\napps, mobile app,\nbackend servers)')
        n4 = I2('banias-ingress')
        n8 = I6('Prometheus')
    with Cluster('event_pipeline'):
        n3 = I1('Apache Beam /\nGoogle Cloud\nDataflow')
        n5 = I3('Google Pub/Sub')
        n6 = I4('BigQuery')
        n7 = I5('Google Cloud\nStorage')
    n2 >> Edge(label='publishes events', ltail='cluster_banias-frontend') >> n5
    n2 >> Edge(label='uses schemas', ltail='cluster_banias-frontend') >> n7
    n2 >> Edge(label='uses', ltail='cluster_banias-frontend') >> n6
    n5 >> Edge(label='streams events from') >> n3
    n3 >> Edge(label='streams events into') >> n6
    n3 >> Edge(label='uses schemas') >> n7
