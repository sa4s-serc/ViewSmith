from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.ml import Sagemaker as I0
from diagrams.aws.storage import S3 as I1
from diagrams.aws.management import Cloudwatch as I2
from diagrams import Node as I3
from diagrams.onprem.client import Client as I4
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Amazon SageMaker')
    n2 = I1('Amazon S3')
    n3 = I0('SageMaker Notebook\nInstance')
    n4 = I2('Amazon CloudWatch')
    n5 = I3('Inference Endpoint', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I4('External API\nClient')
    n1 >> Edge(label='A1. code execution') >> n3
    n1 >> Edge(label='A2. model serving') >> n5
    n1 >> Edge(label='A3. artifact storage') >> n2
    n1 >> Edge(label='A4. metrics collection') >> n4
    n6 >> Edge(label='B1. real time\ninference') >> n5
