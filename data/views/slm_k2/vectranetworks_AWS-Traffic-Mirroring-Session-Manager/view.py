from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('AWS EC2 API', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('session_mirror_tap', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('session_mirror_config_vpc', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('ENI (Elastic\nNetwork Interface)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Vectra Cognito\nDetect', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('NLB', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('User')
    n8 = I0('ec2-metadata', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('Auto Enrollment\nMode', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('Traffic Mirroring\nFilters', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('Vectra\nSensor/Brain', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n13 = I1('Operator')
    n7 >> Edge(label='1. runs CLI to tag\nVPCs') >> n3
    n7 >> Edge(label='2. runs CLI to\ncreate/remove sessions') >> n2
    n3 >> Edge(label='3. sets enrollment\nmode (default Auto)') >> n10
    n3 >> Edge(label='4. tags VPC with NLB\nmirror target') >> n6
    n2 >> Edge(label='5. queries instances,\nENIs, VPCs, tags') >> n1
    n2 >> Edge(label='6. discovers Nitro\ninstances') >> n8
    n2 >> Edge(label='7. creates/removes\nsessions on each ENI') >> n4
    n2 >> Edge(label='8. uses NLB as mirror\ntarget') >> n6
    n2 >> Edge(label='9. creates filters\n(copy all traffic…') >> n11
    n2 >> Edge(label='10. creates filters\nfor Vectra') >> n5
    n2 >> Edge(label='11. blacklists\ninstances') >> n12
    n4 >> Edge(label='12. session target') >> n6
    n4 >> Edge(label='13. manages ENI') >> n1
    n4 >> Edge(label='14. reads instance\nmetadata') >> n8
    n6 >> Edge(label='15. manages NLB') >> n1
    n6 >> Edge(label='16. reads instance\nmetadata') >> n8
    n6 >> Edge(label='17. NLB attached to\nENI') >> n4
    n6 >> Edge(label='18. sends mirrored\ntraffic to Vectra') >> n5
