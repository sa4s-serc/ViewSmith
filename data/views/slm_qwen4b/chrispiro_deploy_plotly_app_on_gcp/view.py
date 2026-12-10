from diagrams import Diagram, Cluster, Edge, Node
from diagrams.gcp.compute import AppEngine as I0
from diagrams.generic.database import SQL as I1
from diagrams.gcp.analytics import BigQuery as I2
from diagrams.gcp.network import VPC as I3
from diagrams.onprem.client import User as I4
from diagrams.onprem.network import Internet as I5
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('GCP App Engine')
    n2 = I1('Cloud Storage')
    n3 = I2('BigQuery')
    n4 = I3('GCP VPC')
    n5 = I4('User')
    n6 = I5('Vertex AI\nWorkbench')
    n5 >> Edge(label='A1. Access Web\nInterface') >> n1
    n1 >> Edge(label='A2. Query Dataset Part\n1') >> n3
    n1 >> Edge(label='A3. Download Dataset\nPart 2') >> n2
    n6 >> Edge(label='B1. Deploy Application') >> n1
    n4 >> Edge(label='C1. Network\nInfrastructure') >> n1
