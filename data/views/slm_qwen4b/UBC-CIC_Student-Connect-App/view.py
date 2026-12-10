from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.analytics import ElasticsearchService as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
from diagrams.aws.database import Dynamodb as I3
from diagrams.aws.security import Cognito as I4
from diagrams.aws.compute import Lambda as I5
from diagrams import Node as I6
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Elasticsearch\nService')
    n2 = I1('Student User')
    n3 = I2('ReactJS Frontend')
    n4 = I3('Raw Data DynamoDB\nTables')
    n5 = I4('Amazon Cognito')
    n6 = I5('AWS Lambda Backend')
    n7 = I6('Views', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='A1. initiates login') >> n5
    n3 >> Edge(label='B1. calls') >> n5
    n3 >> Edge(label='B2. triggers survey\nsubmission') >> n6
    n6 >> Edge(label='B3. reads from') >> n4
    n6 >> Edge(label='B4. writes to') >> n1
    n3 >> Edge(label='B5. uses') >> n4
    n3 >> Edge(label='B6. uses') >> n6
    n7 >> Edge(label='C1. uses') >> n4
    n7 >> Edge(label='C2. uses') >> n6
