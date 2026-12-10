from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.integration import SNS as I0
from diagrams.programming.framework import GraphQL as I1
from diagrams import Node as I2
from diagrams.aws.database import Dynamodb as I3
from diagrams.aws.compute import Lambda as I4
from diagrams.programming.framework import NextJs as I5
from diagrams.programming.framework import Vercel as I6
from diagrams.aws.security import IAM as I7
from diagrams.onprem.client import User as I8
from diagrams.onprem.network import Internet as I9
from diagrams.onprem.compute import Server as I10
from diagrams.programming.language import TypeScript as I11
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('host'):
        n6 = I5('Next.js')
        n9 = I8('User')
    with Cluster('cloud'):
        n1 = I0('AWS SNS')
        n2 = I1('GraphQL')
        n3 = I2('CDKStackCode', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I3('DynamoDB')
        n5 = I4('AWS Lambda')
        n7 = I6('Vercel')
        n8 = I7('AWS IAM')
        n10 = I9('CDKTest')
        n12 = I2('npm', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I11('TypeScript')
    with Cluster('layer'):
        n11 = I10('AppPages')
    n9 >> Edge(label='A1. renders UI') >> n6
    n6 >> Edge(label='A2. calls API routes') >> n11
    n11 >> Edge(label='A3. calls resolvers') >> n2
    n2 >> Edge(label='A4. reads/writes data') >> n4
    n2 >> Edge(label='A5. publishes events') >> n1
    n1 >> Edge(label='A6. triggers resolvers') >> n2
    n2 >> Edge(label='A7. invokes functions') >> n5
    n5 >> Edge(label='A8. reads/writes data') >> n4
    n3 >> Edge(label='B1. creates tables') >> n4
    n3 >> Edge(label='B2. creates topics') >> n1
    n3 >> Edge(label='B3. defines\npermissions') >> n8
    n3 >> Edge(label='B4. tests\ninfrastructure') >> n10
    n6 >> Edge(label='C1. deployed by') >> n7
    n6 >> Edge(label='C2. uses packages') >> n12
    n6 >> Edge(label='C3. written in') >> n13
    n3 >> Edge(label='D1. written in') >> n13
