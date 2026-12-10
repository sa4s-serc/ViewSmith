from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.compute import Server as I1
from diagrams.onprem.container import Docker as I2
from diagrams.onprem.database import PostgreSQL as I3
from diagrams.onprem.database import MongoDB as I4
from diagrams.onprem.network import Internet as I5
from diagrams.onprem.monitoring import Prometheus as I6
from diagrams.onprem.network import Nginx as I7
from diagrams.onprem.monitoring import Grafana as I8
from diagrams.onprem.mlops import Mlflow as I9
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('data_layer'):
        n7 = I5('kaggle_api')
        n13 = I0('data_ingestion', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('model_layer'):
        n2 = I1('prediction_service_stream/app.py')
        n3 = I0('prediction_service_batch', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I9('mlflow_tracking')
        n14 = I0('model_training', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n15 = I9('mlflow_registry')
    with Cluster('orchestration_layer'):
        n10 = I0('prefect_orchestrator', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('deployment_layer'):
        n4 = I2('docker_containers')
        n9 = I7('nginx')
    with Cluster('observability_layer'):
        n1 = I0('evidently_service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I6('prometheus')
        n11 = I8('grafana')
    with Cluster('storage_layer'):
        n5 = I3('postgresql')
        n6 = I4('mongodb')
        n16 = I5('s3_bucket')
    n13 >> Edge(label='A1. downloads dataset') >> n7
    n14 >> Edge(label='B1. tracks experiments') >> n12
    n14 >> Edge(label='B2. registers models') >> n15
    n10 >> Edge(label='C1. orchestrates\ntraining') >> n14
    n10 >> Edge(label='C2. orchestrates batch') >> n3
    n9 >> Edge(label='D1. reverse proxy') >> n2
    n9 >> Edge(label='D2. reverse proxy') >> n3
    n9 >> Edge(label='D3. routes to\ncontainers') >> n4
    n9 >> Edge(label='D4. connects to DB') >> n5
    n9 >> Edge(label='D5. connects to DB') >> n6
    n9 >> Edge(label='D6. connects to\nmetrics') >> n8
    n9 >> Edge(label='D7. connects to viz') >> n11
    n9 >> Edge(label='D8. connects to\ntracking') >> n12
    n9 >> Edge(label='D9. connects to\nregistry') >> n15
    n9 >> Edge(label='D10. connects to\nartifacts') >> n16
    n1 >> Edge(label='E1. reads metrics') >> n8
    n1 >> Edge(label='E2. visualizes') >> n11
    n1 >> Edge(label='E3. monitors streaming') >> n2
    n1 >> Edge(label='E4. monitors batch') >> n3
    n3 >> Edge(label='E5. tracks batch') >> n12
    n3 >> Edge(label='E6. registers batch') >> n15
    n3 >> Edge(label='E7. stores metadata') >> n6
    n13 >> Edge(label='F1. downloads data') >> n7
    n14 >> Edge(label='G1. tracks experiments') >> n12
