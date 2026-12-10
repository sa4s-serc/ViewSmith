from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.ml import Sagemaker as I0
from diagrams import Node as I1
from diagrams.aws.management import Cloudwatch as I2
from diagrams.aws.compute import AutoScaling as I3
from diagrams.k8s.rbac import Group as I4
from diagrams.onprem.compute import Server as I5
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Amazon SageMaker')
    n2 = I1('Inference Endpoint', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('CloudWatch')
    n5 = I1('Time Series\nForecasting\nPipeline', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Data Wrangler', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I3('Inference\nAutoscaling')
    n8 = I4('Model Package\nGroup')
    n10 = I5('GenAI Application')
    n6 >> Edge(label='A1. uses') >> n10
    n5 >> Edge(label='B1. uses') >> n10
    n5 >> Edge(label='B2. uses') >> n8
    n6 >> Edge(label='C1. feeds') >> n5
    n8 >> Edge(label='D1. manages') >> n2
    n5 >> Edge(label='E1. deploys') >> n2
    n7 >> Edge(label='F1. uses') >> n2
    n7 >> Edge(label='F2. uses') >> n8
    n7 >> Edge(label='F3. uses') >> n4
    n1 >> Edge(label='G1. uses') >> n2
