from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('DynamoDB Streams', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('ReactJS PWA')
    n3 = I0('Elasticsearch', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('Student')
    n5 = I0('Data Aggregation\nLambda (get_*\nfunctions)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('External Data\nSources', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Cognito User Pool', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Lambda Backend', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Cognito\nAuthentication', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 >> Edge(label='A1. signs up /\nauthenticates') >> n7
    n4 >> Edge(label='A2. logs in / signs up') >> n9
    n4 >> Edge(label='A3. uses PWA for UI,\nsurvey,…') >> n2
    n2 >> Edge(label='A4. authenticates user') >> n7
    n2 >> Edge(label='A5. login / sign-up') >> n9
    n2 >> Edge(label='A6. queries content') >> n1
    n2 >> Edge(label='A7. queries\nrecommendations') >> n3
    n2 >> Edge(label='A8. fetches data') >> n6
    n5 >> Edge(label='B1. fetches\ncategorized data') >> n6
    n5 >> Edge(label='B2. persists events') >> n1
    n5 >> Edge(label='B3. indexes documents') >> n3
    n5 >> Edge(label='B4. imports backend\nfunctions') >> n8
    n5 >> Edge(label='B5. authenticates') >> n7
    n5 >> Edge(label='B6. auth', decorate="true") >> n9
