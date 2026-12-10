from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.azure.integration import APIManagement as I1
from diagrams.azure.network import ApplicationGateway as I2
from diagrams.generic.os import Windows as I3
from diagrams.azure.general import Resource as I4
from diagrams.onprem.network import Internet as I5
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('On-Premises Subsystem'):
        n7 = I3('Windows VM')
    with Cluster('Azure Bot Layer'):
        n2 = I0('Bot Application', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I2('Azure Application\nGateway')
        n9 = I5('External WAF/CDN')
    with Cluster('Azure Hybrid Gateway Layer'):
        n3 = I1('Azure API\nManagement')
        n6 = I0('Azure Application\nProxy', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Azure Infrastructure Layer'):
        n5 = I0('Virtual Network', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I4('Resource Group')
    n2 >> Edge(label='protected by') >> n9
    n2 >> Edge(label='load balanced by') >> n4
    n7 >> Edge(label='remote access to') >> n6
    n7 >> Edge(label='exposed via') >> n3
    n3 >> Edge(label='integrates with') >> n4
