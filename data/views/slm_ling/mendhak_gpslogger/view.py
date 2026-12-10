from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('core'):
        n1 = I0('GPSLoggingService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('GPSMainActivity$Settings', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('PreferenceHelper', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Event Bus', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Location', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n16 = I0('OpenGTS Manager', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n19 = I0('Android', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n20 = I0('Build', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('services'):
        n13 = I0('Email Worker', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n14 = I0('Custom URL Manager', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('clients'):
        n21 = I1('CSVFileLogger')
    with Cluster('external_services'):
        n9 = I0('Dropbox', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('OpenStreetMap', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Google Drive', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('SFTP Server', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n22 = I0('NMEA', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='publishes events') >> n4
    n1 >> Edge(label='reads GPS data', decorate="true") >> n6
    n1 >> Edge(label='uploads map data') >> n10
    n1 >> Edge(label='uploads files', decorate="true") >> n9
    n1 >> Edge(label='uploads files', decorate="true") >> n11
    n1 >> Edge(label='uploads files', decorate="true") >> n12
    n1 >> Edge(label='handles NMEA data') >> n22
    n1 >> Edge(label='build configuration') >> n20
    n2 >> Edge(label='consumes events') >> n4
    n2 >> Edge(label='reads settings') >> n3
    n2 >> Edge(label='reads GPS data', decorate="true") >> n6
    n2 >> Edge(label='platform access') >> n19
    n2 >> Edge(label='build configuration') >> n20
    n2 >> Edge(label='uploads map data') >> n10
    n2 >> Edge(label='uploads files', decorate="true") >> n9
    n2 >> Edge(label='uploads files', decorate="true") >> n11
    n2 >> Edge(label='uploads files', decorate="true") >> n12
    n2 >> Edge(label='writes CSV files') >> n21
    n2 >> Edge(label='triggers location\nacquisition') >> n1
    n3 >> Edge(label='reads GPS data', decorate="true") >> n6
    n3 >> Edge(label='reads upload config') >> n9
    n3 >> Edge(label='reads map config') >> n10
    n3 >> Edge(label='reads upload config') >> n11
    n14 >> Edge(label='reads GPS data', decorate="true") >> n6
