from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('qubes-ctap-dom0'):
        n8 = I0('python-fido2', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('UHID Subsystem', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('CTAP HID Token', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('qubes-rpc-policy', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('sys-usb', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('work', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('dom0', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('CTAP Protocol', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('qrexec', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 - Edge(label='enforces isolation', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n3
    n8 - Edge(label='forwards challenges', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n5
    n8 - Edge(label='routes USB traffic', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n4
    n8 - Edge(label='implements logic', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n10
    n8 - Edge(label='authenticates user', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n2
    n13 - Edge(label='access control', forward=True, reverse=True) - n3
    n13 - Edge(label='emulates device', forward=True, reverse=True) - n5
    n13 - Edge(label='physical access', forward=True, reverse=True) - n4
    n13 - Edge(label='protocol logic', forward=True, reverse=True) - n8
    n13 - Edge(label='cryptographic ops', forward=True, reverse=True) - n2
    n13 - Edge(label='message format', forward=True, reverse=True) - n10
    n8 - Edge(label='inter-domain transport', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n11
    n13 - Edge(label='inter-domain transport', forward=True, reverse=True) - n11
    n8 - Edge(label='policy enforcement', ltail='cluster_qubes-ctap-dom0', forward=True, reverse=True) - n9
