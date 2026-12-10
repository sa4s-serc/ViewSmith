from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Alarm Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Display Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('ESP-32 Server', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Event Queue', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('Potentiometers')
    n6 = I2('User')
    n7 = I1('SD Card')
    n8 = I1('Switch')
    n9 = I0('NTP Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('Non-Volatile\nStorage', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 >> Edge(label='1. sets time') >> n5
    n6 >> Edge(label='2. activates alarm') >> n8
    n5 >> Edge(label='3. sends input') >> n3
    n8 >> Edge(label='4. sends state') >> n3
    n3 >> Edge(label='5. posts event') >> n4
    n4 >> Edge(label='6. receives trigger', decorate="true") >> n1
    n1 >> Edge(label='7. syncs time') >> n9
    n1 >> Edge(label='8. reads config') >> n10
    n1 >> Edge(label='9. requests update') >> n2
    n2 >> Edge(label='10. renders display') >> n6
    n1 >> Edge(label='11. requests ringtone') >> n7
    n7 >> Edge(label='12. reads config') >> n10
    n7 >> Edge(label='13. notifies status') >> n4
    n3 >> Edge(label='14. manages streaming') >> n7
