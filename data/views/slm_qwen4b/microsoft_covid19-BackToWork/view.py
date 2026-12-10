from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Cloud Infrastructure'):
        n2 = I0('Azure SQL Database', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Azure API for FHIR', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Application Services'):
        n3 = I0('Healthcare Bot', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('User Interface'):
        n5 = I1('Actor')
        n6 = I2('Client: Web Chat')
    n5 >> Edge(label='1. Initiates session') >> n6
    n6 >> Edge(label='2. Sends user intent') >> n3
    n3 >> Edge(label='3. Fetches health data') >> n4
    n3 >> Edge(label='4. Persists leave\nrequests') >> n2
    n3 >> Edge(label='5. Triggers business\nlogic') >> n2
    n2 >> Edge(label='6. Data\ninteroperability') >> n4
    n2 >> Edge(label='7. Data persistence') >> n4
    n2 >> Edge(label='8. Data retrieval') >> n4
