from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams.onprem.client import User as I1
from diagrams import Node as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Client App\n(kintone app with\nkarura plugin)')
    n2 = I1('User')
    n3 = I2('kintone', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('PredictionHandler', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I2('TrainingHandler', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I2('Model Storage\n(joblib)', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='1. triggers\nprediction/training…') >> n1
    n1 >> Edge(label='2. sends prediction\nrequest') >> n4
    n1 >> Edge(label='3. sends training\nrequest') >> n5
    n4 >> Edge(label='4. loads trained model') >> n6
    n4 >> Edge(label='5. uses kintone API') >> n3
    n5 >> Edge(label='6. persists trained\nmodel') >> n6
    n1 >> Edge(label='7. reads app fields /\nuses events API') >> n3
    n1 >> Edge(label='8. loads model\ndirectly') >> n6
