from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.database import MySQL as I0
from diagrams.onprem.network import Nginx as I1
from diagrams.onprem.database import InfluxDB as I2
from diagrams.onprem.inmemory import Redis as I3
from diagrams.onprem.network import Internet as I4
from diagrams import Node as I5
from diagrams.onprem.client import User as I6
from diagrams.onprem.ci import GithubActions as I7
from diagrams.onprem.container import Docker as I8
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n9 = I6('User')
    with Cluster('External Services'):
        n5 = I4('CloudFront')
        n6 = I4('CloudWatch')
        n10 = I7('GitHub Actions')
    with Cluster('Edge Layer'):
        n2 = I1('Nginx Reverse\nProxy')
    with Cluster('Application Layer'):
        n7 = I5('Code Sandbox', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I5('Frontend Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Layer'):
        n1 = I0('MySQL Database')
        n3 = I2('InfluxDB')
        n4 = I3('Redis Cache')
    with Cluster('Orchestration Layer'):
        n11 = I8('Docker Compose\nEnvironment')
    n9 >> Edge(label='A1. HTTPS Request') >> n5
    n5 >> Edge(label='A2. Static Assets\nDelivery') >> n8
    n8 >> Edge(label='A3. API Request\nRouting') >> n2
    n2 >> Edge(label='A4. Backend Traffic\nRouting') >> n11
    n8 >> Edge(label='A5. Socket.IO\nCommunication') >> n4
    n8 >> Edge(label='A6. Persistent Data\nCRUD') >> n1
    n8 >> Edge(label='A7. Code Execution\nTrigger') >> n7
    n7 >> Edge(label='A8. Execution Result\nReturn') >> n8
    n7 >> Edge(label='A9. Metrics Export\n(Prometheus)') >> n3
    n3 >> Edge(label='A10. Alerting Data\nPush') >> n6
    n11 >> Edge(label='A11. System Logs') >> n6
    n10 >> Edge(label='B1. CI/CD Deployment\nTrigger') >> n11
