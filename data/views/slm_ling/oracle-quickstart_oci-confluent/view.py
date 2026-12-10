from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('OCI Infrastructure'):
        n1 = I0('OCI Virtual Cloud\nNetwork', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('OCI Provider', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Internet Gateway', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Security List', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Route Table', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Compartment', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Confluent Services'):
        n2 = I0('Confluent Broker', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Kafka Connect', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('KSQL', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Confluent Control\nCenter', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Kafka REST API', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('Oracle Object\nStorage', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n14 = I0('Secret Store', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n15 = I0('confluent_schema_registry', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='depends on', decorate="true") >> n4
    n1 >> Edge(label='depends on', decorate="true") >> n7
    n7 >> Edge(label='depends on', decorate="true") >> n4
    n1 >> Edge(label='depends on', decorate="true") >> n6
    n1 >> Edge(label='provides network\ninfrastructure for') >> n2
    n1 >> Edge(label='provides network\ninfrastructure for') >> n5
    n1 >> Edge(label='provides network\ninfrastructure for') >> n8
    n1 >> Edge(label='provides network\ninfrastructure for') >> n9
    n1 >> Edge(label='provides network\ninfrastructure for') >> n10
    n1 >> Edge(label='provides network\ninfrastructure for') >> n12
    n1 >> Edge(label='provides network\ninfrastructure for') >> n14
    n1 >> Edge(label='provides network\ninfrastructure for') >> n15
    n3 >> Edge(label='manages; manages OCI\ninfrastructure and…') >> n1
    n1 >> Edge(label='organizes resources\nwithin') >> n11
    n3 >> Edge(label='manages OCI\ninfrastructure and…') >> n11
    n4 >> Edge(label='provides internet\nconnectivity for the V') >> n1
    n7 >> Edge(label='defines routing paths\nfor network') >> n1
    n6 >> Edge(label='controls traffic\nto/from instances') >> n1
    n5 >> Edge(label='managed on OCI compute\ninstances') >> n3
    n8 >> Edge(label='managed on OCI compute\ninstances') >> n3
    n9 >> Edge(label='managed on OCI compute\ninstances') >> n3
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">deployment resource, external service, server, technology</TD></TR><TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
