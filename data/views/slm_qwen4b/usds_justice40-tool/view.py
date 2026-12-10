from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('External Data Sources'):
        n4 = I0('Geoplatform', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Census Data Source', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Infrastructure & Actors'):
        n2 = I1('USDS')
        n3 = I1('CEQ')
    with Cluster('Processing Layer'):
        n1 = I0('Data Pipeline\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Methodology Engine', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Processing Filters\n(ETL Steps)', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Stores'):
        n7 = I0('Raw Data Store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Data Warehouse /\nTile Store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Presentation Layer'):
        n5 = I2('Client Frontend')
        n8 = I0('Visualization\nLibrary', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 >> Edge(label='A1. 89 files') >> n1
    n9 >> Edge(label='A2. 2 files') >> n10
    n9 >> Edge(label='A3. 1 file') >> n6
    n1 >> Edge(label='A4. 26 files') >> n7
    n1 >> Edge(label='A5. 20 files') >> n11
    n10 >> Edge(label='A6. 4 files') >> n1
    n10 >> Edge(label='A7. 1 file') >> n8
    n6 >> Edge(label='A8. 1 file') >> n5
    n6 >> Edge(label='A9. 1 file') >> n9
    n6 >> Edge(label='A10. 1 file') >> n11
    n5 >> Edge(label='A11. 54 files') >> n8
    n5 >> Edge(label='A12. 6 files') >> n4
    n5 >> Edge(label='A13. 11 files') >> n11
    n5 >> Edge(label='A14. 3 files') >> n7
    n2 >> Edge(label='B1. Deploys') >> n1
    n2 >> Edge(label='B2. Deploys') >> n10
    n3 >> Edge(label='C1. Accesses') >> n4
