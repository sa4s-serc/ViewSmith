from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('control_flow'):
        n1 = I0('Kubernetes\nDeployment', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('CRD Schema\nValidation', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Metacontroller', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Feature Flags', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Gateway Operator\nService', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Fabric Gateway CRD', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Skipper Router', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Admission\nController', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Test Application', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('StackSet', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('Rate Limiting', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('Authentication', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n14 = I0('Authorization', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n15 = I0('Service\nWhitelisting', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n16 = I0('Plaintext Request\nRejection', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. manages') >> n5
    n5 >> Edge(label='A2. exposes endpoints\nfor') >> n3
    n3 >> Edge(label='A3. derives list of\ningress resources to') >> n6
    n4 >> Edge(label='B1. controls TLS,\nkeystore, and other') >> n5
    n2 >> Edge(label='C1. validates ingress\nresources against') >> n5
    n8 >> Edge(label='D1. handles validation\nand admission control') >> n5
    n6 >> Edge(label='E1. defines the custom\nresource for') >> n8
    n7 >> Edge(label='F1. routes HTTP\nrequests to backend…') >> n5
    n9 >> Edge(label='G1. deployment stack\nfor testing the') >> n5
    n10 >> Edge(label='H1. generates\nversion-specific host…') >> n5
    n12 >> Edge(label='I1. uses') >> n4
    n12 >> Edge(label='I2. uses') >> n5
    n12 >> Edge(label='I3. uses', decorate="true") >> n6
    n12 >> Edge(label='I4. uses') >> n9
    n12 >> Edge(label='I5. uses') >> n10
    n12 >> Edge(label='I6. uses') >> n13
    n12 >> Edge(label='I7. uses') >> n14
    n12 >> Edge(label='I8. uses') >> n15
    n12 >> Edge(label='I9. uses') >> n16
    n13 >> Edge(label='I10. handles\nauthentication for') >> n12
    n14 >> Edge(label='I11. handles\nauthorization for') >> n12
    n15 >> Edge(label='I12. allows\nwhitelisting of…') >> n12
    n16 >> Edge(label='I13. rejects plaintext\nrequests on') >> n12
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node('<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR><TR><TD WIDTH="28" BGCOLOR="#F7F7F7" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">external service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E6F4F8" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">server</TD></TR><TR><TD WIDTH="28" BGCOLOR="#E3F4EC" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">service</TD></TR><TR><TD WIDTH="28" BGCOLOR="#F1F1E6" BORDER="1" STYLE="rounded"> </TD><TD ALIGN="LEFT">technology</TD></TR><TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR><TR><TD WIDTH="28">1. ⟶</TD><TD ALIGN="LEFT">scenario step, in order (A1, B1: separate flows)</TD></TR></TABLE>>', shape="plaintext", fixedsize="false", fontsize="11")
