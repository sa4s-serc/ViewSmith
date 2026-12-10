from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Microservice: User Management'):
        with Cluster('PlugIt Service'):
            n2 = I0('Message Broker', shape='cds', style='rounded,filled', fillcolor='#FFFFFF', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
            n3 = I0('External Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
            n4 = I0('Data Store', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
            n6 = I0('Simple Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 >> Edge(label='uses') >> n4
    n6 >> Edge(label='uses') >> n3
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database (cylinder)</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service, service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">queue (queue shape)</TD></TR><TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
