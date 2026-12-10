from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('PlugIt framework'):
        n1 = I0('PlugIt Proxy (API\nGateway)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('PlugIt Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Service Data Store\n(SQLite)', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Proxy Data Store\n(PostgreSQL)', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External platform'):
        n4 = I0('EBU.io Platform', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Email\nNotifications', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Actors'):
        n3 = I1('Users')
    n2 >> Edge(label='integrates with EBU\nservices') >> n4
    n2 >> Edge(label='uses proxy state') >> n7
    n2 >> Edge(label='stores service data\n(e.g., votes)') >> n6
    n2 >> Edge(label='uses email\nnotifications') >> n5
    n2 >> Edge(label='implements PlugIt\nprotocol client') >> n1
    n1 >> Edge(label='integrates EBU\nservices') >> n4
    n1 >> Edge(label='provides email\nnotifications') >> n5
    n1 >> Edge(label='uses service data\nstore') >> n6
    n1 >> Edge(label='stores proxy state') >> n7
    n3 >> Edge(label='interacts with unified\nUI') >> n1
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database (cylinder)</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service, service</TD></TR><TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
