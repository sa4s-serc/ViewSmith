from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('React Client')
    n2 = I1('MariaDB', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I2('User')
    n4 = I1('Node.js Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('Redis', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('A-Frame / ThreeJS', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('Image Storage\nService', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='1. Initiates session /\nUploads photo') >> n1
    n1 >> Edge(label='2. Authenticates /\nSubmits upload request') >> n4
    n4 >> Edge(label='3. Validates user /\nStores metadata') >> n2
    n1 >> Edge(label='4. Uploads 360-degree\nfile') >> n7
    n4 >> Edge(label='5. Manages session /\nCaches status') >> n5
    n1 >> Edge(label='6. Renders VR\nenvironment') >> n6
    n1 >> Edge(label='7. Fetches comments /\nPhoto metadata') >> n2
    n1 >> Edge(label='8. Retrieves processed\nimage data') >> n7
    n1 >> Edge(label='9. Fetches cached\nsession data') >> n5
