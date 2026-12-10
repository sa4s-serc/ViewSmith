from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n2 = I0('State Estimator', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Gazebo / PAL\nSimulator', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('Leg Actuators\n(Joints)')
    n9 = I2('User/Robot\nOperator')
    n10 = I2('Robot Actor')
    with Cluster('Talos Pal Locomotion'):
        n1 = I0('Internal State\nMachine', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Inverse Dynamics\nWBC Controller', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Local Joint\nController', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('DCM Monitor', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Foot Contact\nMonitor', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('Src', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='A1. provides base\nstate') >> n1
    n1 >> Edge(label='A2. computes targets') >> n3
    n3 >> Edge(label='A3. outputs torques') >> n4
    n4 >> Edge(label='A4. commands torques') >> n8
    n8 >> Edge(label='A5. feedback') >> n2
    n7 >> Edge(label='B1. physics env') >> n1
    n7 >> Edge(label='B2. physics env') >> n3
    n5 >> Edge(label='C1. triggers shutdown') >> n9
    n6 >> Edge(label='D1. triggers shutdown') >> n9
    n9 >> Edge(label='D2. initiates', lhead='cluster_Talos Pal Locomotion') >> n1
