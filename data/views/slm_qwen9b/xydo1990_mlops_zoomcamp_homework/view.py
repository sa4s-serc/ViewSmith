from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.network import Nginx as I1
from diagrams.onprem.monitoring import Prometheus as I2
from diagrams.onprem.monitoring import Grafana as I3
from diagrams.onprem.database import MongoDB as I4
from diagrams.aws.storage import S3 as I5
from diagrams.aws.compute import Batch as I6
from diagrams.onprem.database import PostgreSQL as I7
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Infrastructure Layer'):
        n2 = I1('NGINX Gateway')
        n7 = I4('MongoDB')
        n8 = I5('AWS S3')
        n12 = I7('PostgreSQL')
    with Cluster('Orchestration & Logic Layer'):
        n10 = I0('Business Logic\nLayer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Prefect\nOrchestrator', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('Domain Logic Layer', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Prediction Services'):
        n1 = I0('Streaming\nPrediction Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I6('Batch Prediction\nService')
    with Cluster('Observability Stack'):
        n3 = I0('Monitoring Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I2('Prometheus')
        n6 = I3('Grafana')
    n8 >> Edge(label='1. Data Ingestion') >> n13
    n13 >> Edge(label='2. Model Execution') >> n1
    n13 >> Edge(label='3. Model Execution') >> n9
    n1 >> Edge(label='4. Request Routing') >> n2
    n2 >> Edge(label='5. Orchestration\nControl') >> n10
    n10 >> Edge(label='6. Workflow Trigger') >> n11
    n11 >> Edge(label='7. Job Dispatch') >> n9
    n1 >> Edge(label='8. State Storage') >> n7
    n9 >> Edge(label='9. Artifact Logging') >> n12
    n1 >> Edge(label='10. Metrics Export', decorate="true") >> n5
    n9 >> Edge(label='11. Metrics Export') >> n5
    n11 >> Edge(label='12. Job Metrics') >> n5
    n5 >> Edge(label='13. Data Visualization') >> n6
    n6 >> Edge(label='14. Alerting/Feedback') >> n3
    n3 >> Edge(label='15. Drift Signals') >> n10
