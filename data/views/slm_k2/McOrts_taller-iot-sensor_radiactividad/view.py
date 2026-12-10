from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('WiFi network (GMC\nLAN)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('HiveMQ public MQTT\nbroker', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('End user /\noperator')
    with Cluster('sensor_device'):
        n4 = I0('WEMOS D1 Mini Pro\n(ESP8266EX)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Geiger counter\nhardware', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('processing'):
        n6 = I0('Node-RED flow', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('secondary_logging'):
        n8 = I2('Arduino UNO +\nRadiation Logger\nPC software')
    n7 >> Edge(label='A1. reads Geiger\npulses via pin 14 (D5)') >> n4
    n4 >> Edge(label='A2.\npublishes/subscribes…') >> n1
    n1 >> Edge(label='A3. TCP/IP\nconnectivity to MQTT…') >> n2
    n2 >> Edge(label='A4. subscribes to MQTT\ntopic /home/meteo/rad') >> n6
    n6 >> Edge(label='A5. publishes\nprocessed radiation…') >> n3
    n8 >> Edge(label='B1. secondary logging\nsubsystem publishes to') >> n2
