from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('host'):
        n1 = I0('Event Channel', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Reader', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('DataStore', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I1('EventProducer')
        n5 = I1('EventConsumer')
        n6 = I0('ExternalService', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Analyses', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('CpuList', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('CpuTimes', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('BackRequestQueue', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('LogSource', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('LostRecords', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('FrontRQueue', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('subsystem'):
        n14 = I0('BlkIoQueues', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n15 = I0('Xen Stats', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 >> Edge(label='1. raw log data') >> n2
    n2 >> Edge(label='2. parsed C-style data\nstructures') >> n4
    n4 >> Edge(label='3. events') >> n5
    n5 >> Edge(label='4. events') >> n7
    n7 >> Edge(label='5. events') >> n8
    n8 >> Edge(label='6. metrics') >> n5
    n8 >> Edge(label='7. metrics') >> n14
    n8 >> Edge(label='8. metrics') >> n15
    n14 >> Edge(label='9. analysis results') >> n5
    n15 >> Edge(label='10. analysis results') >> n5
    n14 >> Edge(label='11. disk I/O data') >> n9
    n15 >> Edge(label='12. Xen event stats') >> n9
    n8 >> Edge(label='13. CPU time data') >> n9
    n8 >> Edge(label='14. metrics') >> n6
    n14 >> Edge(label='15. disk I/O data') >> n6
    n15 >> Edge(label='16. Xen event stats') >> n6
    n8 >> Edge(label='17. CPU utilization\ndata') >> n3
    n14 >> Edge(label='18. disk I/O analysis\nresults') >> n3
    n15 >> Edge(label='19. Xen event stats') >> n3
    n8 >> Edge(label='20. lost record data') >> n12
    n8 >> Edge(label='21. CPU time data') >> n10
    n14 >> Edge(label='22. disk I/O queue\ndata') >> n13
    n5 >> Edge(label='23. events') >> n1
