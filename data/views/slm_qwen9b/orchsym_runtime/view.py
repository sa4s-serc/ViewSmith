from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n3 = I0('MySQL Database', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Cloud Connectivity Bundle'):
        n4 = I0('Azure Blob Storage', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Elasticsearch\nCluster', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Azure Event Hubs', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Google Cloud\nPub/Sub', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Orchestration Layer'):
        with Cluster('Orchsym Runtime Core'):
            n1 = I0('Orchsym Toolkit', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('ZooKeeper Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Hadoop Ecosystem', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='metadata storage', ltail='cluster_Orchsym Runtime Core') >> n3
    n1 >> Edge(label='binary assets', ltail='cluster_Orchsym Runtime Core') >> n4
    n1 >> Edge(label='event ingestion', ltail='cluster_Orchsym Runtime Core') >> n10
    n1 >> Edge(label='event ingestion', ltail='cluster_Orchsym Runtime Core') >> n9
    n4 >> Edge(label='config management', ltail='cluster_Cloud Connectivity Bundle') >> n3
    n7 >> Edge(label='coordination import', lhead='cluster_Cloud Connectivity Bundle') >> n4
    n7 >> Edge(label='coordination logging') >> n6
    n7 >> Edge(label='coordination state') >> n4
    n7 >> Edge(label='coordination events') >> n9
    n8 >> Edge(label='big data ingestion') >> n9
    n1 >> Edge(label='admin config') >> n3
