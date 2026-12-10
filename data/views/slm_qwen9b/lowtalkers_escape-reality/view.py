from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams.programming.framework import React as I1
from diagrams.onprem.compute import Server as I2
from diagrams.onprem.database import MariaDB as I3
from diagrams.onprem.inmemory import Redis as I4
from diagrams.aws.storage import S3 as I5
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('User')
    n2 = I1('React Client')
    n3 = I2('Express Server')
    n4 = I3('MariaDB')
    n5 = I4('Redis')
    n6 = I5('AWS S3')
    n1 >> Edge(label='1. initiates') >> n2
    n2 >> Edge(label='2. caches sessions') >> n5
    n2 >> Edge(label='3. stores media') >> n6
    n2 >> Edge(label='4. API calls') >> n3
    n3 >> Edge(label='5. persistence') >> n4
