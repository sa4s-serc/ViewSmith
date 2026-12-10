from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n4 = I0('GeoJSON data store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Client\n(Gatsby/React)')
    with Cluster('data_pipeline'):
        n1 = I0('Extract', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Tile generation\npipeline', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Transform', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Load', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('services'):
        n8 = I0('Score Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('CEJST interactive\nmap', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('external_systems'):
        n2 = I0('Federal data\nsources', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Geoplatform\nHosting', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. pull raw\nCSV/GeoJSON files') >> n2
    n1 >> Edge(label='A2. hand off raw data\nfor tiling') >> n3
    n3 >> Edge(label='A3. read source\nindicator data') >> n2
    n3 >> Edge(label='A4. read tract-level\nscoring data') >> n4
    n3 >> Edge(label='A5. compute justice40\nscores') >> n8
    n5 >> Edge(label='B1. merge indicators') >> n2
    n5 >> Edge(label='B2. write normalized\ntract data') >> n4
    n7 >> Edge(label='C1. write processed\ntract data') >> n4
    n6 >> Edge(label='D1. fetch tract data') >> n4
    n6 >> Edge(label='D2. direct indicator\naccess') >> n2
    n3 >> Edge(label='E1. re-import for data') >> n1
    n6 >> Edge(label='F1. render tract\nlayers') >> n9
    n9 >> Edge(label='F2. production hosting') >> n10
