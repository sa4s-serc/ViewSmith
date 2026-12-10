from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Display Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Network Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Clock Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Storage Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Sound Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('ESP-32 Main', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('NTP Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('SD card', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('User')
    n10 = I0('Potentiometers\nSubsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('alarm_event_queue', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('screen_status_queue', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n13 = I0('pool.ntp.org', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 >> Edge(label='A1. sets alarm time\nvia potentiometers,…') >> n10
    n10 >> Edge(label='A2. alarm time set') >> n3
    n3 >> Edge(label='A3. publishes alarm\nevents') >> n11
    n11 >> Edge(label='A4. receives alarm\nevents') >> n1
    n3 >> Edge(label='A5. publishes status') >> n12
    n12 >> Edge(label='A6. receives status') >> n1
    n2 >> Edge(label='B1. NTP time sync') >> n13
    n2 >> Edge(label='B2. time\nsynchronization') >> n7
    n4 >> Edge(label='C1. reads config.json\nand ringings') >> n8
    n3 >> Edge(label='D1. alarm rings') >> n5
    n5 >> Edge(label='D2. plays ringing') >> n8
    n1 >> Edge(label='E1. imports') >> n3
    n2 >> Edge(label='F1. imports') >> n1
    n2 >> Edge(label='F2. imports') >> n3
    n2 >> Edge(label='F3. imports') >> n10
    n2 >> Edge(label='F4. imports') >> n5
    n2 >> Edge(label='F5. imports') >> n4
    n1 >> Edge(label='F6. imports') >> n2
    n1 >> Edge(label='F7. imports', decorate="true") >> n4
    n10 >> Edge(label='F8. imports') >> n3
