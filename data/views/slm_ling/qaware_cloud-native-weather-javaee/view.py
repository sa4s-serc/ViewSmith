from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Kubernetes Base'):
        n4 = I0('k8s/overlays/dev/kustomization.yaml', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('k8s/base/microservice-deployment.yaml', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('k8s/overlays/dev/database-deployment.yaml', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Microprofile Configuration'):
        n1 = I0('Weather Entity', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('OpenWeatherMap', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        with Cluster('WeatherServiceUseCases'):
            n2 = I0('Payara Micro\nWeather Repository', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='uses') >> n4
    n1 >> Edge(label='uses') >> n6
    n1 >> Edge(label='uses') >> n9
    n2 >> Edge(label='uses') >> n4
    n2 >> Edge(label='uses') >> n6
    n2 >> Edge(label='uses') >> n9
    n1 >> Edge(label='uses', lhead='cluster_Kubernetes Base') >> n4
