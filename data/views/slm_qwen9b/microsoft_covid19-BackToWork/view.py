from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client Layer'):
        n6 = I1('Microsoft Teams')
        n7 = I1('Web Chat')
        n8 = I2('User')
    with Cluster('Orchestration Layer'):
        n2 = I0('Microsoft\nHealthcare Bot', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Processing Layer'):
        n1 = I0('Azure Functions', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Layer'):
        n3 = I0('Azure SQL Database', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Azure API for FHIR', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Services'):
        n4 = I0('SendGrid / Twilio', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Power BI', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Azure Active\nDirectory', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 >> Edge(label='1. initiates\ninteraction') >> n6
    n8 >> Edge(label='2. initiates\ninteraction') >> n7
    n6 >> Edge(label='3. sends user input') >> n2
    n7 >> Edge(label='4. sends user input') >> n2
    n2 >> Edge(label='5. triggers business\nlogic') >> n1
    n1 >> Edge(label='6. authenticates user') >> n10
    n1 >> Edge(label='7. persists health\nrecords') >> n3
    n1 >> Edge(label='8. persists health\nrecords') >> n9
    n1 >> Edge(label='9. sends notifications') >> n4
    n3 >> Edge(label='10. provides analytics\ndata') >> n5
    n9 >> Edge(label='11. provides analytics\ndata') >> n5
