from diagrams import Diagram, Cluster, Edge, Node
from diagrams.saas.chat import Teams as I0
from diagrams.onprem.network import Internet as I1
from diagrams.aws.compute import Lambda as I2
from diagrams.aws.management import Chatbot as I3
from diagrams import Node as I4
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('User (Webex Teams\nclient)')
    n2 = I1('icanhazdadjoke.com')
    n3 = I2('AWS Lambda')
    n4 = I3('Chatbot Lambda\nfunction')
    n5 = I4('getJoke method', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I4('Chatbot101', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. sends message in\nWebex Teams room') >> n4
    n4 >> Edge(label='A2. calls getJoke to\nfetch a joke') >> n5
    n5 >> Edge(label='A3. calls\nicanhazdadjoke.com AP…') >> n2
    n6 >> Edge(label='B1. main function is\nserverless entry point') >> n4
