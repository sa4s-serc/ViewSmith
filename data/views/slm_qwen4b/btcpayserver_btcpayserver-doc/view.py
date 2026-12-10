from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Users')
    n2 = I1('GitHub Actions\nPipeline', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('YouTube', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('BTCPay Server\nFoundation', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('External\nDocumentation\nRepos', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('BTCPay Docs Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('Deployment\nResource', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I2('Browser Client')
    n10 >> Edge(label='accesses static site') >> n7
    n2 >> Edge(label='fetches content') >> n6
    n2 >> Edge(label='embeds videos') >> n3
    n1 >> Edge(label='triggers build via API') >> n2
    n7 >> Edge(label='references in footer') >> n5
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28">🖥</TD><TD ALIGN="LEFT">client</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">deployment resource, server</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
