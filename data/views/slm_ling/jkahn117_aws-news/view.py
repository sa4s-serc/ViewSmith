from diagrams import Diagram, Cluster, Edge, Node
from diagrams.programming.framework import NextJs as I0
from diagrams.aws.mobile import Amplify as I1
from diagrams.aws.database import ElasticacheForRedis as I2
from diagrams.aws.database import ElastiCache as I3
from diagrams.aws.integration import Appsync as I4
from diagrams.aws.database import Dynamodb as I5
from diagrams import Node as I6
from diagrams.aws.compute import Lambda as I7
from diagrams.aws.integration import Eventbridge as I8
from diagrams.aws.analytics import KinesisDataFirehose as I9
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Frontend'):
        n1 = I0('Next.js')
    n5 = I3('Elasticache\nArticle\nIntegration')
    n8 = I6('Analytics Stream\nProcessor', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('AWS Amplify')
    n10 = I6('Image Processing', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I6('Load Blogs State\nMachine', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I7('Lambda Functions')
    n14 = I9('Kinesis Data\nFirehose')
    with Cluster('Cloud Hosting'):
        n3 = I1('Amplify Console')
    with Cluster('Data Cache'):
        n4 = I2('ElastiCache for\nRedis')
    with Cluster('Database'):
        n7 = I5('DynamoDB')
    with Cluster('Event Bus'):
        n13 = I8('EventBridge')
    with Cluster('API Service'):
        n6 = I4('AppSync API')
    n1 >> Edge(label='A1. uses') >> n3
    n3 >> Edge(label='A2. uses') >> n4
    n3 >> Edge(label='A3. uses') >> n7
    n13 >> Edge(label='B1. uses') >> n4
    n13 >> Edge(label='B2. uses', decorate="true") >> n7
    n13 >> Edge(label='B3. uses') >> n3
    n11 >> Edge(label='C1. uses') >> n7
    n11 >> Edge(label='C2. uses') >> n4
    n11 >> Edge(label='C3. uses') >> n3
    n6 >> Edge(label='D1. uses') >> n7
    n6 >> Edge(label='D2. uses') >> n4
    n6 >> Edge(label='D3. uses') >> n3
    n10 >> Edge(label='E1. uses') >> n7
    n10 >> Edge(label='E2. uses') >> n4
    n10 >> Edge(label='E3. uses') >> n3
    n5 >> Edge(label='F1. uses') >> n4
    n5 >> Edge(label='F2. uses', decorate="true") >> n7
    n5 >> Edge(label='F3. uses') >> n3
    n14 >> Edge(label='G1. uses') >> n3
    n8 >> Edge(label='H1. uses') >> n3
    n12 >> Edge(label='I1. uses') >> n7
