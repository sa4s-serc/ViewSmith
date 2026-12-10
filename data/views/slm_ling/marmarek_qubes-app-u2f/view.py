from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n7 = I0('ctap', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('host'):
        n2 = I1('frontend')
        n4 = I0('sys_usb', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('qctap-proxy', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('token', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('backend', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('protocol', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n16 = I0('Qubesctap', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('external_service'):
        n1 = I0('qubes-rpc', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('qrexec', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('syslog', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('external_service '):
        n5 = I0('python-fido2', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n16 - Edge(label='uses', forward=True, reverse=True) - n1
    n16 - Edge(label='uses', forward=True, reverse=True) - n7
    n2 - Edge(label='imports', forward=True, reverse=True) - n16
    n6 - Edge(label='imports', forward=True, reverse=True) - n16
    n4 - Edge(label='imports', forward=True, reverse=True) - n16
    n16 - Edge(label='uses', forward=True, reverse=True) - n3
    n16 - Edge(label='uses', forward=True, reverse=True) - n5
    n11 - Edge(label='imports', forward=True, reverse=True) - n16
    n4 - Edge(label='uses', forward=True, reverse=True) - n1
    n4 - Edge(label='imports', forward=True, reverse=True) - n2
    n2 - Edge(label='uses', forward=True, reverse=True) - n1
    n4 - Edge(label='uses', forward=True, reverse=True) - n7
    n16 - Edge(label='uses', forward=True, reverse=True) - n10
    n16 - Edge(label='uses', forward=True, reverse=True) - n8
    n11 - Edge(label='uses', forward=True, reverse=True) - n1
    n11 - Edge(label='uses', forward=True, reverse=True) - n5
    n11 - Edge(label='uses', forward=True, reverse=True) - n7
    n4 - Edge(label='uses', forward=True, reverse=True) - n12
