from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n2 = I0('Downloaded Files\nVolume\n(/downfolder)', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('User / Browser\nClient')
    n5 = I0('Download Queue\n(dl_q)', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('NAS Docker Container (web queue server)'):
        n1 = I0('Download Worker\n(download_manager\n/ dl_worker)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Web server (bottle\n+\nbottle-websocket)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Scheduler (daily\nyt-dlp update)', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External'):
        n4 = I0('yt-dlp (external\nservice)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='A1. submits download\nrequest via web UI /…') >> n7
    n3 >> Edge(label='A2. accepts Terms of\nUse; receives…') >> n7
    n7 >> Edge(label='A3. enqueues download\njob') >> n5
    n1 >> Edge(label='B1. dequeues job') >> n5
    n1 >> Edge(label='B2. builds and\nexecutes yt-dlp…') >> n4
    n1 >> Edge(label='B3. saves downloaded\nfiles') >> n2
    n1 >> Edge(label='B4. records job\nhistory / status') >> n7
    n8 >> Edge(label='C1. runs daily\nautomated update') >> n4
    n8 >> Edge(label='C2. uses Bottle web\nserver for scheduling') >> n7
