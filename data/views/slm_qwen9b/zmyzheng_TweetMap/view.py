from diagrams import Diagram, Cluster, Edge, Node
from diagrams.programming.framework import Angular as I0
from diagrams import Node as I1
from diagrams.onprem.network import Apache as I2
from diagrams.saas.social import Twitter as I3
from diagrams.onprem.client import User as I4
from diagrams.onprem.queue import Kafka as I5
from diagrams.elastic.elasticsearch import ElasticSearch as I6
from diagrams.elastic.elasticsearch import Kibana as I7
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Angular Frontend')
    n2 = I1('Tweet Collector\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I2('Apache Flink\nProcessor')
    n4 = I1('REST API Server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I3('Twitter Streaming\nAPI')
    n6 = I1('Kubernetes Cluster', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I4('User')
    n8 = I5('Kafka Cluster')
    n9 = I6('Elasticsearch')
    n10 = I7('Kibana')
    n5 >> Edge(label='1. API call') >> n2
    n2 >> Edge(label='2. data flow') >> n8
    n8 >> Edge(label='3. data flow') >> n3
    n3 >> Edge(label='4. data flow') >> n9
    n9 >> Edge(label='5. API call') >> n4
    n4 >> Edge(label='6. API call') >> n1
    n4 >> Edge(label='7. API call') >> n10
    n2 >> Edge(label='8. deployment') >> n6
    n3 >> Edge(label='9. deployment') >> n6
    n4 >> Edge(label='10. deployment') >> n6
