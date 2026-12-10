from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n6 = I1('Linux Kernel', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('host'):
        n1 = I0('Traced Application')
        n2 = I1('Event Aggregator', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I2('traceleft CLI')
        n4 = I1('Output (file /\nproto wire)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('eBPF Kernel\nSubsystem', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I1('Local File Output', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I1('perf map', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. executes syscalls\n(target of tracing)') >> n5
    n5 >> Edge(label='A2. uses (eBPF,\nkprobes, perf ring…') >> n6
    n5 >> Edge(label='A3. generates events\nvia…') >> n8
    n3 >> Edge(label='B1. imports') >> n5
    n3 >> Edge(label='B2. reads events from') >> n8
    n3 >> Edge(label='B3. imports') >> n2
    n2 >> Edge(label='B4. writes aggregated\nevents to') >> n4
    n2 >> Edge(label='B5. writes aggregated\nevents to') >> n7
    n3 >> Edge(label='B6. uses') >> n4
    n3 >> Edge(label='B7. uses') >> n7
