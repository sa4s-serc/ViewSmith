from diagrams.gcp.compute import AppEngine
from diagrams.gcp.analytics import BigQuery
from diagrams.gcp.storage import GCS
from diagrams.programming.framework import Dash
from diagrams.programming.language import Python
from diagrams.onprem.vcs import Github
from diagrams.onprem.network import Nginx
from diagrams.gcp.network import CDN
from diagrams.generic.os import LinuxGeneral
from diagrams.programming.runtime import Dapr

# Define styles
style = {
    'AppEngine': 'fill=#ff9900;stroke=black;stroke-width=2px;',
    'BigQuery': 'fill=#34a853;stroke=black;stroke-width=2px;',
    'GCS': 'fill=#34a853;stroke=black;stroke-width=2px;',
    'Dash': 'fill=#0079bf;stroke=black;stroke-width=2px;',
    'Python': 'fill=#3776ab;stroke=black;stroke-width=2px;',
    'Github': 'fill=#1f1f1f;stroke=black;stroke-width=2px;',
    'Nginx': 'fill=#009639;stroke=black;stroke-width=2px;',
    'CDN': 'fill=#ff9900;stroke=black;stroke-width=2px;',
    'LinuxGeneral': 'fill=white;stroke=black;stroke-width=2px;',
    'Dapr': 'fill=#e3000b;stroke=black;stroke-width=2px;'
}

# Create diagram
with Dapr("World Population Dashboard Architecture - Client-Server with Cloud Integration", show=True):
    # Client Layer
    github = Github("github.com/repo", style=style['Github'])
    cdn = CDN("Cloud CDN", style=style['CDN'])
    nginx = Nginx("nginx", style=style['Nginx'])
    
    # Server Layer (App Engine)
    app_engine = AppEngine("app.yaml", style=style['AppEngine'])
    
    # Infrastructure/Runtime
    linux = LinuxGeneral("Python 3.7 Runtime", style=style['LinuxGeneral'])
    dapr = Dapr("Microservice Bus", style=style['Dapr'])
    
    # Data Sources
    bq = BigQuery("world_population_data", style=style['BigQuery'])
    gcs = GCS("world_population_blobs", style=style['GCS'])
    
    # Application Logic Components
    dash_app = Dash("dash_app.py", style=style['Dash'])
    load_data = Dash("load_data.py", style=style['Dash'])
    create_charts = Dash("create_charts.py", style=style['Dash'])
    
    # Connections
    github >> cdn
    cdn >> nginx
    nginx >> app_engine
    app_engine >> linux
    app_engine >> dapr
    
    # Data Ingestion
    bq >> app_engine
    gcs >> app_engine
    
    # Data Processing
    dapr >> load_data
    load_data >> create_charts
    create_charts >> dash_app
    
    # UI Rendering
    dash_app >> cdn