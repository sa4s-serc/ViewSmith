from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.compute import Lambda as I0
from diagrams.programming.framework import React as I1
from diagrams.aws.integration import Appsync as I2
from diagrams.aws.engagement import Pinpoint as I3
from diagrams import Node as I4
from diagrams.aws.database import Dynamodb as I5
from diagrams.generic.database import SQL as I6
from diagrams.aws.database import ElastiCache as I7
from diagrams.aws.integration import Eventbridge as I8
from diagrams.aws.mobile import Amplify as I9
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Frontend'):
        n2 = I1('Frontend (Next.js\n/ React)')
        n10 = I9('Amplify Console')
    with Cluster('Ingestion'):
        n1 = I0('Ingestion Lambda\nFunctions')
        n5 = I4('LoadBlogs State\nMachine', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Plane'):
        n3 = I2('AWS AppSync\n(GraphQL API)')
        n12 = I0('Lambda (Content\nServing)')
    with Cluster('Analytics'):
        n4 = I3('Pinpoint')
        n11 = I4('Analytics Stream\nProcessor', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Eventing'):
        n9 = I8('EventBridge (event\nbus)')
    with Cluster('Datastores'):
        n6 = I5('DynamoDB\n(Articles/Blogs\ntables)')
        n7 = I6('S3 Content Bucket')
        n8 = I7('ElastiCache\n(Redis)')
    n1 >> Edge(label='A1. write article\nmetadata') >> n6
    n1 >> Edge(label='A2. write\ncontent/images') >> n7
    n1 >> Edge(label='A3. publish\nnew-content events') >> n9
    n9 >> Edge(label='A4. fan-out to update\narticles') >> n6
    n9 >> Edge(label='A5. fan-out to update\ncache') >> n8
    n9 >> Edge(label='A6. fan-out to update\ncontent') >> n7
    n3 >> Edge(label='B1. expose\narticles/blogs') >> n6
    n3 >> Edge(label='B2. serve cached\narticles') >> n8
    n3 >> Edge(label='B3. fetch article\ncontent') >> n7
    n2 >> Edge(label='C1. query GraphQL API') >> n3
    n2 >> Edge(label='C2. direct data access') >> n6
    n2 >> Edge(label='C3. fetch\ncontent/images') >> n7
    n2 >> Edge(label='C4. capture user\ninteractions') >> n4
    n4 >> Edge(label='C5. store interaction\ndata') >> n6
    n11 >> Edge(label='D1. read analytics\ndata') >> n6
    n12 >> Edge(label='E1. serve\ncontent/images', decorate="true") >> n7
    n5 >> Edge(label='F1. read blog list') >> n6
    n5 >> Edge(label='F2. deploy/serve\nfrontend') >> n10
