from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.analytics import Flink as I1
from diagrams.programming.framework import Angular as I2
from diagrams.elastic.elasticsearch import ElasticSearch as I3
from diagrams.onprem.client import User as I4
from diagrams.saas.social import Twitter as I5
from diagrams.onprem.queue import Kafka as I6
from diagrams.elastic.elasticsearch import Kibana as I7
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('REST API Server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('Flink Processor')
    n3 = I2('Angular Frontend')
    n4 = I0('Tweet Collector', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I3('Elasticsearch')
    n6 = I4('User')
    n7 = I0('Kubernetes Cluster', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I5('Twitter Streaming\nAPI')
    n9 = I6('Kafka Cluster')
    n10 = I7('Kibana')
    n8 >> Edge(label='1. provides raw tweet\ndata') >> n4
    n4 >> Edge(label='2. pushes messages') >> n9
    n9 >> Edge(label='3. streams data for\nprocessing') >> n2
    n2 >> Edge(label='4. ingests and indexes\ndata') >> n5
    n5 >> Edge(label='5. serves query data') >> n1
    n1 >> Edge(label='6. exposes REST\nendpoints') >> n3
    n5 >> Edge(label='7. provides data for\nvisualization') >> n10
