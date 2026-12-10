from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.database import MySQL as I0
from diagrams.onprem.container import Docker as I1
from diagrams.onprem.client import Client as I2
from diagrams.onprem.inmemory import Redis as I3
from diagrams.onprem.database import InfluxDB as I4
from diagrams.onprem.network import Internet as I5
from diagrams import Node as I6
from diagrams.onprem.network import Nginx as I7
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n2 = I1('Sandbox (Docker\ncontainers)')
    n3 = I2('Bunny Code\nFrontend')
    n7 = I6('Bunny Code Backend\n(Node.js/Express)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('databases'):
        n1 = I0('MySQL Database')
        n4 = I3('Redis Cache')
        n5 = I4('InfluxDB\nTime-Series\nDatabase')
    with Cluster('cloud'):
        n6 = I5('S3 Object Storage')
    with Cluster('deployment'):
        n8 = I7('nginx Reverse\nProxy')
    n3 >> Edge(label='1. API calls') >> n7
    n7 >> Edge(label='2. persist data') >> n1
    n7 >> Edge(label='3. cache\nbattle/workspace data') >> n4
    n7 >> Edge(label='4. store\nfiles/archives', decorate="true") >> n6
    n7 >> Edge(label='5. write execution\nmetrics') >> n5
    n7 >> Edge(label='6. orchestrate code\nexecution') >> n2
    n2 >> Edge(label='7. read/write project\ndata') >> n1
    n2 >> Edge(label='8. cache data') >> n4
    n2 >> Edge(label='9. write memory\nmetrics') >> n5
    n2 >> Edge(label='10. store coding\narchives') >> n6
    n2 >> Edge(label='11. receive code via\nscp') >> n8
    n3 >> Edge(label='12. direct DB access') >> n1
