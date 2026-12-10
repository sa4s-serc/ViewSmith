from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Kafka cluster'):
        n1 = I0('Kafka Connect\nserver', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('ZooKeeper server', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Kafka broker(s)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Schema Registry', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('KSQL server', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Kafka REST API\nendpoint', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data sinks'):
        n7 = I0('OCI Object Storage', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Oracle Autonomous\nData Warehouse\n(ADW)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Management plane'):
        n9 = I0('Confluent Control\nCenter', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I1('Users\n(developers/operators)')
    with Cluster('OCI platform'):
        n2 = I0('OCI Virtual Cloud\nNetwork (VCN)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('OCI Compartment', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('OCI Console', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 >> Edge(label='REST API on port 8083') >> n1
    n11 >> Edge(label='topic creation via\nkafka-topics --zookee') >> n3
    n11 >> Edge(label='publish/consume to\ntopics via public IPs') >> n4
    n11 >> Edge(label='schema resolution') >> n5
    n11 >> Edge(label='sink for Kafka Connect\nObject Storage') >> n7
    n11 >> Edge(label='sink for Kafka Connect\nJDBC Sink') >> n8
    n11 >> Edge(label='enterprise web console') >> n9
    n11 >> Edge(label='network hosting all\ncompute instances') >> n2
    n11 >> Edge(label='security trust\nboundary / isolation') >> n12
    n11 >> Edge(label='view deployed IaaS\ninstances') >> n13
    n10 >> Edge(label='produce/consume\nmessages via REST API') >> n11
    n10 >> Edge(label='SSH into broker to\ncreate topics') >> n4
    n10 >> Edge(label='view cluster in OCI\nConsole') >> n13
    n1 >> Edge(label='Connect workers\ncoordinate via…') >> n3
    n1 >> Edge(label='Object Storage sink\nconnector') >> n7
    n1 >> Edge(label='JDBC sink connector') >> n8
    n3 >> Edge(label='broker cluster\ncoordination') >> n4
    n4 >> Edge(label='Avro schema resolution') >> n5
    n6 >> Edge(label='consume/produce\nstreaming SQL') >> n4
    n9 >> Edge(label='manage topics and\nclusters') >> n4
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28">👤</TD><TD ALIGN="LEFT">actor</TD></TR><TR><TD WIDTH="28" BGCOLOR="#FFFFFF" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">database, deployment resource, external service, server, service</TD></TR><TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR><TR><TD WIDTH="28">⟶</TD><TD ALIGN="LEFT">relation</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
