from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.database import Dynamodb as I0
from diagrams.elastic.elasticsearch import ElasticSearch as I1
from diagrams.onprem.client import User as I2
from diagrams.aws.compute import Lambda as I3
from diagrams.onprem.network import Internet as I4
from diagrams.aws.security import Cognito as I5
from diagrams.programming.framework import React as I6
from diagrams.firebase.develop import Authentication as I7
from diagrams import Node as I8
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Amazon DynamoDB')
    n2 = I1('Elasticsearch\nInterest Index')
    n3 = I2('Student Client')
    n4 = I3('Lambda Data\nFetchers')
    n5 = I4('External Data\nSources')
    n6 = I5('Amazon Cognito')
    n7 = I6('React PWA Client')
    n8 = I7('Authentication\nService')
    n9 = I8('Content Fetching\nLambdas', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I8('Data Aggregation\nOrchestrator', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I8('Views', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='A1. Initiate\nLogin/Auth') >> n8
    n8 >> Edge(label='A2. Manage Identity') >> n6
    n8 >> Edge(label='A3. Store User Profile') >> n1
    n8 >> Edge(label='A4. Store Interest\nTags') >> n2
    n3 >> Edge(label='A5. Trigger Data\nWorkflow') >> n10
    n10 >> Edge(label='A6. Invoke Fetchers') >> n9
    n9 >> Edge(label='A7. Retrieve Raw Data') >> n5
    n9 >> Edge(label='A8. Persist Aggregated\nContent') >> n1
    n9 >> Edge(label='A9. Update Interest\nIndex') >> n2
    n11 >> Edge(label='B1. Import Data Logic') >> n4
    n11 >> Edge(label='B2. Query General\nContent') >> n1
    n11 >> Edge(label='B3. Query Personalized\nContent') >> n2
