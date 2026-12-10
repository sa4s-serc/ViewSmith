from diagrams import Diagram, Cluster, Edge, Node
from diagrams.saas.chat import Teams as I0
from diagrams.aws.compute import LambdaFunction as I1
from diagrams.onprem.network import Internet as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Webex Teams Client')
    n2 = I1('AWS Lambda\nFunction')
    n3 = I2('icanhazdadjoke.com')
    n1 >> Edge(label='1. triggers via Webex\nAPI') >> n2
    n2 >> Edge(label='2. requests joke\ncontent') >> n3
    n3 >> Edge(label='3. returns joke data') >> n2
    n2 >> Edge(label='4. posts response via\nWebex API') >> n1
