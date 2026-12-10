from diagrams import Diagram, Cluster, Edge, Node
from diagrams.saas.chat import Teams as I0
from diagrams.onprem.client import User as I1
from diagrams.aws.compute import Lambda as I2
from diagrams.onprem.network import Internet as I3
from diagrams.aws.mobile import APIGateway as I4
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Webex Teams')
    n2 = I1('User')
    n3 = I2('AWS Lambda')
    n4 = I3('icanhazdadjoke')
    n5 = I4('API Gateway')
    n2 >> Edge(label='1. Sends message') >> n1
    n1 >> Edge(label='2. Triggers webhook') >> n5
    n5 >> Edge(label='3. Invokes function') >> n3
    n3 >> Edge(label='4. Fetches joke') >> n4
    n3 >> Edge(label='5. Posts response') >> n1
