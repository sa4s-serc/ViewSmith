from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.storage import S3 as I0
from diagrams.onprem.client import User as I1
from diagrams.aws.management import Cloudwatch as I2
from diagrams.aws.security import IAMRole as I3
from diagrams.aws.ml import SagemakerTrainingJob as I4
from diagrams import Node as I5
from diagrams.aws.ml import Sagemaker as I6
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Amazon S3')
    n2 = I1('ML Developer\n(User)')
    n3 = I2('Amazon CloudWatch')
    n4 = I3('IAM Role')
    n5 = I4('SageMaker Training\nJob')
    n6 = I5('Real-time\nInference Endpoint', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I6('SageMaker Studio /\nNotebook Instance')
    n8 = I6('SageMaker\nInference Endpoint')
    n9 = I6('SageMaker\nPipelines')
    n2 >> Edge(label='A1. runs example\nnotebooks') >> n7
    n7 >> Edge(label='A2. trains models') >> n5
    n5 >> Edge(label='A3. reads datasets,\nwrites model artifacts') >> n1
    n5 >> Edge(label='A4. deploys trained\nmodel') >> n8
    n7 >> Edge(label='A5. deploys and\nmonitors endpoints') >> n8
    n8 >> Edge(label='A6. serves online\npredictions') >> n6
    n6 >> Edge(label='A7. stores model\nartifacts and trainin…') >> n1
    n6 >> Edge(label='A8. collects endpoint\nmetrics and logs') >> n3
    n5 >> Edge(label='A9. grants training\npermissions') >> n4
    n8 >> Edge(label='A10. grants inference\npermissions') >> n4
    n9 >> Edge(label='B1. orchestrates data\npreprocessing') >> n1
    n9 >> Edge(label='B2. orchestrates\nend-to-end workflows') >> n8
    n9 >> Edge(label='B3. collects workflow\nmetrics') >> n3
    n7 >> Edge(label='C1. runs pipeline\nworkflows') >> n9
