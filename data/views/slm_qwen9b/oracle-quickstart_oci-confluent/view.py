from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Infrastructure Layer'):
        n6 = I0('Virtual Cloud\nNetwork (VCN)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Terraform Modules', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Confluent Subnet', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('Oracle Cloud\nInfrastructure', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Core Messaging Cluster'):
        n1 = I0('Kafka Broker\nCluster', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('ZooKeeper Cluster', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Integration & Management'):
        n9 = I0('Confluent Control\nCenter', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('Kafka Connect', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Services'):
        n4 = I0('OCI Object Storage', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Oracle Autonomous\nData Warehouse', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 >> Edge(label='provisions') >> n13
    n10 >> Edge(label='depends on') >> n6
    n10 >> Edge(label='uses') >> n11
    n11 >> Edge(label='contained in') >> n6
    n1 >> Edge(label='deployed in') >> n11
    n1 >> Edge(label='uses') >> n4
    n2 >> Edge(label='deployed in') >> n11
    n2 >> Edge(label='uses') >> n4
    n12 >> Edge(label='integrates with') >> n4
    n12 >> Edge(label='integrates with') >> n5
    n9 >> Edge(label='deployed in') >> n11
    n9 >> Edge(label='uses') >> n4
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">deployment resource, external service, package, service</TD></TR><TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
