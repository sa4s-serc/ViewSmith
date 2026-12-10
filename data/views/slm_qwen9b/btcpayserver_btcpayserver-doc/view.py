from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Electrum')
    n2 = I1('BTCPay Server\nInstance', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I2('Users')
    n4 = I1('Bitcoin Core', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('NBXplorer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('LND', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('WooCommerce', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('NGINX', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('Lightning Network', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I1('Tor', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I1('Shopify', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I1('Docker', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='depends on') >> n4
    n2 >> Edge(label='depends on') >> n5
    n2 >> Edge(label='depends on') >> n6
    n2 >> Edge(label='packaged by') >> n12
    n2 >> Edge(label='behind') >> n8
    n2 >> Edge(label='routed through') >> n10
    n7 >> Edge(label='integrates with') >> n2
    n11 >> Edge(label='integrates with') >> n2
    n6 >> Edge(label='connects to') >> n9
    n1 >> Edge(label='interacts with') >> n2
    n3 >> Edge(label='uses', decorate="true") >> n2
    n3 >> Edge(label='uses', decorate="true") >> n1
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28">🖥</TD><TD ALIGN="LEFT">client</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FDF3E1" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">server</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E3F4EC" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F1F1E6" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">technology</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
