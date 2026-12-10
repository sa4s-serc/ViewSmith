from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.analytics import Flink as I1
from diagrams.programming.framework import Angular as I2
from diagrams.onprem.queue import Kafka as I3
from diagrams.elastic.elasticsearch import ElasticSearch as I4
from diagrams.saas.social import Twitter as I5
from diagrams.elastic.elasticsearch import Kibana as I6
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Tweet Collector', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('Flink Streaming\nProcessor')
    n3 = I0('REST API Server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('Angular Frontend')
    n5 = I3('Kafka')
    n6 = I4('Elasticsearch')
    n7 = I0('Kubernetes Cluster', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I5('Twitter Streaming\nAPI')
    n9 = I6('Kibana')
    n1 >> Edge(label='A1. collects real-time\ntweets') >> n8
    n1 >> Edge(label='A2. pushes collected\ntweets') >> n5
    n2 >> Edge(label='B1. consumes tweets\nfor processing') >> n5
    n2 >> Edge(label='B2. ingests processed\ntweets') >> n6
    n3 >> Edge(label='C1. queries tweets') >> n6
    n3 >> Edge(label='C2. serves tweet data\nfor visualization') >> n4
    n9 >> Edge(label='D1. reads tweets for\nheat map') >> n6
    n1 >> Edge(label='E1. deployed as\nDockerized…') >> n7
