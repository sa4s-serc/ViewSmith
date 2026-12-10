from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('session_mirror_tap', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('VPCConfig', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Blacklist', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Whitelist', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('NlbFactory', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Vectra Cognito\nDetect', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Spile', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('AWS Credentials\nProvider', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('Config Tools', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n13 = I0('Instance Discovery', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n13 >> Edge(label='A1. discovers eligible\ninstances and ENIs') >> n1
    n1 >> Edge(label='A2. manages session\nstate and…') >> n8
    n1 >> Edge(label='A3. uses VPC-level\nconfiguration') >> n3
    n1 >> Edge(label='A4. creates Network\nLoad Balancers for…') >> n6
    n1 >> Edge(label='A5. creates Traffic\nMirroring Filters for') >> n7
    n1 >> Edge(label='A6. uses AWS\nauthentication for…') >> n11
    n8 >> Edge(label='A7. imports session\nmirror tap') >> n1
    n8 >> Edge(label='A8. imports VPCConfig') >> n3
    n6 >> Edge(label='A9. imports session\nmirror tap') >> n1
    n6 >> Edge(label='A10. uses AWS\nCredentials Provider') >> n11
    n3 >> Edge(label='A11. uses AWS\nCredentials Provider') >> n11
    n8 >> Edge(label='A12. uses AWS\nCredentials Provider') >> n11
    n12 >> Edge(label='B1. interactive tools\nfor VPC, blacklist,') >> n1
    n12 >> Edge(label='B2. interactive tools\nfor VPC, blacklist,') >> n4
    n12 >> Edge(label='B3. interactive tools\nfor VPC, blacklist,') >> n5
