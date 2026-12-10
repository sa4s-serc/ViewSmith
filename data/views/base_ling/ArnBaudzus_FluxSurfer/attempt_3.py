from diagrams.aws.compute import EC2, EKS, ECS, Lambda, LambdaFunction
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, ELB
from diagrams.aws.storage import S3, EFS
from diagrams.aws.security import IAM, KMS, WAF
from diagrams.aws.ml import Sagemaker
from diagrams.k8s.controlplane import K8s, Kubelet, K8sPod, K8sService
from diagrams.programming.framework import Python
from diagrams.oci.database import RDS
from diagrams.aws.database import DynamoDB, RDSInstance
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.management import CloudWatch
from diagrams.aws.analytics import Kinesis
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import Python
from diagrams.gcp.compute import GKE
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.database import MongoDB
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import LoopLimit
from diagrams.onprem.inmemory import Memcached
from diagrams.onprem.network import Nginx, Envoy, Istio
from diagrams.onprem.queue import Kafka
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.logging import FluentBit, Loki
from diagrams.onprem.storage import Ceph, Glusterfs
from diagrams.onprem.auth import Oauth2Proxy, Oauth2
from diagrams.onprem.certificates import Let'sEncrypt
from diagrams.onprem.container import Docker, Containerd
from diagrams.onprem.database import PostgreSQL, MySQL, CockroachDB
from diagrams.onprem.tracing import Jaeger
from diagrams.oci.monitoring import Prometheus as OciPrometheus
from diagrams.aws.iot import IotAnalytics, IotCore, IotDeviceManagement
from diagrams.aws.ml import MachineLearning, Forecaster, FraudDetector
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ, EventBridge
from diagrams.aws.database import Aurora, RDSInstance, DynamoDB
from diagrams.aws.compute import EC2, EKS, ECS, Lambda, LambdaFunction
from diagrams.aws.security import IAM, KMS, WAF, Shield, Guardduty
from diagrams.aws.ml import Sagemaker, MachineLearning
from diagrams.k8s.controlplane import K8s, Kubelet, K8sPod, K8sService
from diagrams.programming.framework import Python
from diagrams.oci.database import RDS
from diagrams.aws.database import DynamoDB, RDSInstance
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.management import CloudWatch
from diagrams.aws.analytics import Kinesis
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import Python
from diagrams.gcp.compute import GKE
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.database import MongoDB
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import LoopLimit
from diagrams.onprem.inmemory import Memcached
from diagrams.onprem.network import Nginx, Envoy, Istio
from diagrams.onprem.queue import Kafka
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.logging import FluentBit, Loki
from diagrams.onprem.storage import Ceph, Glusterfs
from diagrams.onprem.auth import Oauth2Proxy, Oauth2
from diagrams.onprem.certificates import Let'sEncrypt
from diagrams.onprem.container import Docker, Containerd
from diagrams.onprem.database import PostgreSQL, MySQL, CockroachDB
from diagrams.onprem.tracing import Jaeger
from diagrams.oci.monitoring import Prometheus as OciPrometheus
from diagrams.aws.iot import IotAnalytics, IotCore, IotDeviceManagement
from diagrams.aws.ml import MachineLearning, Forecaster, FraudDetector
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ, EventBridge
from diagrams.aws.database import Aurora, RDSInstance, DynamoDB
from diagrams.aws.compute import EC2, EKS, ECS, Lambda, LambdaFunction
from diagrams.aws.security import IAM, KMS, WAF, Shield, Guardduty
from diagrams.aws.ml import Sagemaker, MachineLearning
from diagrams.k8s.controlplane import K8s, Kubelet, K8sPod, K8sService
from diagrams.programming.framework import Python
from diagrams.oci.database import RDS
from diagrams.aws.database import DynamoDB, RDSInstance
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.management import CloudWatch
from diagrams.aws.analytics import Kinesis
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import Python
from diagrams.gcp.compute import GKE
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.database import MongoDB
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import LoopLimit
from diagrams.onprem.inmemory import Memcached
from diagrams.onprem.network import Nginx, Envoy, Istio
from diagrams.onprem.queue import Kafka
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.logging import FluentBit, Loki
from diagrams.onprem.storage import Ceph, Glusterfs
from diagrams.onprem.auth import Oauth2Proxy, Oauth2
from diagrams.onprem.certificates import Let'sEncrypt
from diagrams.onprem.container import Docker, Containerd
from diagrams.onprem.database import PostgreSQL, MySQL, CockroachDB
from diagrams.onprem.tracing import Jaeger
from diagrams.oci.monitoring import Prometheus as OciPrometheus
from diagrams.aws.iot import IotAnalytics, IotCore, IotDeviceManagement
from diagrams.aws.ml import MachineLearning, Forecaster, FraudDetector
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ, EventBridge
from diagrams.aws.database import Aurora, RDSInstance, DynamoDB
from diagrams.aws.compute import EC2, EKS, ECS, Lambda, LambdaFunction
from diagrams.aws.security import IAM, KMS, WAF, Shield, Guardduty
from diagrams.aws.ml import Sagemaker, MachineLearning
from diagrams.k8s.controlplane import K8s, Kubelet, K8sPod, K8sService
from diagrams.programming.framework import Python
from diagrams.oci.database import RDS
from diagrams.aws.database import DynamoDB, RDSInstance
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.management import CloudWatch
from diagrams.aws.analytics import Kinesis
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import Python
from diagrams.gcp.compute import GKE
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.database import MongoDB
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import LoopLimit
from diagrams.onprem.inmemory import Memcached
from diagrams.onprem.network import Nginx, Envoy, Istio
from diagrams.onprem.queue import Kafka
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.logging import FluentBit, Loki
from diagrams.onprem.storage import Ceph, Glusterfs
from diagrams.onprem.auth import Oauth2Proxy, Oauth2
from diagrams.onprem.certificates import Let'sEncrypt
from diagrams.onprem.container import Docker, Containerd
from diagrams.onprem.database import PostgreSQL, MySQL, CockroachDB
from diagrams.onprem.tracing import Jaeger
from diagrams.oci.monitoring import Prometheus as OciPrometheus

