from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('GCP Cloud Run'):
        n1 = I0('FastAPI server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('LangChain\nMicroservices\n(agent/toolkit)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Vertex AI PaLM 2', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('MongoDB Atlas', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Google Cloud\nPlatform (Vertex\nAI platform)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('Users (web app)')
    with Cluster('External services'):
        n6 = I0('RateMyProfessors.com', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Google\nProgrammable\nSearch Engine', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('UT Dallas catalog\n(catalog.utdallas.edu)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('UT Dallas catalog\nsites', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 >> Edge(label='sends user message +\nsessionId') >> n1
    n1 >> Edge(label='checks conversation\nhistory') >> n5
    n1 >> Edge(label='sends current +\nprevious messages') >> n3
    n1 >> Edge(label='orchestrates actions') >> n4
    n1 >> Edge(label='uses Vertex AI\nplatform') >> n8
    n4 >> Edge(label='executes PaLM 2\nreasoning') >> n3
    n4 >> Edge(label='performs search') >> n7
    n4 >> Edge(label='fetches professor\nratings') >> n6
    n4 >> Edge(label='scrapes course info') >> n10
    n4 >> Edge(label='extracts web text') >> n12
    n4 >> Edge(label='uses Vertex AI\nplatform') >> n8
