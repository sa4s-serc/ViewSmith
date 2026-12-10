from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('training'):
        n3 = I0('MLflow tracking\nserver', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Kaggle dataset', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I1('User (data\nscientist)')
        n10 = I0('Training pipeline\n(train_model.py)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('PostgreSQL', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('S3 bucket', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('deployment'):
        n2 = I0('Batch prediction\nservice', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Streaming\nprediction service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('MongoDB', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Prefect\norchestrator', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('monitoring'):
        n1 = I0('Evidently\nmonitoring service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Prometheus', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Grafana', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 >> Edge(label='A1. selects best\nmodel, registers as…') >> n3
    n10 >> Edge(label='B1. loads training\ndata') >> n8
    n10 >> Edge(label='B2. logs runs,\nregisters best model') >> n3
    n10 >> Edge(label='B3. stores artifacts') >> n13
    n3 >> Edge(label='B4. tracking store') >> n12
    n3 >> Edge(label='B5. artifact storage') >> n13
    n11 >> Edge(label='C1. runs batch\nprediction flow') >> n2
    n2 >> Edge(label='C2. loads data') >> n8
    n2 >> Edge(label='C3. writes predictions') >> n5
    n4 >> Edge(label='D1. loads learner from\nregistry') >> n3
    n4 >> Edge(label='D2. scores incoming\nimages') >> n8
    n4 >> Edge(label='D3. writes predictions') >> n5
    n1 >> Edge(label='E1. reads prediction\nresults') >> n5
    n1 >> Edge(label='E2. depends on\nregistry') >> n3
    n1 >> Edge(label='E3. metrics collection') >> n6
    n1 >> Edge(label='E4. dashboard\nvisualization') >> n7
    n7 >> Edge(label='E5. depends on metrics') >> n6
