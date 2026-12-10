from diagrams import Diagram, Edge
from diagrams.onprem.network import Internet
from diagrams.onprem.security import Boundary
from diagrams.onprem.network import Router
from diagrams.onprem.network import Switch
from diagrams.generic.device import Laptop
from diagrams.generic.device import Tablet
from diagrams.generic.blank import Blank
from diagrams.programming.language import C
from diagrams.programming.framework import NodeJS
from diagrams.onprem.database import MariaDB
from diagrams.onprem.analytics import Grafana
from diagrams.saas import Slack
from diagrams.generic.blank import Blank as Blank2
from diagrams.aws.iot import Iot
from diagrams.aws.compute import Lambda
from diagrams.aws.network import IoT
from diagrams.aws.network import IotGateway
from diagrams.aws.analytics import Kinesis
from diagrams.gcp.compute import ComputeEngine
from diagrams.gcp.network import CloudLoadBalancing
from diagrams.gcp.storage import CloudSQL
from diagrams.azure.compute import VM
from diagrams.azure.network import AppGateway
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.iot import IotHub
from diagrams.oci.network import Vcn
from diagrams.oci.compute import VM
from diagrams.oci.database import AutonomousDatabase
from diagrams.azure.iot import TimeSeriesInsights
from diagrams.ibm.infrastructure import EdgeServices
from diagrams.onprem.analytics import Sphinx
from diagrams.onprem.network import Nginx
from diagrams.onprem.container import Docker
from diagrams.onprem.compute import Server
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.analytics import Airflow
from diagrams.onprem.monitoring import Sentry
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.analytics import OpenSearch
from diagrams.aws.network import CloudFront
from diagrams.aws.compute import EC2
from diagrams.aws.storage import S3
from diagrams.aws.iot import FreeRTOS
from diagrams.aws.iot import IotDeviceDefender
from diagrams.aws.iot import IotBus
from diagrams.alibabacloud.compute import ECS
from diagrams.onprem.compute import Kubernetes
from diagrams.onprem.container import Docker as Docker2
from diagrams.onprem.container import Kubernetes as Kubernetes2
from diagrams.onprem.network import Ingress
from diagrams.onprem.container import Pod
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.security import Vault
from diagrams.onprem.compute import KubernetesCluster
from diagrams.onprem.monitoring import Grafana as Grafana2
from diagrams.onprem.analytics import Prometheus as Prometheus2
from diagrams.onprem.network import Consul
from diagrams.onprem.container import Istio
from diagrams.onprem.container import Linkerd
from diagrams.onprem.container import Helm
from diagrams.onprem.network import Envoy
from diagrams.onprem.network import Kong
from diagrams.onprem.network import Traefik
from diagrams.onprem.network import HAProxy
from diagrams.onprem.network import Ambassador
from diagrams.onprem.network import Ocelot
from diagrams.onprem.network import Zookeeper
from diagrams.onprem.network import Kafka as Kafka2
from diagrams.onprem.network import RabbitMQ as RabbitMQ2
from diagrams.onprem.network import NATS
from diagrams.onprem.network import Pulsar
from diagrams.onprem.network import Memcached
from diagrams.onprem.network import Redis
from diagrams.onprem.database import MongoDB
from diagrams.onprem.database import Cassandra
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.database import MySQL
from diagrams.onprem.database import CouchDB
from diagrams.onprem.database import Oracle
from diagrams.onprem.database import SQLServer
from diagrams.onprem.analytics import ElasticSearch
from diagrams.onprem.analytics import Logstash
from diagrams.onprem.analytics import Fluentd
from diagrams.onprem.analytics import FluentBit
from diagrams.onprem.analytics import Vector
from diagrams.onprem.analytics import Mimir
from diagrams.onprem.analytics import Thanos
from diagrams.onprem.analytics import Loki
from diagrams.onprem.analytics import Kibana
from diagrams.onprem.analytics import Druid
from diagrams.onprem.analytics import Presto
from diagrams.onprem.analytics import Trino
from diagrams.onprem.analytics import Superset
from diagrams.onprem.analytics import Metabase
from diagrams.onprem.analytics import Tableau
from diagrams.onprem.analytics import Zabbix
from diagrams.onprem.analytics import Nagios
from diagrams.onprem.analytics import Datadog
from diagrams.onprem.analytics import NewRelic
from diagrams.onprem.analytics import Sentry as Sentry2
from diagrams.onprem.analytics import Grafana as Grafana3
from diagrams.onprem.analytics import Prometheus as Prometheus3
from diagrams.onprem.security import Boundary as Boundary2
from diagrams.onprem.network import Internet as Internet2
from diagrams.onprem.network import Router as Router2
from diagrams.onprem.network import Switch as Switch2
from diagrams.onprem.compute import EC2 as EC2Server
from diagrams.onprem.compute import KubernetesCluster as K8sCluster
from diagrams.onprem.vcs import Git as Git2
from diagrams.onprem.vcs import Github
from diagrams.onprem.vcs import Gitlab as Gitlab2
from diagrams.onprem.vcs import Bitbucket
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.ci import TravisCI
from diagrams.onprem.ci import Teamcity
from diagrams.onprem.ci import CircleCI
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.analytics import Airflow as Airflow2
from diagrams.onprem.analytics import Prefect
from diagrams.onprem.analytics import Luigi
from diagrams.onprem.analytics import Dagster
from diagrams.onprem.analytics import Argo
from diagrams.onprem.analytics import ArgoCD
from diagrams.onprem.analytics import Tekton
from diagrams.onprem.analytics import CI
from diagrams.onprem.analytics import DataPipeline
from diagrams.onprem.analytics import ETL
from diagrams.onprem.analytics import ELT
from diagrams.onprem.analytics import StreamProcessing
from diagrams.onprem.analytics import Spark
from diagrams.onprem.analytics import Flink
from diagrams.onprem.analytics import Airflow as Airflow3
from diagrams.onprem.analytics import Prefect as Prefect2
from diagrams.onprem.analytics import Luigi as Luigi2
from diagrams.onprem.analytics import Dagster as Dagster2
from diagrams.onprem.analytics import Argo as Argo2
from diagrams.onprem.analytics import ArgoCD as ArgoCD2
from diagrams.onprem.analytics import Tekton as Tekton2
from diagrams.onprem.analytics import CI as CI2
from diagrams.onprem.analytics import DataPipeline as DataPipeline2
from diagrams.onprem.analytics import ETL as ETL2
from diagrams.onprem.analytics import ELT as ELT2
from diagrams.onprem.analytics import StreamProcessing as StreamProcessing2
from diagrams.onprem.analytics import Spark as Spark2
from diagrams.onprem.analytics import Flink as Flink2
from diagrams.onprem.analytics import Kafka as Kafka3
from diagrams.onprem.analytics import Pulsar as Pulsar2
from diagrams.onprem.analytics import Druid as Druid2
from diagrams.onprem.analytics import Presto as Presto2
from diagrams.onprem.analytics import Trino as Trino2
from diagrams.onprem.analytics import Superset as Superset2
from diagrams.onprem.analytics import Metabase as Metabase2
from diagrams.onprem.analytics import Tableau as Tableau2
from diagrams.onprem.analytics import Kibana as Kibana2
from diagrams.onprem.analytics import Grafana as Grafana4
from diagrams.onprem.analytics import Prometheus as Prometheus4
from diagrams.onprem.analytics import Zabbix as Zabbix2
from diagrams.onprem.analytics import Nagios as Nagios2
from diagrams.onprem.analytics import Datadog as Datadog2
from diagrams.onprem.analytics import NewRelic as NewRelic2
from diagrams.onprem.analytics import Sentry as Sentry3
from diagrams.onprem.analytics import Logstash as Logstash2
from diagrams.onprem.analytics import Fluentd as Fluentd2
from diagrams.onprem.analytics import FluentBit as FluentBit2
from diagrams.onprem.analytics import Vector as Vector2
from diagrams.onprem.analytics import Mimir as Mimir2
from diagrams.onprem.analytics import Thanos as Thanos2
from diagrams.onprem.analytics import Loki as Loki2
from diagrams.onprem.analytics import OpenSearch as OpenSearch2
from diagrams.onprem.analytics import Elasticsearch as Elasticsearch2
from diagrams.onprem.analytics import Kibana as Kibana3
from diagrams.onprem.analytics import Druid as Druid3
from diagrams.onprem.analytics import Presto as Presto3
from diagrams.onprem.analytics import Trino as Trino3
from diagrams.onprem.analytics import Superset as Superset3
from diagrams.onprem.analytics import Metabase as Metabase3
from diagrams.onprem.analytics import Tableau as Tableau3
from diagrams.onprem.analytics import Kafka as Kafka4
from diagrams.onprem.analytics import Spark as Spark3
from diagrams.onprem.analytics import Flink as Flink3
from diagrams.onprem.analytics import Airflow as Airflow4
from diagrams.onprem.analytics import Prefect as Prefect3
from diagrams.onprem.analytics import Luigi as Luigi3
from diagrams.onprem.analytics import Dagster as Dagster3
from diagrams.onprem.analytics import Argo as Argo3
from diagrams.onprem.analytics import ArgoCD as ArgoCD3
from diagrams.onprem.analytics import Tekton as Tekton3
from diagrams.onprem.analytics import CI as CI3
from diagrams.onprem.analytics import DataPipeline as DataPipeline3
from diagrams.onprem.analytics import ETL as ETL3
from diagrams.onprem.analytics import ELT as ELT3
from diagrams.onprem.analytics import StreamProcessing as StreamProcessing3
from diagrams.onprem.analytics import Spark as Spark4
from diagrams.onprem.analytics import Flink as Flink4
from diagrams.onprem.analytics import Kafka as Kafka5
from diagrams.onprem.analytics import Pulsar as Pulsar3
from diagrams.onprem.analytics import Druid as Druid4
from diagrams.onprem.analytics import Presto as Presto4
from diagrams.onprem.analytics import Trino as Trino4
from diagrams.onprem.analytics import Superset as Superset4
from diagrams.onprem.analytics import Metabase as Metabase4
from diagrams.onprem.analytics import Tableau as Tableau4
from diagrams.onprem.analytics import Kibana as Kibana4
from diagrams.onprem.analytics import Grafana as Grafana5
from diagrams.onprem.analytics import Prometheus as Prometheus5
from diagrams.onprem.analytics import Zabbix as Zabbix3
from diagrams.onprem.analytics import Nagios as Nagios3
from diagrams.onprem.analytics import Datadog as Datadog3
from diagrams.onprem.analytics import NewRelic as NewRelic3
from diagrams.onprem.analytics import Sentry as Sentry4
from diagrams.onprem.analytics import Logstash as Logstash3
from diagrams.onprem.analytics import Fluentd as Fluentd3
from diagrams.onprem.analytics import FluentBit as FluentBit3
from diagrams.onprem.analytics import Vector as Vector3
from diagrams.onprem.analytics import Mimir as Mimir3
from diagrams.onprem.analytics import Thanos as Thanos3
from diagrams.onprem.analytics import Loki as Loki3
from diagrams.onprem.analytics import OpenSearch as OpenSearch3
from diagrams.onprem.analytics import Elasticsearch as Elasticsearch3
from diagrams.onprem.analytics import Kibana as Kibana5
from diagrams.onprem.analytics import Druid as Druid5
from diagrams.onprem.analytics import Presto as Presto5
from diagrams.onprem.analytics import Trino as Trino5
from diagrams.onprem.analytics import Superset as Superset5
from diagrams.onprem.analytics import Metabase as Metabase5
from diagrams.onprem.analytics import Tableau as Tableau5
from diagrams.onprem.analytics import Kafka as Kafka6
from diagrams.onprem.analytics import Spark as Spark5
from diagrams.onprem.analytics import Flink as Flink5
from diagrams.onprem.analytics import Airflow as Airflow5
from diagrams.onprem.analytics import Prefect as Prefect4
from diagrams.onprem.analytics import Luigi as Luigi4
from diagrams.onprem.analytics import Dagster as Dagster4
from diagrams.onprem.analytics import Argo as Argo4
from diagrams.onprem.analytics import ArgoCD as ArgoCD4
from diagrams.onprem.analytics import Tekton as Tekton4
from diagrams.onprem.analytics import CI as CI4
from diagrams.onprem.analytics import DataPipeline as DataPipeline4
from diagrams.onprem.analytics import ETL as ETL4
from diagrams.onprem.analytics import ELT as ELT4
from diagrams.onprem.analytics import StreamProcessing as StreamProcessing4
from diagrams.onprem.analytics import Spark as Spark6
from diagrams.onprem.analytics import Flink as Flink6
from diagrams.onprem.analytics import Kafka as Kafka7
from diagrams.onprem.analytics import Pulsar as Pulsar4
from diagrams.onprem.analytics import Druid as Druid6
from diagrams.onprem.analytics import Presto as Presto6
from diagrams.onprem.analytics import Trino as Trino6
from diagrams.onprem.analytics import Superset as Superset6
from diagrams.onprem.analytics import Metabase as Metabase6
from diagrams.onprem.analytics import Tableau as Tableau6
from diagrams.onprem.analytics import Kibana as Kibana6
from diagrams.onprem.analytics import Grafana as Grafana6
from diagrams.onprem.analytics import Prometheus as Prometheus6
from diagrams.onprem.analytics import Zabbix as Zabbix4
from diagrams.onprem.analytics import Nagios as Nagios4
from diagrams.onprem.analytics import Datadog as Datadog4
from diagrams.onprem.analytics import NewRelic as NewRelic4
from diagrams.onprem.analytics import Sentry as Sentry5
from diagrams.onprem.analytics import Logstash as Logstash4
from diagrams.onprem.analytics import Fluentd as Fluentd4
from diagrams.onprem.analytics import FluentBit as FluentBit4
from diagrams.onprem.analytics import Vector as Vector4
from diagrams.onprem.analytics import Mimir as Mimir4
from diagrams.onprem.analytics import Thanos as Thanos4
from diagrams.onprem.analytics import Loki as Loki4
from diagrams.onprem.analytics import OpenSearch as OpenSearch4
from diagrams.onprem.analytics import Elasticsearch as Elasticsearch4
from diagrams.onprem.analytics import Kibana as Kibana7
from diagrams.onprem.analytics import Druid as Druid7
from diagrams.onprem.analytics import Presto as Presto7
from diagrams.onprem.analytics import Trino as Trino7
from diagrams.onprem.analytics import Superset as Superset7
from diagrams.onprem.analytics import Metabase as Metabase7
from diagrams.onprem.analytics import Tableau as Tableau7
from diagrams.onprem.analytics import Kafka as Kafka8
from diagrams.onprem.analytics import Spark as Spark7
from diagrams.onprem.analytics import Flink as Flink7
from diagrams.onprem.analytics import Airflow as Airflow6
from diagrams.onprem.analytics import Prefect as Prefect5
from diagrams.onprem.analytics import Luigi as Luigi5
from diagrams.onprem.analytics import Dagster as Dagster5
from diagrams.onprem.analytics import Argo as Argo5
from diagrams.onprem.analytics import ArgoCD as ArgoCD5
from diagrams.onprem.analytics import Tekton as Tekton5
from diagrams.onprem.analytics import CI as CI5
from diagrams.onprem.analytics import DataPipeline as DataPipeline5
from diagrams.onprem.analytics import ETL as ETL5
from diagrams.onprem.analytics import ELT as ELT5
from diagrams.onprem.analytics import StreamProcessing as StreamProcessing5
from diagrams.onprem.analytics import Spark as Spark8
from diagrams.onprem.analytics import Flink as Flink8
from diagrams.onprem.analytics import Kafka as Kafka9
from diagrams.onprem.analytics import Pulsar as Pulsar5
from diagrams.onprem.analytics import Druid as Druid8
from diagrams.onprem.analytics import Presto as Presto8
from diagrams.onprem.analytics import Trino as Trino8
from diagrams.onprem.analytics import Superset as Superset8
from diagrams.onprem.analytics import Metabase as Metabase8
from diagrams.onprem.analytics import Tableau as Tableau8
from diagrams.onprem.analytics import Kibana as Kibana8
from diagrams.onprem.analytics import Grafana as Grafana7
from diagrams.onprem.analytics import Prometheus as Prometheus7
from diagrams.onprem.analytics import Zabbix as Zabbix5
from diagrams.onprem.analytics import Nagios as Nagios5
from diagrams.onprem.analytics import Datadog as Datadog5
from diagrams.onprem.analytics import NewRelic as NewRelic5
from diagrams.onprem.analytics import Sentry as Sentry6
from diagrams.onprem.analytics import Logstash as Logstash5
from diagrams.onprem.analytics import Fluentd as Fluentd5
from diagrams.onprem.analytics import FluentBit as FluentBit5
from diagrams.onprem.analytics import Vector as Vector5
from diagrams.onprem.analytics import Mimir as Mimir5
from diagrams.onprem.analytics import Thanos as Thanos5
from diagrams.onprem.analytics import Loki as Loki5
from diagrams.onprem.analytics import OpenSearch as OpenSearch5
from diagrams.onprem.analytics import Elasticsearch as Elasticsearch5
from diagrams.onprem.analytics import Kibana as Kibana9
from diagrams.onprem.analytics import Druid as Druid9
from diagrams.onprem.analytics import Presto as Presto9
from diagrams.onprem.analytics import Trino as Trino9
from diagrams.onprem.analytics import Superset as Superset9
from diagrams.onprem.analytics import Metabase as Metabase9
from diagrams.onprem.analytics import Tableau as Tableau9
from diagrams.onprem.analytics import Kibana as Kibana10
from diagrams.onprem.analytics import Grafana as Grafana8
from diagrams.onprem.analytics import Prometheus as Prometheus8
from diagrams.onprem.analytics import Zabbix as Zabbix6
from diagrams.onprem.analytics import Nagios as Nagios6
from diagrams.onprem.analytics import Datadog as Datadog6
from diagrams.onprem.analytics import NewRelic as NewRelic6
from diagrams.onprem.analytics import Sentry as Sentry7
from diagrams.onprem.analytics import Logstash as Logstash6
from diagrams.onprem.analytics import Fluentd as Fluentd6
from diagrams.onprem.analytics import FluentBit as FluentBit6
from diagrams.onprem.analytics import Vector as Vector6
from diagrams.onprem.analytics import Mimir as Mimir6
from diagrams.onprem.analytics import Thanos as Thanos6
from diagrams.onprem.analytics import Loki as Loki6
from diagrams.onprem.analytics import OpenSearch as OpenSearch6
from diagrams.onprem.analytics import Elasticsearch as Elasticsearch6
from diagrams.onprem.analytics import Kibana as Kibana11