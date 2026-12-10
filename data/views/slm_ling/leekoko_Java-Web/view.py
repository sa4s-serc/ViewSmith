from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('External System\n(ZooKeeper)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Message Broker', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('User')
    n5 = I2('Client')
    n6 = I0('Message Queue', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('External Service', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='A1. sends request') >> n3
    n3 >> Edge(label='A2. routes messages') >> n6
    n3 >> Edge(label='A3. uses for\ncoordination') >> n1
    n3 >> Edge(label='A4. stores and\nretrieves data') >> n2
    n7 >> Edge(label='B1. uses for routing') >> n6
    n7 >> Edge(label='B2. uses for\ncoordination') >> n1
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28">🖥</TD><TD ALIGN="LEFT">client</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDF3E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDE7E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">queue</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E3F4EC" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E8F1FB" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">subsystem</TD></TR><TR><TD WIDTH="28">1. ⟶</TD><TD ALIGN="LEFT">scenario step, in order (A1, B1: separate flows)</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
