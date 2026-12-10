from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('OSAL (Operating\nSystem Abstraction\nLayer)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Data Storage', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('PSP (Platform\nSupport Package)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('File Manager', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Sample App', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('cFS Ground System', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('CI Build/Test\nEnvironment\n(GitHub Actions)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Build Tools\n(tools/)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('ES (Event Service)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('FSW (Flight\nSoftware)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('MSG (Message\nService)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n13 = I0('TIME (Time\nService)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n14 = I0('cFE (Command and\nTelemetry\nExecutive)', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n14 >> Edge(label='uses OSAL services') >> n1
    n14 >> Edge(label='uses PSP services') >> n4
    n1 >> Edge(label='uses PSP platform\nsupport') >> n4
    n7 >> Edge(label='sends commands,\nreceives telemetry') >> n14
    n8 >> Edge(label='builds and tests with') >> n9
