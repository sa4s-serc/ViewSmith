from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.engagement import Pinpoint as I0
from diagrams.aws.database import ElastiCache as I1
from diagrams import Node as I2
from diagrams.aws.analytics import KinesisDataFirehose as I3
from diagrams.aws.integration import Eventbridge as I4
from diagrams.aws.integration import Appsync as I5
from diagrams.aws.compute import Lambda as I6
from diagrams.aws.database import Dynamodb as I7
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('AWS Amplify Console'):
        n1 = I0('Amazon Pinpoint')
        n2 = I1('Amazon ElastiCache\n(Redis)')
        n3 = I2('Next.js Frontend', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I4('Amazon EventBridge')
        n10 = I2('AWS Step Functions\n(Orchestrator)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I5('AWS AppSync')
        n12 = I6('AWS Lambda')
        n14 = I7('Amazon DynamoDB')
    n5 = I3('Kinesis Data\nFirehose')
    n7 = I2('Load Blogs\nFunction', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I2('Process Article\nFunction', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I5('Publish to AppSync\nFunction')
    n13 = I6('Ingestion Lambda\nFunctions')
    n15 = I1('Publish to\nElastiCache\nFunction')
    n3 >> Edge(label='A1. GraphQL Data Fetch') >> n11
    n3 >> Edge(label='A2. User Analytics') >> n1
    n1 >> Edge(label='A3. Stream Analytics') >> n5
    n10 >> Edge(label='B1. Orchestrate\nIngestion') >> n13
    n13 >> Edge(label='B2. Read/Write\nMetadata') >> n14
    n13 >> Edge(label='B3. Cache Article Data') >> n2
    n13 >> Edge(label='B4. Publish Completion\nEvent') >> n6
    n6 >> Edge(label='B5. Trigger Content\nUpdate') >> n9
    n6 >> Edge(label='B6. Trigger Cache\nRefresh') >> n15
    n9 >> Edge(label='B7. Update Article\nData') >> n14
    n9 >> Edge(label='B8. Update Resolvers') >> n11
    n9 >> Edge(label='B9. Update Cache') >> n2
    n15 >> Edge(label='B10. Write Cache') >> n2
