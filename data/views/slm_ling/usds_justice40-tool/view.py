from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Score Service'):
        with Cluster('ETL Pipeline'):
            n1 = I0('Data Store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
            with Cluster('Map Visualization'):
                with Cluster('Data Serving'):
                    n6 = I1('Client Application')
                    n7 = I0('Comparison Tool', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
                    n8 = I1('Web Client')
            n11 = I0('ExtractTransformLoad', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        with Cluster('Data Sources'):
            n3 = I0('External Services', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
            n15 = I0('Geolocation', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='A1. ingest data', ltail='cluster_Data Sources', lhead='cluster_ETL Pipeline') >> n1
    n1 >> Edge(label='A2. use', ltail='cluster_ETL Pipeline') >> n3
    n6 >> Edge(label='B1. serve', ltail='cluster_Data Serving') >> n1
    n6 >> Edge(label='B2. use', ltail='cluster_Data Serving') >> n15
    n6 >> Edge(label='B3. use', ltail='cluster_Data Serving') >> n3
    n6 >> Edge(label='C1. import', ltail='cluster_Map Visualization') >> n11
