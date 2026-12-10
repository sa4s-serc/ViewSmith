from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n3 = I0('Qubes RPC Gateway\n(qrexec)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('CTAP Client\nServices (pin,\nget-assertion,…', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('sys-usb backend domain'):
        n1 = I0('USB Host Subsystem\n(sys-usb)', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Qubes CTAP Proxy', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('qubesctap client\nlibrary', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('frontend domain (work qube)'):
        n5 = I1('Web Browser (CTAP\nclient qube)')
    with Cluster('external services'):
        n4 = I0('CTAP Debug\nConfiguration', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('syslog (AUTH\nfacility)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Python 3 / FIDO2\nLibrary', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('FIDO2 / CTAP\nprotocol', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 - Edge(label='initiates CTAP auth\nvia qrexec (u2f.Auth', forward=True, reverse=True) - n3
    n2 - Edge(label='imports', forward=True, reverse=True) - n10
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n4
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n6
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n7
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n10 - Edge(label='imports', forward=True, reverse=True) - n1
    n10 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n4
    n10 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n7
    n10 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n10 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n6
    n1 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n4
    n1 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n7
    n1 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n8 - Edge(label='user commands routed\nvia proxy', forward=True, reverse=True) - n2
