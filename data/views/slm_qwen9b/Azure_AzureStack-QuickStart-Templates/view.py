from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.compute import Server as I0
from diagrams.azure.storage import StorageAccounts as I1
from diagrams.azure.network import LoadBalancers as I2
from diagrams.azure.network import VirtualNetworks as I3
from diagrams.azure.identity import Groups as I4
from diagrams.azure.network import PublicIpAddresses as I5
from diagrams.azure.compute import AvailabilitySets as I6
from diagrams.azure.general import Resource as I7
from diagrams.onprem.security import Vault as I8
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Azure Stack Development Kit'):
        n1 = I0('Virtual Machines')
        n2 = I1('Storage Accounts')
        n3 = I2('Load Balancers')
        n4 = I3('Virtual Networks')
        n5 = I4('Network Security\nGroups')
        n7 = I5('Public IP\nAddresses')
        n8 = I6('Availability Sets')
        n9 = I7('Azure Resource\nManager')
        n10 = I8('Key Vault')
    n9 >> Edge(label='provisions compute') >> n1
    n9 >> Edge(label='provisions storage') >> n2
    n9 >> Edge(label='provisions network') >> n4
    n9 >> Edge(label='provisions security') >> n5
    n9 >> Edge(label='provisions load\nbalancing') >> n3
    n9 >> Edge(label='provisions endpoints') >> n7
    n9 >> Edge(label='provisions\navailability') >> n8
    n9 >> Edge(label='provisions secrets') >> n10
    n8 >> Edge(label='groups for ha') >> n1
    n8 >> Edge(label='groups for ha') >> n2
    n8 >> Edge(label='groups for ha') >> n4
    n8 >> Edge(label='groups for ha') >> n5
    n8 >> Edge(label='groups for ha') >> n7
    n8 >> Edge(label='groups for ha') >> n3
