from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Console Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('PostgreSQL\nDatabase', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Scan Engine', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Redis Queue', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('NFS Share', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Postfix Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('User')
    n8 = I0('Nmap/Masscan', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Ansible', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 >> Edge(label='schedules scans, views\nresults') >> n1
    n1 >> Edge(label='stores targets,\nresults, config') >> n2
    n1 >> Edge(label='manages job queue') >> n4
    n4 >> Edge(label='distributes scan tasks') >> n3
    n1 >> Edge(label='stores/exchanges\ntarget files and scan') >> n5
    n3 >> Edge(label='retrieves\ntargets/results') >> n5
    n3 >> Edge(label='executes network\nscanning') >> n8
    n3 >> Edge(label='reports status via\nREST API') >> n1
    n1 >> Edge(label='triggers email alerts\nfor diffs') >> n6
    n9 >> Edge(label='provisions and\nconfigures') >> n1
    n9 >> Edge(label='provisions and\nconfigures') >> n3
    n9 >> Edge(label='provisions and\nconfigures') >> n6
    n9 >> Edge(label='provisions and\nconfigures') >> n4
    n9 >> Edge(label='provisions and\nconfigures') >> n5
