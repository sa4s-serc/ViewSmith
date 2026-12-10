from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n7 = I0('Reader Subsystem', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Analyses Subsystem'):
        n3 = I0('CPU Utilization\nAnalyzer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('CPU Scheduling\nLatency Analyzer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Time in Hypervisor\nAnalyzer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Xen Stats Analyzer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Disk I/O Analyzer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('Lost Records\nHandler', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Infrastructure'):
        n1 = I0('Queue State\nManager', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Event Channel', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Xen Hypervisor', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Trace Log File', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 >> Edge(label='A1. provides raw trace\ndata') >> n7
    n7 >> Edge(label='A2. pushes parsed\nevents') >> n2
    n2 >> Edge(label='A3. delivers events to\nhandlers', lhead='cluster_Analyses Subsystem') >> n3
    n6 >> Edge(label='B1. delegates CPU\nmetrics') >> n3
    n6 >> Edge(label='B2. delegates latency\nmetrics') >> n4
    n6 >> Edge(label='B3. delegates I/O time\nmetrics') >> n5
    n6 >> Edge(label='B4. delegates block\nqueue metrics') >> n8
    n6 >> Edge(label='B5. handles lost event\nrecords') >> n12
    n6 >> Edge(label='B6. synchronizes queue\nstates') >> n1
    n1 >> Edge(label='B7. triggers loss\nhandling on state…') >> n12
    n9 >> Edge(label='C1. external source of\ntrace events') >> n6
