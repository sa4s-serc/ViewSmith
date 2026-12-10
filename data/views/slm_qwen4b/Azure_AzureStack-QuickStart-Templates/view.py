from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.compute import Server as I0
from diagrams.azure.storage import StorageAccounts as I1
from diagrams import Node as I2
from diagrams.azure.network import LoadBalancers as I3
from diagrams.azure.identity import Groups as I4
from diagrams.azure.network import PublicIpAddresses as I5
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Microsoft Azure Stack Environment'):
        n1 = I0('Virtual Machines')
        n2 = I1('Storage Accounts')
        n3 = I2('Virtual Network\n(VNet)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I3('Load Balancers')
        n5 = I4('Network Security\nGroups')
        n6 = I5('Public IP\nAddresses')
        n8 = I2('Network Interfaces\n(NICs)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
