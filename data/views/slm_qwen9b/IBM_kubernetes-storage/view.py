from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('IBM Cloud File\nStorage', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('Guestbook\nApplication')
    n3 = I0('Kubernetes Cluster', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Worker Node', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Namespace', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Secret', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Persistent Volume\nClaim (PVC)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('CloudantDB Service', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Model Layer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('FlexVolume Driver', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('S3FS Plugin', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I1('MongoDB')
    n2 >> Edge(label='A1. api call') >> n3
    n3 >> Edge(label='A2. data flow') >> n4
    n4 >> Edge(label='A3. data flow') >> n12
    n9 >> Edge(label='B1. api call') >> n7
    n9 >> Edge(label='B2. api call') >> n6
    n9 >> Edge(label='B3. api call') >> n10
    n9 >> Edge(label='B4. api call') >> n11
    n10 >> Edge(label='B5. api call') >> n1
    n11 >> Edge(label='B6. api call') >> n8
    n5 >> Edge(label='C1. data flow') >> n3
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">🖥</TD><TD ALIGN="LEFT">client</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">deployment resource, server</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E8F1FB" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">subsystem</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F1F1E6" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">technology</TD></TR><TR><TD WIDTH="28">1. ⟶</TD><TD ALIGN="LEFT">scenario step, in order (A1, B1: separate flows)</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
