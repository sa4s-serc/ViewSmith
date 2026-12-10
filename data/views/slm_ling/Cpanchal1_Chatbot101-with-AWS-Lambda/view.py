from diagrams import Diagram, Cluster, Edge, Node
from diagrams.saas.chat import Teams as I0
from diagrams.aws.compute import LambdaFunction as I1
from diagrams.onprem.network import Internet as I2
from diagrams.programming.language import Python as I3
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Webex Teams Room')
    n2 = I1('AWS Lambda\nFunction')
    n4 = I2('Joke API\n(icanhazdadjoke.com)')
    n5 = I2('Webex Developer\nPortal')
    n6 = I3('Python Environment')
    n7 = I2('Authorization\nToken')
    n1 >> Edge(label='A1. Triggers the\nchatbot when a user…') >> n2
    n2 >> Edge(label='A2. Fetches a random\njoke to respond to the') >> n4
    n2 >> Edge(label='A3. Posts the joke\nresponse back to the…') >> n1
    n1 >> Edge(label='A4. The bot uses the\ntoken to authenticate') >> n7
    n2 >> Edge(label='A5. The Lambda\nfunction runs in the…') >> n6
    n5 >> Edge(label='B1. Provides the bot\ncreation and access') >> n2
