from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Apigee Edge deployment'):
        n1 = I0('OIDC Mock Provider', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Apigee API\nManagement\nPlatform', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Banking API\nProxies\n(CDS-Products,…', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Dynamic Client\nRegistration\n(mock-adr-client)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Consent Management\n(CDS-ConsentMgmtWithKVM)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External services'):
        n5 = I0('Apigee Analytics', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Apigee Developer\nPortal', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('External Identity\nProvider (e.g.,\nOkta)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data layer'):
        n9 = I0('Data Stores (mock\nbank data, token\ncache)', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Actors'):
        n7 = I1('Data Recipients\n(API Clients)')
    n3 >> Edge(label='reads/writes mock bank\ndata') >> n9
    n3 >> Edge(label='imports OIDC provider') >> n1
    n3 >> Edge(label='validates tokens') >> n10
    n3 >> Edge(label='metrics for admin API') >> n5
    n3 >> Edge(label='portal callbacks') >> n8
    n7 >> Edge(label='calls CDS APIs with\nOAuth2 tokens') >> n3
    n4 >> Edge(label='stores client\nregistrations') >> n9
    n4 >> Edge(label='portal integration') >> n8
    n4 >> Edge(label='hosted as proxy') >> n2
    n4 >> Edge(label='metrics') >> n5
    n4 >> Edge(label='token validation') >> n10
    n6 >> Edge(label='stores consent data') >> n9
    n6 >> Edge(label='hosted as proxy') >> n2
    n1 >> Edge(label='pattern reference') >> n10
    n1 >> Edge(label='token cache') >> n9
