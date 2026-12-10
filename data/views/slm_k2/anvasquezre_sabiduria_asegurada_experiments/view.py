from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Chatbot App'):
        n9 = I0('Chainlit framework', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('OpenAI API', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Qdrant', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Raw PDFs', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Data Preloader', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('User')
    n7 = I0('S3 Storage', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Docker Compose', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('Processed Chunks', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 >> Edge(label='A1. interacts via\nChainlit web UI', lhead='cluster_Chatbot App') >> n9
    n9 >> Edge(label='A2. queries policy\nembeddings', ltail='cluster_Chatbot App') >> n3
    n9 >> Edge(label='A3. calls for answer\ngeneration', ltail='cluster_Chatbot App') >> n2
    n5 >> Edge(label='B1. downloads raw\npolicy PDFs') >> n7
    n5 >> Edge(label='B2. stores downloaded\nPDFs') >> n4
    n5 >> Edge(label='B3. preprocesses and\nsaves chunks') >> n10
    n5 >> Edge(label='B4. loads embeddings') >> n3
    n5 >> Edge(label='B5. uses for\nprocessing') >> n2
    n9 >> Edge(label='C1. downloads policy\nPDFs', ltail='cluster_Chatbot App') >> n4
    n9 >> Edge(label='C2. accesses via boto3', ltail='cluster_Chatbot App') >> n7
    n8 >> Edge(label='D1. builds and runs\ncontainer', lhead='cluster_Chatbot App') >> n9
    n8 >> Edge(label='D2. builds and runs\ncontainer') >> n5
    n8 >> Edge(label='D3. orchestrates\ncontainer + shared…') >> n3
    n8 >> Edge(label='D4. shares volume\ndataset/raw pdfs') >> n4
