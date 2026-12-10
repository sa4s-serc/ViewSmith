from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Redis Cache', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('MySQL Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Nginx Gateway', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Adaptive Load\nBalance', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('BookSys', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('RobotChat', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('User')
    n8 = I0('Email_Mass', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('ZooKeeper Registry', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 >> Edge(label='1. Request Init') >> n3
    n3 >> Edge(label='2. Route Request') >> n4
    n4 >> Edge(label='3. Register/Discover') >> n9
    n4 >> Edge(label='4. Session Mgmt') >> n1
    n4 >> Edge(label='5. Metadata Access') >> n2
    n4 >> Edge(label='6. Dispatch RPC') >> n5
    n4 >> Edge(label='7. Dispatch RPC') >> n6
    n5 >> Edge(label='8. Register') >> n9
    n5 >> Edge(label='9. Cache Hit') >> n1
    n5 >> Edge(label='10. Persist Data') >> n2
    n6 >> Edge(label='11. Register') >> n9
    n6 >> Edge(label='12. Cache Hit') >> n1
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDF3E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">server</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E3F4EC" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E8F1FB" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">subsystem</TD></TR><TR><TD WIDTH="28">1. ⟶</TD><TD ALIGN="LEFT">scenario step, in order (A1, B1: separate flows)</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
