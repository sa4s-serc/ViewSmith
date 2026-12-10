from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Ingestion Orchestrator'):
        n3 = I0('AWS Step Functions\n(LoadBlogs)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('AWS Lambda\n(PublishNewContentToAppSync)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Ingestion Workers', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Plane & Serving'):
        n1 = I0('Amazon DynamoDB\n(Blogs Table)', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Amazon S3', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Amazon EventBridge', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Content Serving\nFunction', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('ElastiCache\nArticle\nIntegration…', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n14 = I0('Content Store', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Client & Analytics'):
        n5 = I0('Analytics Stream\nProcessor Function', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Next.js Frontend', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I1('User')
    with Cluster('Infrastructure Management'):
        n13 = I0('AWS CloudFormation', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='A1. ingests metadata') >> n1
    n3 >> Edge(label='A2. orchestrates\ninfrastructure') >> n13
    n3 >> Edge(label='A3. publishes\ncompletion events') >> n4
    n3 >> Edge(label='A4. stores\ncontent/images') >> n2
    n3 >> Edge(label='A5. processes\ningestion data') >> n14
    n9 >> Edge(label='B1. stores metadata') >> n1
    n9 >> Edge(label='B2. processes articles') >> n14
    n9 >> Edge(label='B3. manages deployment\nconfig') >> n13
    n7 >> Edge(label='C1. updates metadata') >> n1
    n7 >> Edge(label='C2. retrieves content') >> n2
    n7 >> Edge(label='C3. publishes new\ncontent events') >> n4
    n7 >> Edge(label='C4. syncs ingestion\ndata') >> n14
    n7 >> Edge(label='C5. manages function\nconfig') >> n13
    n11 >> Edge(label='D1. serves article\ncontent') >> n14
    n11 >> Edge(label='D2. serves images') >> n2
    n11 >> Edge(label='D3. serves metadata') >> n1
    n11 >> Edge(label='D4. handles content\nevents') >> n4
    n12 >> Edge(label='E1. resolves metadata') >> n1
    n6 >> Edge(label='F1. fetches metadata') >> n1
    n5 >> Edge(label='G1. publishes\ninteraction events') >> n4
