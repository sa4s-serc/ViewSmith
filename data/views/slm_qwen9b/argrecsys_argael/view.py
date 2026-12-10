from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Application_Layer'):
        n2 = I0('AssistedAnnotation', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Evaluation', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('ArgumentModel', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('InitParams', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('ArgaelForm', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data_Layer'):
        n1 = I0('LocalDataStore', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Infrastructure_Layer'):
        n10 = I0('JDK17', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External_Libraries'):
        n7 = I0('OpenCSV', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('SnakeYAML', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('JSONJava', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 - Edge(label='uses', forward=True, reverse=True) - n1
    n6 - Edge(label='uses', forward=True, reverse=True) - n7
    n6 - Edge(label='uses', forward=True, reverse=True) - n9
    n6 - Edge(label='uses', forward=True, reverse=True) - n8
    n2 - Edge(label='imports', forward=True, reverse=True) - n6
    n2 - Edge(label='uses', forward=True, reverse=True) - n7
    n2 - Edge(label='uses', forward=True, reverse=True) - n9
    n5 - Edge(label='imports', forward=True, reverse=True) - n6
    n5 - Edge(label='uses', forward=True, reverse=True) - n9
    n6 - Edge(label='runs on', forward=True, reverse=True) - n10
    n2 - Edge(label='runs on', forward=True, reverse=True) - n10
    n3 - Edge(label='runs on', forward=True, reverse=True) - n10
    n4 - Edge(label='runs on', forward=True, reverse=True) - n10