# Architecture Diagram for FluxSurfer
# Using box and arrows style with graphviz

dot = """
digraph FluxSurfer {
    rankdir=TB;
    node [shape=box, style=filled, fontname="Helvetica", fontsize=10];
    edge [fontname="Helvetica", fontsize=9];

    // Core Simulation
    QuantumSystem [label="QuantumSystem\nCore Simulation Engine", fillcolor="#4A90D9", fontcolor="white", shape=box];
    Niveau [label="Niveau\nState Representation", fillcolor="#5B9BD5", fontcolor="white"];
    State [label="State\n(Discrete Quantum States)", fillcolor="#5B9BD5", fontcolor="white"];
    Edge [label="Edge\n(Transition Probabilities)", fillcolor="#5B9BD5", fontcolor="white"];

    // Solvers
    EulerForward [label="Euler Forward\n(Adaptive Stepwise)", fillcolor="#F4A460", fontcolor="white", shape=box];
    RichardsonSolver [label="Richardson Extrapolation\n(Adaptive Stepwidth)", fillcolor="#F4A460", fontcolor="white", shape=box];
    SingleStepScheme [label="SingleStepScheme\n(Strategy Pattern)", fillcolor="#F4A460", fontcolor="white", shape=box];

    // Parallel Processing
    Experiment [label="Experiment\n(Parallel Simulation Lifecycle)", fillcolor="#5B9BD5", fontcolor="white", shape=box];
    Worker [label="Worker Thread\n(Thread-safe Queue)", fillcolor="#87CEEB", fontcolor="black", shape=box];
    Mutex [label="Mutex\n(Shared Memory)", fillcolor="#87CEEB", fontcolor="black", shape=box];

    // Data Management
    GraphML [label="GraphML\n(Serialization)", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    CSV [label="CSV\n(Parameters & Data)", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    JSON [label="JSON\n(Experiment Params)", fillcolor="#A4C8E8", fontcolor="black", shape=box"];
    SparseMatrix [label="Sparse Matrix\n(arma::Mat)", fillcolor="#A4C8E8", fontcolor="black", shape=box];

    // Monte Carlo Wanderer
    MonteCarloWanderer [label="MonteCarloWanderer\n(Random Sampling)", fillcolor="#9B59B6", fontcolor="white", shape=box];

    // Python Tooling
    binaryNumberUtility [label="binaryNumberUtility\n(State ID Conversion)", fillcolor="#F4A460", fontcolor="white", shape=box];
    fileUtility [label="fileUtility\n(GraphML Parsing)", fillcolor="#F4A460", fontcolor="white", shape=box];
    plotChargeCurve [label="plotChargeCurve\n(Charge Curves)", fillcolor="#F4A460", fontcolor="white", shape=box];
    quantities [label="quantities\n(Particle Counts)", fillcolor="#F4A460", fontcolor="white", shape=box];
    menu [label="menu\n(Interactive Menu)", fillcolor="#F4A460", fontcolor="white", shape=box"];

    // External Libraries
    Armadillo [label="Armadillo\n(Linear Algebra)", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    jsoncpp [label="jsoncpp\n(JSON I/O)", fillcolor="#A4C8E8", fontcolor="black", shape=box];

    // Design Patterns
    Factory [label="Factory Pattern\n(QuantumSystem → State)", fillcolor="#F4A460", fontcolor="black", shape=box];
    Strategy [label="Strategy Pattern\n(SingleStepScheme)", fillcolor="#F4A460", fontcolor="black", shape=box];
    Threading [label="Threading Pattern\n(Worker Threads)", fillcolor="#F4A460", fontcolor="black", shape=box];
    Visitor [label="Visitor Pattern\n(getProbabilities())", fillcolor="#F4A460", fontcolor="black", shape=box];

    // C++ Core
    code/quantum_system_code [label="code/quantum_system_code.cpp\nQuantumSystem, Niveau, State, Edge", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    code/ode_solvers [label="code/ode_solvers.cpp\nSingleStepScheme, EulerForward, RichardsonSolver", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    code/parallel_processing [label="code/parallel_processing_code.cpp\nExperiment, Worker, Mutex", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    code/physicalFormulas [label="code/physicalFormulas.cpp\nFermi-Dirac Distribution", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    code/dataSet_and_Solver [label="code/dataSet_and_Solver.cpp\nSolver (Abstract Base)", fillcolor="#A4C8E8", fontcolor="black", shape=box];
    code/wanderer_code [label="code/wanderer_code.cpp\nMonteCarloWanderer", fillcolor="#A4C8E8", fontcolor="black", shape=box];

    // Python Tools
    tools/binaryNumberUtility [label="tools/binaryNumberUtility.py", fillcolor="#F4A460", fontcolor="white", shape=box];
    tools/fileUtility [label="tools/fileUtility.py", fillcolor="#F4A460", fontcolor="white", shape=box];
    tools/plotChargeCurve [label="tools/plotChargeCurve.py", fillcolor="#F4A460", fontcolor="white", shape=box];
    tools/quantities [label="tools/quantities.py", fillcolor="#F4A460", fontcolor="white", shape=box];
    tools/menu [label="tools/menu.py", fillcolor="#F4A460", fontcolor="white", shape=box];

    // Connections
    QuantumSystem -> Niveau [label="creates", color="#333333"];
    QuantumSystem -> State [label="defines", color="#333333"];
    QuantumSystem -> Edge [label="manages", color="#333333"];
    EulerForward -> SingleStepScheme [label="implements", color="#333333"];
    RichardsonSolver -> SingleStepScheme [label="implements", color="#333333"];
    Experiment -> Worker [label="spawns", color="#333333"];
    Experiment -> Mutex [label="uses", color="#333333"];
    Experiment -> GraphML [label="logs", color="#333333"];
    Experiment -> CSV [label="logs", color="#333333"];
    Experiment -> JSON [label="logs", color="#333333"];
    MonteCarloWanderer -> State [label="samples", color="#333333"];
    MonteCarloWanderer -> Edge [label="updates", color="#333333"];
    binaryNumberUtility -> State [label="converts", color="#333333"];
    fileUtility -> GraphML [label="parses", color="#333333"];
    plotChargeCurve -> GraphML [label="loads", color="#333333"];
    quantities -> GraphML [label="analyzes", color="#333333"];
    menu -> Experiment [label="controls", color="#333333"];
    code/quantum_system_code -> EulerForward [label="uses", color="#333333"];
    code/quantum_system_code -> RichardsonSolver [label="uses", color="#333333"];
    code/parallel_processing -> Experiment [label="uses", color="#333333"];
    code/parallel_processing -> Mutex [label="uses", color="#333333"];
    code/parallel_processing -> Worker [label="uses", color="#333333"];
    code/ode_solvers -> SingleStepScheme [label="implements", color="#333333"];
    code/wanderer_code -> MonteCarloWanderer [label="uses", color="#333333"];
    tools/binaryNumberUtility -> code/quantum_system_code [label="provides", color="#333333"];
    tools/fileUtility -> code/quantum_system_code [label="provides", color="#333333"];
    tools/plotChargeCurve -> code/parallel_processing [label="provides", color="#333333"];
    tools/quantities -> code/parallel_processing [label="provides", color="#333333"];
    tools/menu -> code/parallel_processing [label="provides", color="#333333"];
    Armadillo -> code/quantum_system_code [label="provides", color="#333333"];
    jsoncpp -> code/parallel_processing [label="provides", color="#333333"];
    Factory -> QuantumSystem [label="instantiates", color="#333333"];
    Strategy -> EulerForward [label="implements", color="#333333"];
    Strategy -> RichardsonSolver [label="implements", color="#333333"];
    Threading -> Worker [label="uses", color="#333333"];
    Visitor -> QuantumSystem [label="applies", color="#333333"];

    // Grouping
    subgraph cluster_solvers {
        label="Solvers & Integration";
        style=dashed;
        EulerForward -> RichardsonSolver [style=dotted];
    }
    subgraph cluster_parallel {
        label="Parallel Processing";
        style=dashed;
        Experiment -> Worker [style=dotted];
        Experiment -> Mutex [style=dotted];
    }
    subgraph cluster_data {
        label="Data Management";
        style=dashed;
        GraphML -> CSV [style=dotted];
        GraphML -> JSON [style=dotted];