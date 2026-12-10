from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Console server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('PostgreSQL', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Engine server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('NFS file share', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('Scantron API\nclient')
    n6 = I0('Redis job queue', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('nmap / masscan', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I2('Users')
    n9 = I0('Email (Postfix)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='stores scan targets,\nresults, sites, and') >> n2
    n1 >> Edge(label='dispatches scan tasks\nto engines') >> n6
    n1 >> Edge(label='REST API: engines pull\njobs and report') >> n3
    n3 >> Edge(label='executes scans') >> n7
    n3 >> Edge(label='reads scan targets,\nwrites results') >> n4
    n5 >> Edge(label='REST API calls for\nsites, scans') >> n1
    n5 >> Edge(label='direct database access') >> n2
    n5 >> Edge(label='queue interaction') >> n6
    n5 >> Edge(label='reads and writes scan\nfiles') >> n4
    n5 >> Edge(label='invokes scanning tools') >> n7
    n5 >> Edge(label='receives scan alerts\nand diffs') >> n9
    n8 >> Edge(label='schedules scans, views\nresults') >> n1
    n1 >> Edge(label='sends scan alerts and\nnmap diffs') >> n9
