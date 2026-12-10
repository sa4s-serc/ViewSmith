from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('External Service', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Auth Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('React Frontend')
    n4 = I0('Account Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Athlete\nAvailability\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('DynamoDB Database', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('View Test Results\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Schedule Athlete\nTest Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Kubernetes Cluster', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I2('Actor')
    n3 >> Edge(label='A1. API calls') >> n1
    n3 >> Edge(label='A2. imports') >> n4
    n3 >> Edge(label='A3. imports') >> n2
    n3 >> Edge(label='A4. uses') >> n6
    n3 >> Edge(label='A5. uses') >> n9
    n4 >> Edge(label='A6. uses') >> n1
    n4 >> Edge(label='A7. uses') >> n6
    n4 >> Edge(label='A8. uses') >> n9
    n5 >> Edge(label='B1. uses') >> n1
    n5 >> Edge(label='B2. imports') >> n8
    n5 >> Edge(label='B3. uses') >> n6
    n5 >> Edge(label='B4. imports') >> n2
    n8 >> Edge(label='B5. uses') >> n1
    n8 >> Edge(label='B6. uses') >> n6
    n7 >> Edge(label='C1. uses') >> n1
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28">🖥</TD><TD ALIGN="LEFT">client</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDF3E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database (cylinder)</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">deployment resource</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E3F4EC" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">service</TD></TR><TR><TD WIDTH="28">1. ⟶</TD><TD ALIGN="LEFT">scenario step, in order (A1, B1: separate flows)</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
