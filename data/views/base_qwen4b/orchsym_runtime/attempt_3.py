import graphviz
from graphviz import Digraph

# Create a directed graph
dot = Digraph()

# Set the graph properties
dot.attr('graph', rankdir='TB', compound='true', bgcolor='white', label='Orchsym Runtime Architecture View', fontsize='16')
dot.attr('node', shape='box', style='filled', fontname='Helvetica', fontcolor='black')
dot.attr('edge', fontname='Helvetica', fontcolor='black')

# Root Layer: Orchsym Runtime (Container)
dot.node('orchsym_root', 'Orchsym Runtime', fillcolor='#E1F5FE', fontcolor='black')

# Layer 2: Core NiFi Engine
dot.node('nifi_core', 'Data Flow Orchestration Engine', fillcolor='#C8E6C9', fontcolor='black')
dot.node('nifi_core', 'Data Flow Orchestration Engine', fillcolor='#C8E6C9', fontcolor='black', label='Apache NiFi<br/>Copy-on-Write (COW)<br/>Distributed Caches<br/>Expression Language (EL)')

# Layer 3: OrchSym Proprietary Extensions
dot.node('orchsym_iaa', 'OrchSym IAA Providers', fillcolor='#FFF9C4', fontcolor='black', label='nifi-orchsym-iaa-providers-bundle<br/>Identity & Access Assurance')
dot.node('orchsym_filter', 'Dynamic Filtering', fillcolor='#FFF9C4', fontcolor='black', label='orchsym-filter-bundle<br/>Runtime Policy Filtering')
dot.node('orchsym_config', 'Config Injection', fillcolor='#FFF9C4', fontcolor='black', label='orchsym-config-bundle<br/>Dynamic Env Injection')

# Layer 4: NAR Bundles (Integration Ecosystem)
# Cloud Providers
dot.node('aws_bundle', 'AWS Bundle', fillcolor='#FFCDD2', fontcolor='black', label='AWS<br/>S3, VMs, Lambda')
dot.node('azure_bundle', 'Azure Bundle', fillcolor='#FFCDD2', fontcolor='black', label='Azure<br/>VMs, Storage')
dot.node('gcp_bundle', 'GCP Bundle', fillcolor='#FFCDD2', fontcolor='black', label='GCP<br/>GCS, Compute')
# Big Data & Streaming
dot.node('kafka_bundle', 'Kafka Bundle', fillcolor='#E1BEE7', fontcolor='black', label='Kafka 0.8–1.0+')
dot.node('spark_bundle', 'Spark Bundle', fillcolor='#E1BEE7', fontcolor='black', label='Apache Spark')
dot.node('storm_bundle', 'Storm Bundle', fillcolor='#E1BEE7', fontcolor='black', label='Apache Storm')
dot.node('hadoop_bundle', 'Hadoop Bundle', fillcolor='#E1BEE7', fontcolor='black', label='HDFS, Hive, HBase')
# Databases & Storage
dot.node('mongo_bundle', 'MongoDB Bundle', fillcolor='#E1BEE7', fontcolor='black', label='MongoDB')
dot.node('es_bundle', 'Elasticsearch Bundle', fillcolor='#E1BEE7', fontcolor='black', label='Elasticsearch/Solr')
dot.node('cassandra_bundle', 'Cassandra Bundle', fillcolor='#E1BEE7', fontcolor='black', label='Cassandra')
# Protocols
dot.node('mqtt_bundle', 'MQTT Bundle', fillcolor='#BBDEFB', fontcolor='black', label='MQTT')
dot.node('rabbitmq_bundle', 'RabbitMQ Bundle', fillcolor='#BBDEFB', fontcolor='black', label='AMQP/RabbitMQ')
dot.node('jms_bundle', 'JMS Bundle', fillcolor='#BBDEFB', fontcolor='black', label='JMS')

# Layer 5: Observability, Monitoring & Tooling
dot.node('provenance_repo', 'Provenance Repository', fillcolor='#FFCCBC', fontcolor='black', label='Write-Ahead Log (WAL)<br/>Lineage & Audit')
dot.node('metrics_bundles', 'Metrics Bundles', fillcolor='#FFCCBC', fontcolor='black', label='Datadog, Splunk, Prometheus')
dot.node('nifi_toolkit', 'NiFi Toolkit', fillcolor='#FFCCBC', fontcolor='black', label='Flow Analyzer<br/>TLS Provisioner<br/>Encrypt Manager')

# Layer 6: Infrastructure & DevOps
dot.node('docker_env', 'Docker Environment', fillcolor='#C8E6C9', fontcolor='black', label='Containerized<br/>Infrastructure-as-Code')
dot.node('maven_build', 'Maven Build', fillcolor='#C8E6C9', fontcolor='black', label='PGP Signed Artifacts<br/>NAR Bundles')
dot.node('jenkins_ci', 'CI/CD Pipeline', fillcolor='#C8E6C9', fontcolor='black', label='Jenkins, AppVeyor')

# Edges: Core Relationships
dot.edge('orchsym_root', 'nifi_core', style='dashed', color='black', label='Foundation')
dot.edge('orchsym_root', 'orchsym_iaa', style='dashed', color='black', label='Extends')
dot.edge('orchsym_root', 'orchsym_filter', style='dashed', color='black', label='Extends')
dot.edge('orchsym_root', 'orchsym_config', style='dashed', color='black', label='Extends')

# Edges: NiFi Core to NAR Bundles (Supports)
dot.edge('nifi_core', 'aws_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'azure_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'gcp_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'kafka_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'spark_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'storm_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'hadoop_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'mongo_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'es_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'cassandra_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'mqtt_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'rabbitmq_bundle', style='dotted', color='gray', label='Supports')
dot.edge('nifi_core', 'jms_bundle', style='dotted', color='gray', label='Supports')

# Edges: OrchSym Integration
dot.edge('orchsym_root', 'provenance_repo', style='dashed', color='black', label='Tracks')
dot.edge('orchsym_root', 'metrics_bundles', style='dashed', color='black', label='Ingests')
dot.edge('orchsym_root', 'nifi_toolkit', style='dashed', color='black', label='Utilizes')

# Edges: Infrastructure & DevOps
dot.edge('jenkins_ci', 'maven_build', label='Triggers Builds')
dot.edge('maven_build', 'docker_env', label='Produces Images')
dot.edge('docker_env', 'nifi_core', label='Runs Container')

# Write the graph to a file
dot.render('orchsym_runtime_diagram', viewbox=0, comment='Generated Architectural View for Orchsym Runtime')