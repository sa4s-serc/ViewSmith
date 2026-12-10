from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('TwitterOracle', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Truffle', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('TwitterBounty', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('OpenZeppelin', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Pausable', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('MetaMask')
    n9 = I0('SafeMath', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I1('Frontend')
    n11 = I0('State', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('Ownable', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n13 = I0('Fulfillment', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n14 = I0('PullPayment', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n15 = I0('DelayedClaimable', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n16 = I1('Web3 Client')
    n10 >> Edge(label='uses', decorate="true") >> n1
    n10 >> Edge(label='uses', decorate="true") >> n2
    n10 >> Edge(label='uses', decorate="true") >> n3
    n10 >> Edge(label='uses', decorate="true") >> n4
    n10 >> Edge(label='uses', decorate="true") >> n5
    n10 >> Edge(label='uses', decorate="true") >> n9
    n10 >> Edge(label='uses', decorate="true") >> n14
    n10 >> Edge(label='uses', decorate="true") >> n15
    n10 >> Edge(label='uses', decorate="true") >> n6
    n10 >> Edge(label='uses', decorate="true") >> n16
    n10 >> Edge(label='uses', decorate="true") >> n11
    n10 >> Edge(label='uses', decorate="true") >> n12
    n10 >> Edge(label='uses', decorate="true") >> n13
    n3 >> Edge(label='uses', decorate="true") >> n1
    n3 >> Edge(label='uses', decorate="true") >> n5
    n3 >> Edge(label='uses', decorate="true") >> n12
    n3 >> Edge(label='uses', decorate="true") >> n13
    n3 >> Edge(label='uses', decorate="true") >> n14
    n3 >> Edge(label='uses', decorate="true") >> n15
    n3 >> Edge(label='uses', decorate="true") >> n4
    n3 >> Edge(label='uses', decorate="true") >> n2
