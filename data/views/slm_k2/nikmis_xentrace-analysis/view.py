from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Event queue\n(in-memory)', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Event dispatch\nchannel', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Xen Hypervisor', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Xen log files', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Reader subsystem'):
        n6 = I0('cpu_wait server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('blk_io_queues\nserver', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Lost records\ntracker', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('xen_dom_time_sharing\nServer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Xen Stats', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='1. produces raw log\ndata') >> n4
    n4 >> Edge(label='2. parsed log data', lhead='cluster_Reader subsystem') >> n6
    n6 >> Edge(label='3. parsed events', decorate="true", ltail='cluster_Reader subsystem') >> n1
    n1 >> Edge(label='4. queued events') >> n2
    n2 >> Edge(label='5. dispatched events') >> n7
    n2 >> Edge(label='6. dispatched events') >> n10
    n2 >> Edge(label='7. dispatched events') >> n6
    n1 >> Edge(label='8. lost/blocked event\nrecords') >> n8
    n7 >> Edge(label='9. time-in-hypervisor\ndata') >> n9
    n7 >> Edge(label='10. imported stats') >> n10
    n10 >> Edge(label='11. imported blk io\nqueues') >> n7
    n7 >> Edge(label='12. imported cpu wait') >> n6
    n6 >> Edge(label='13. time-in-hypervisor\ndata') >> n9
