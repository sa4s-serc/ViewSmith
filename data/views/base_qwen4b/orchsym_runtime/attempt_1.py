import graphviz
from graphviz import Digraph

# Create a directed graph
dot = Digraph()

# Set the graph properties
dot.attr('node', shape='box', style='filled', fontname='Helvetica')
dot.attr('graph', rankdir='TB', bgcolor='white')

# Define the main components based on the Orchsym Runtime architecture
# Top Level: Orchsym Runtime (Main Container)
dot.node('orchsym_runtime', 'Orchsym Runtime', fillcolor='lightblue', label='Orchsym Runtime<br/>Main Container')

# Layer 1: Core Data Flow Orchestration Engine (NiFi)
dot.node('nifi_engine', 'Data Flow Orchestration Engine', fillcolor='lightgreen', label='Apache NiFi Engine<br/>Copy-on-Write (COW) Repository')

# Layer 2: OrchSym Proprietary Extensions
dot.node('iaa_providers', 'IAA Providers', fillcolor='lightyellow', label='nifi-orchsym-iaa-providers-bundle<br/>Identity & Access Assurance')
dot.node('filter_bundle', 'Dynamic Filtering', fillcolor='lightyellow', label='orchsym-filter-bundle<br/>Runtime Policies')
dot.node('config_bundle', 'Config Injection', fillcolor='lightyellow', label='orchsym-config-bundle<br/>Dynamic Properties')

# Layer 3: NAR Bundles (Extensive Integration)
# Cloud Providers
dot.node('aws_bundle', 'AWS Bundle', fillcolor='lightcoral', label='AWS Bundle<br/>S3, VMs, Lambda')
dot.node('azure_bundle', 'Azure Bundle', fillcolor='lightcoral', label='Azure Bundle<br/>VMs, Storage')
dot.node('gcp_bundle', 'GCP Bundle', fillcolor='lightcoral', label='GCP Bundle<br/>GCS, Compute')
# Big Data
dot.node('kafka_bundle', 'Kafka Bundle', fillcolor='lightcyan', label='Kafka Bundle<br/>Apache Kafka 0.8–1.0+')
dot.node('spark_bundle', 'Spark Bundle', fillcolor='lightcyan', label='Spark Bundle<br/>Apache Spark')
dot.node('hadoop_bundle', 'Hadoop Bundle', fillcolor='lightcyan', label='Hadoop Bundle<br/>HDFS, Hive, HBase')
# Databases
dot.node('mongo_bundle', 'MongoDB Bundle', fillcolor='lightcyan', label='MongoDB Bundle')
dot.node('es_bundle', 'Elasticsearch Bundle', fillcolor='lightcyan', label='Elasticsearch/Solr Bundle')
dot.node('cassandra_bundle', 'Cassandra Bundle', fillcolor='lightcyan', label='Cassandra Bundle')
# Protocols
dot.node('mqtt_bundle', 'MQTT Bundle', fillcolor='lightgray', label='MQTT Bundle')
dot.node('rabbitmq_bundle', 'RabbitMQ Bundle', fillcolor='lightgray', label='AMQP/RabbitMQ Bundle')
dot.node('jms_bundle', 'JMS Bundle', fillcolor='lightgray', label='JMS Bundle')

# Layer 4: Observability, Monitoring & Tooling
dot.node('provenance_repo', 'Provenance Repository', fillcolor='orange', label='Write-Ahead Log (WAL)<br/>Provenance & Lineage')
dot.node('metrics_bundles', 'Metrics Bundles', fillcolor='orange', label='Datadog, Splunk, Prometheus')
dot.node('nifi_toolkit', 'NiFi Toolkit', fillcolor='orange', label='nifi-toolkit<br/>Flow Analyzer, TLS Provisioner, Encrypt-Config')

# Edges: Relationships and Flows
dot.edge('orchsym_runtime', 'nifi_engine', style='dashed', label='Contains')
dot.edge('orchsym_runtime', 'iaa_providers', style='dashed', label='Extends')
dot.edge('orchsym_runtime', 'filter_bundle', style='dashed', label='Extends')
dot.edge('orchsym_runtime', 'config_bundle', style='dashed', label='Extends')

dot.edge('nifi_engine', 'aws_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'azure_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'gcp_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'kafka_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'spark_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'hadoop_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'mongo_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'es_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'cassandra_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'mqtt_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'rabbitmq_bundle', style='dashed', label='Supports')
dot.edge('nifi_engine', 'jms_bundle', style='dashed', label='Supports')

dot.edge('orchsym_runtime', 'provenance_repo', style='dashed', label='Tracks')
dot.edge('orchsym_runtime', 'metrics_bundles', style='dashed', label='Ingests Metrics')
dot.edge('orchsym_runtime', 'nifi_toolkit', style='dashed', label='Utilizes')

# Legend
legend = Digraph()
legend.attr('node', shape='box', style='filled')
legend.node('legend_node1', 'Orchsym Runtime (Container)', fillcolor='lightblue')
legend.node('legend_node2', 'NiFi Core Engine', fillcolor='lightgreen')
legend.node('legend_node3', 'OrchSym Extensions', fillcolor='lightyellow')
legend.node('legend_node4', 'NAR Bundles', fillcolor='lightcyan')
legend.node('legend_node5', 'Observability', fillcolor='orange')
legend.node('edge1', 'Relationships', style='dashed')
legend.node('edge2', 'Contains/Supports', style='dashed')
dot.subgraph('cluster_legend') {
    label='Legend'
    legend_node1 = Dot('legend_node1', style='filled', fillcolor='lightblue', label='Orchsym Runtime\n(Container)\n')
    legend_node2 = Dot('legend_node2', style='filled', fillcolor='lightgreen', label='NiFi Core\n(Engine)\n')
    legend_node3 = Dot('legend_node3', style='filled', fillcolor='lightyellow', label='OrchSym\n(Extensions)\n')
    legend_node4 = Dot('legend_node4', style='filled', fillcolor='lightcyan', label='NAR Bundles\n(Integrations)\n')
    legend_node5 = Dot('legend_node5', style='filled', fillcolor='orange', label='Observability\n(Monitoring)\n')
    legend_node1.attr(labelbox=True)
    legend_node2.attr(labelbox=True)
    legend_node3.attr(labelbox=True)
    legend_node4.attr(labelbox=True)
    legend_node5.attr(labelbox=True)
}

dot.subgraph('cluster_legend') {
    label='Legend'
    legend_node1 = Dot('legend_node1', style='filled', fillcolor='lightblue', label='Orchsym Runtime\n(Container)\n')
    legend_node2 = Dot('legend_node2', style='filled', fillcolor='lightgreen', label='NiFi Core\n(Engine)\n')
    legend_node3 = Dot('legend_node3', style='filled', fillcolor='lightyellow', label='OrchSym\n(Extensions)\n')
    legend_node4 = Dot('legend_node4', style='filled', fillcolor='lightcyan', label='NAR Bundles\n(Integrations)\n')
    legend_node5 = Dot('legend_node5', style='filled', fillcolor='orange', label='Observability\n(Monitoring)\n')
    legend_node1.attr(labelbox=True)
    legend_node2.attr(labelbox=True)
    legend_node3.attr(labelbox=True)
    legend_node4.attr(labelbox=True)
    legend_node5.attr(labelbox=True)
}

# Write the graph to a file
dot.render('orchsym_runtime_diagram', viewbox=0, comment='Generated Architectural View for Orchsym Runtime')