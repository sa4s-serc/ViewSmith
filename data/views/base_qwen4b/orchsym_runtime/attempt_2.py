import graphviz
from graphviz import Digraph

# Create a directed graph
dot = Digraph()

# Set the graph properties
dot.attr('node', shape='box', style='filled', fontname='Helvetica')
dot.attr('edge', style='dashed', fontname='Helvetica')
dot.attr('graph', rankdir='TB', bgcolor='white', label='Orchsym Runtime Architecture View', rank='same')

# Layer 1: Main Container
dot.node('orchsym_root', 'Orchsym Runtime', fillcolor='lightblue')

# Layer 2: Core NiFi Engine
dot.node('nifi_core', 'Data Flow Orchestration Engine', fillcolor='lightgreen', label='Apache NiFi<br/>Copy-on-Write (COW)<br/>Distributed Caches')

# Layer 3: OrchSym Proprietary Extensions
dot.node('iaa_bundle', 'IAA Providers', fillcolor='lightyellow', label='nifi-orchsym-iaa-providers-bundle<br/>Identity & Access Assurance')
dot.node('filter_bundle', 'Dynamic Filtering', fillcolor='lightyellow', label='orchsym-filter-bundle<br/>Runtime Policies')
dot.node('config_bundle', 'Config Injection', fillcolor='lightyellow', label='orchsym-config-bundle<br/>Env-Specific Props')

# Layer 4: NAR Bundles (Extensive Integration)
# Cloud Providers
dot.node('aws_bundle', 'AWS Bundle', fillcolor='lightcoral', label='AWS<br/>S3, VMs, Lambda')
dot.node('azure_bundle', 'Azure Bundle', fillcolor='lightcoral', label='Azure<br/>VMs, Storage')
dot.node('gcp_bundle', 'GCP Bundle', fillcolor='lightcoral', label='GCP<br/>GCS, Compute')
# Big Data & Streaming
dot.node('kafka_bundle', 'Kafka Bundle', fillcolor='lightcyan', label='Kafka 0.8–1.0+')
dot.node('spark_bundle', 'Spark Bundle', fillcolor='lightcyan', label='Apache Spark')
dot.node('storm_bundle', 'Storm Bundle', fillcolor='lightcyan', label='Apache Storm')
dot.node('hadoop_bundle', 'Hadoop Bundle', fillcolor='lightcyan', label='HDFS, Hive, HBase')
# Databases & Storage
dot.node('mongo_bundle', 'MongoDB Bundle', fillcolor='lightcyan', label='MongoDB')
dot.node('es_bundle', 'Elasticsearch Bundle', fillcolor='lightcyan', label='Elasticsearch/Solr')
dot.node('cassandra_bundle', 'Cassandra Bundle', fillcolor='lightcyan', label='Cassandra')
# Protocols
dot.node('mqtt_bundle', 'MQTT Bundle', fillcolor='lightgray', label='MQTT')
dot.node('rabbitmq_bundle', 'RabbitMQ Bundle', fillcolor='lightgray', label='AMQP/RabbitMQ')
dot.node('jms_bundle', 'JMS Bundle', fillcolor='lightgray', label='JMS')

# Layer 5: Observability, Monitoring & Tooling
dot.node('provenance_repo', 'Provenance Repository', fillcolor='orange', label='Write-Ahead Log (WAL)<br/>Lineage & Audit')
dot.node('metrics_bundles', 'Metrics Bundles', fillcolor='orange', label='Datadog, Splunk, Prometheus')
dot.node('nifi_toolkit', 'NiFi Toolkit', fillcolor='orange', label='nifi-toolkit<br/>Flow Analyzer, TLS, Encrypt')

# Layer 6: Infrastructure & DevOps
dot.node('docker_env', 'Docker Environment', fillcolor='lightgreen', label='Containerized<br/>Infrastructure-as-Code')
dot.node('maven_build', 'Maven Build', fillcolor='lightgreen', label='PGP Signed Artifacts')
dot.node('jenkins_ci', 'CI/CD Pipeline', fillcolor='lightgreen', label='Jenkins, AppVeyor')

# Edges: Core Relationships
dot.edge('orchsym_root', 'nifi_core', label='Foundation')
dot.edge('orchsym_root', 'iaa_bundle', label='Extends')
dot.edge('orchsym_root', 'filter_bundle', label='Extends')
dot.edge('orchsym_root', 'config_bundle', label='Extends')

# Edges: NiFi Core to NAR Bundles (Supports)
dot.edge('nifi_core', 'aws_bundle', label='Supports')
dot.edge('nifi_core', 'azure_bundle', label='Supports')
dot.edge('nifi_core', 'gcp_bundle', label='Supports')
dot.edge('nifi_core', 'kafka_bundle', label='Supports')
dot.edge('nifi_core', 'spark_bundle', label='Supports')
dot.edge('nifi_core', 'storm_bundle', label='Supports')
dot.edge('nifi_core', 'hadoop_bundle', label='Supports')
dot.edge('nifi_core', 'mongo_bundle', label='Supports')
dot.edge('nifi_core', 'es_bundle', label='Supports')
dot.edge('nifi_core', 'cassandra_bundle', label='Supports')
dot.edge('nifi_core', 'mqtt_bundle', label='Supports')
dot.edge('nifi_core', 'rabbitmq_bundle', label='Supports')
dot.edge('nifi_core', 'jms_bundle', label='Supports')

# Edges: Orchsym Integration
dot.edge('orchsym_root', 'provenance_repo', label='Tracks')
dot.edge('orchsym_root', 'metrics_bundles', label='Ingests')
dot.edge('orchsym_root', 'nifi_toolkit', label='Utilizes')

# Edges: Infrastructure & DevOps
dot.edge('docker_env', 'nifi_core', label='Runs')
dot.edge('maven_build', 'docker_env', label='Builds')
dot.edge('jenkins_ci', 'maven_build', label='Triggers')

# Write the graph to a file
dot.render('orchsym_runtime_diagram', viewbox=0, comment='Generated Architectural View for Orchsym Runtime')