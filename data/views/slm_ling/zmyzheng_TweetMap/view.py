from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.analytics import Flink as I0
from diagrams import Node as I1
from diagrams.elastic.elasticsearch import ElasticSearch as I2
from diagrams.onprem.queue import Kafka as I3
from diagrams.saas.social import Twitter as I4
from diagrams.onprem.client import Client as I5
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('flink-processor')
    n2 = I1('rest-api-server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('tweet-collector', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('elasticsearch')
    n6 = I3('kafka')
    n7 = I4('twitter-streaming-api')
    n8 = I5('tweet-map-frontend')
    n10 = I1('frontend-website', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='A1. pushes tweets') >> n6
    n1 >> Edge(label='B1. reads from') >> n6
    n1 >> Edge(label='B2. ingests into') >> n4
    n2 >> Edge(label='C1. queries from') >> n4
    n3 >> Edge(label='D1. collects via') >> n7
    n8 >> Edge(label='E1. imports from') >> n6
    n8 >> Edge(label='E2. imports from') >> n7
    n10 >> Edge(label='F1. imports from') >> n8
