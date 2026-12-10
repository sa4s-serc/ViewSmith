from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Model Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Engine Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Data Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Config Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Alphabet Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Logger Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Utils Module', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('User')
    n9 = I0('PyTorch (external\nlibrary)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 - Edge(label='imports Trainer and\nEnv', forward=True, reverse=True) - n2
    n8 - Edge(label='builds data loaders', forward=True, reverse=True) - n3
    n8 - Edge(label='trains registered\nmodels via env.model', forward=True, reverse=True) - n1
    n2 - Edge(label='reads options from\nconfig file', forward=True, reverse=True) - n4
    n2 - Edge(label='uses model objects', forward=True, reverse=True) - n1
    n2 - Edge(label='records training\noperations', forward=True, reverse=True) - n6
    n2 - Edge(label='uses utility functions', forward=True, reverse=True) - n7
    n1 - Edge(label='uses alphabet objects\nfor recognition', forward=True, reverse=True) - n5
    n3 - Edge(label='imports model-related\ndata handling', forward=True, reverse=True) - n1
    n3 - Edge(label='uses alphabet for\npreprocessing', forward=True, reverse=True) - n5
    n1 - Edge(label='implements models with\ndeep learning', forward=True, reverse=True) - n9
    n2 - Edge(label='trains models with\ndeep learning', forward=True, reverse=True) - n9
    n3 - Edge(label='builds data loaders\nwith deep learning', forward=True, reverse=True) - n9
    n7 - Edge(label='uses deep learning\nutilities', forward=True, reverse=True) - n9
