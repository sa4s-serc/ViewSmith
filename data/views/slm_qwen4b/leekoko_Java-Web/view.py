from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('User Client')
    n2 = I1('Data Store (MySQL)', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('Cache Store\n(Redis/Memcached)', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('Nginx', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('Application Server\n(Servlet\nContainer)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('RPC Broker (Dubbo)', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('Authentication\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('Adaptive Load\nBalancer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('Application Server\nCluster', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. Initiates HTTP\nRequest') >> n4
    n8 >> Edge(label='B1. Distributes\nTraffic') >> n4
    n8 >> Edge(label='B2. Manages Service\nDiscovery') >> n9
    n4 >> Edge(label='B3. Forwards Requests') >> n9
    n9 >> Edge(label='B4. Invokes Business\nLogic') >> n5
    n9 >> Edge(label='B5. Handles Sessions') >> n3
    n9 >> Edge(label='B6. Persists Data') >> n2
    n9 >> Edge(label='B7. Inter-Service Call') >> n6
    n5 >> Edge(label='B8. Validates\nCredentials') >> n7
    n8 >> Edge(label='B9. Facilitates\nService Comm') >> n6
    n8 >> Edge(label='B10. Caches\nConfig/Data') >> n3
    n8 >> Edge(label='B11. Service Discovery') >> n5
    n8 >> Edge(label='B12. Queries Data') >> n2
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDF3E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDE7E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">queue</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">server</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E3F4EC" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E8F1FB" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">subsystem</TD></TR><TR><TD WIDTH="28">1. ⟶</TD><TD ALIGN="LEFT">scenario step, in order (A1, B1: separate flows)</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
