from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('DCM Controller (subsystem)'):
        n1 = I0('State Estimator\n(kinematic_state_estimator\n/ leged', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Local Joint\nController', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('DCM Monitor', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Foot Contact\nMonitor', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('DCM State Machine', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('WBC Controller\n(WalkingWBCTalosBase\n/ dynamic_wbc)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Walking WBC Base\n(dynamic task\nstack)', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Biped State\nMachine\n(WalkingWBCTalosBase)', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Systems'):
        n5 = I0('Gazebo / PAL\nSimulator', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Robot Sensors (IMU\n/ Odometry Topics)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Actors'):
        n9 = I1('User / Operator')
    n9 >> Edge(label='A1. starts controller\nvia roslaunch') >> n6
    n1 >> Edge(label='B1. consumes\nIMU/odometry…') >> n11
    n6 >> Edge(label='C1. simulation\nenvironment for…') >> n5
    n6 >> Edge(label='C2. reads floating\nbase state') >> n11
    n6 >> Edge(label='C3. feeds operation\ntargets') >> n7
    n10 >> Edge(label='D1. computes\noperational state…') >> n7
    n8 >> Edge(label='E1. loads dynamic\ntasks') >> n7
    n7 >> Edge(label='E2. commands desired\ntorques') >> n2
    n2 >> Edge(label='E3. reads joint state') >> n11
    n3 >> Edge(label='F1. shuts down\ncontroller') >> n7
    n4 >> Edge(label='G1. shuts down\ncontroller') >> n7
