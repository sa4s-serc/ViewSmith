from diagrams import cloud, cloud as c
from diagrams.aws.general import Client
from diagrams.gcp.compute import AppEngine
from diagrams.gcp.compute import BigQuery
from diagrams.gcp.storage import GCS
from diagrams.programming.framework import Dash
from diagrams.programming.language import Python
from diagrams.k8s.rbac import Role
from diagrams.onprem.database import Cassandra

# Define styles
style = {
    'AppEngine': 'fill=blue;stroke=black;stroke-width=2px;',
    'BigQuery': 'fill=blue;stroke=black;stroke-width=2px;',
    'GCS': 'fill=blue;stroke=black;stroke-width=2px;',
    'Dash': 'fill=red;stroke=black;stroke-width=2px;',
    'Python': 'fill=green;stroke=black;stroke-width=2px;',
    'Role': 'fill=gray;stroke=black;stroke-width=2px;',
    'Cassandra': 'fill=gray;stroke=black;stroke-width=2px;',
    'Client': 'fill=blue;stroke=black;stroke-width=2px;',
    'DataUnification': 'fill=orange;stroke=black;stroke-width=2px;'
}

# Create diagram
with c.Rounded("World Population Dashboard Architecture", show=True):
    # Client Layer
    cl = Client("User Browser", style=style['Client'])
    
    # Server Layer (App Engine)
    ae = AppEngine("app.yaml", style=style['AppEngine'])
    
    # Data Sources
    bq = BigQuery("world_population_data", style=style['BigQuery'])
    gcs = GCS("world_population_blobs", style=style['GCS'])
    
    # Application Logic
    dash = Dash("dash_app.py", style=style['Dash'])
    data_unit = Dash("load_data.py", style=style['Dash'])
    chart_unit = Dash("create_charts.py", style=style['Dash'])
    python = Python("Python 3.7", style=style['Python'])
    
    # Data Processing/Integration (Mocking the unification logic)
    data_unify = c.Box("DataUnification", style=style['DataUnification'])
    
    # Roles (Security)
    role = Role("Service Account", style=style['Role'])
    
    # Connections
    cl >> ae
    ae >> data_unify
    data_unify >> bq
    data_unify >> gcs
    bq >> dash
    gcs >> dash
    dash >> python
    data_unify >> chart_unit
    chart_unit >> dash
    ae >> role
    
# Add specific notes/annotations if needed, though the library handles basic shapes.
# The diagram visually represents the Client-Server model, separation of concerns, and cloud integration.