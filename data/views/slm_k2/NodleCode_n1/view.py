from diagrams import Diagram, Cluster, Edge, Node
from diagrams.generic.os import Android as I0
from diagrams.generic.database import SQL as I1
from diagrams.onprem.compute import Server as I2
from diagrams.programming.language import Python as I3
from diagrams.elastic.agent import Fleet as I4
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Nodle Mobile App\n(iOS/Android)')
    n2 = I1('Nodle Cloud')
    n3 = I2('Dialog DA14531 Dev\nKit')
    n4 = I3('Python Script\n(getBeaconInformation.py)')
    n5 = I3('User (Python\noperator)')
    n6 = I4('Beacon Fleet\nAdministrator')
    n1 - Edge(label='relays beacon\ninformation (accuracy…', forward=True, reverse=True) - n2
    n4 - Edge(label='connects every 10\nseconds with bearer', forward=True, reverse=True) - n2
    n4 - Edge(label='queries beacon fleet\ninformation', forward=True, reverse=True) - n3
    n5 - Edge(label='executes', forward=True, reverse=True) - n4
    n6 - Edge(label='logs on via invitation\nemail with sign', forward=True, reverse=True) - n2
