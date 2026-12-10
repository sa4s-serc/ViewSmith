import plantuml
from plantuml import PlantUML

artifact = r'''
@startuml BenchmarkAI Architecture
left to right direction
skinparam backgroundColor white
skinparam nodeMargin 20
skinparam packageStyle rectangle
skinparam classFontSize 11
skinparam packageFontSize 12
skinparam noteFontSize 9

title Benchmark AI (Anubis) - Client-Server, Event-Driven ML Benchmark Pipeline

' Legend
legend right
  |= Legend |
  | #LightBlue | Client / Tooling |
  | #LightGreen | Backend Services |
  | #LightYellow | Kafka Topics (Event Backbone) |
  | #LightCoral | Kubernetes / Compute |
  | #LightGray | AWS Infrastructure |
endlegend

' === Client / Tooling Layer ===
package "Client Tooling" as Client {
    artifact "anubis CLI\n(bash + client-lib Python)" as anubis
    artifact "client-lib\nbenchmarkai.emit() metrics" as clientlib
    artifact "blackbox-tests\n(e2e suite)" as blackbox
}

' === Backend Services Layer ===
package "Backend Services" as Backend {
    package "BFF (Clojure/HTTP)" as BFF {
        artifact "bai-bff\nPOST /api/job/descriptor\nGET /api/job/:id/:action?since=\ncancel /ready /lively probes" as bai_bff
        database "DynamoDB\nstatus/store indexing" as dynamo
        artifact "In-memory eventbus\ntopic allowlist" as eventbus
    }
    artifact "fetcher-dispatcher\nZooKeeper locks / download coordination" as dispatcher
    artifact "fetcher-job\n(worker) HTTP/S3 downloader" as fetcherjob
    artifact "SizeEstimator\n(HTTP HEAD / S3 listing)" as sizeestimator
    artifact "transpiler +\nJinja2 templates" as transpiler
    artifact "watcher\nK8s/SageMaker job poller\n3-phase status inference" as watcher
    artifact "sm-executor\nSageMaker variant\nTF/MXNet estimators" as smexecutor
    artifact "metrics-extractor\npod log parser" as metricsextractor
    artifact "metrics-pusher\nFIFO reader" as metricspusher
    artifact "cloudwatch-exporter\nKafka -> put_metric_data" as cwexporter
    artifact "job-status-trigger\nK8s watcher -> shell cmd" as jst
}

' === Kafka Topics ===
package "Kafka Backbone (MSK)" as Kafka {
    queue "CMD_SUBMIT" as cmdsubmit
    queue "CMD_RETURN" as cmdreturn
    queue "BAI_APP_FETCHER" as bai_fetch
    queue "BAI_APP_EXECUTOR" as bai_exec
    queue "BAI_APP_STATUS" as bai_status
    queue "BAI_METRICS" as bai_metrics
}

' === Kubernetes / Compute ===
package "Kubernetes / Compute (EKS)" as K8s {
    artifact "single_node strategy\nJob" as single
    artifact "horovod strategy\nKubeflow MPIJob" as horovod
    artifact "inference strategy\nJob + Service + lock-job" as inference
    artifact "scheduled strategy\nCronJob" as cronjob
    artifact "puller init-container\nS3 downloader" as puller
    artifact "benchmarkai/puller\ninit-container" as bpuller
    artifact "metrics sidecars\n(emptyDir fifo IPC)" as sidecar
    node "Kubeflow" as kubeflow
}

' === AWS Infrastructure ===
package "AWS Infrastructure" as AWS {
    storage "S3\n(data / scripts)" as s3
    database "DynamoDB" as ddb
    artifact "ZooKeeper\nephemeral nodes" as zk
    artifact "Elasticsearch" as es
    artifact "CloudWatch dashboards" as cwatch
    artifact "Terraform / kustomize\n(devo/local/mock-infra/prod)" as terraform
}

' === Relationships ===
' Client -> BFF
anubis --> bai_bff
clientlib ..> bai_bff : X-Service-Version handshake
blackbox ..> bai_bff : expected visit sequence
blackbox ..> bai_bff : generator_status_messages

' BFF <-> Kafka
bai_bff --> cmdsubmit : POST descriptor
bai_bff <--> bai_fetch : submit flow
bai_bff <--> bai_metrics : metrics
bai_bff --> cmdreturn : return/results

' Backend service pipeline
bai_bff --> dispatcher : orchestrates downloads
dispatcher --> fetcherjob : download task
dispatcher --> sizeestimator : preflight sizing
dispatcher --> transpiler : descriptor -> manifests
transpiler --> watcher : K8s resources
watcher --> fetcherjob : job lifecycle
watcher --> smexecutor : sageMaker path
smexecutor --> s3 : TF/MXNet estimators

' Kafka backbone flow
cmdsubmit --> bai_bff : submit
bai_fetch --> fetcherjob : download events
fetcherjob --> bai_bff : completion
bai_exec --> watcher : executor events
watcher --> bai_status : status events

' Metrics pipeline
metricspusher --> bai_metrics : emit()
cwexporter --> bai_metrics : put_metric_data
metricsextractor --> metricspusher : parsed logs
metricsextractor --> watcher : pod logs

' Compute
transpiler --> single : single_node Job
transpiler --> horovod : horovod MPIJob
transpiler --> inference : inference setup
transpiler --> cronjob : scheduled CronJob
puller --> s3 : download data/scripts
bpuller --> s3 : stage into subPaths
sidecar ..> puller : fifo IPC
jst --> watcher : trigger states

' AWS infra
s3 --> fetcherjob : download source
s3 --> puller : download source
s3 --> transpiler : script exchange
zk --> dispatcher : DistributedRWLockManager
dynamo --> bai_bff : status/store index
ddb --> bai_bff : DynamoDB indexing
dynamo --> eventbus : eventbus index

' Deployment
terraform --> K8s : overlays
terraform --> AWS : provision
terraform --> bai_bff : deploy

@enduml
'''

plantuml = PlantUML(url="https://www.plantuml.com/plantuml")
result = plantuml.build(artifact)
print(result[0])
with open("benchmark_ai_architecture.puml", "w") as f:
    f.write(artifact)
print("PlantUML diagram generated successfully")