import diagrams
from diagrams import Diagram, Edge
from diagrams.azure.network import VirtualNetworks, Subnets, NetworkSecurityGroupsClassic, ApplicationSecurityGroups, PublicIpAddresses, VirtualNetworkGateways, SiteToSiteVpn, TrafficManagerProfiles, ApplicationGateway, Firewall, NetworkWatcher, DNSZones, DNSPrivateZones, CDNProfiles, ExpressrouteCircuits, OnPremisesDataGateways, LoadBalancers, PrivateEndpoint, LocalNetworkGateways, NetworkInterfaces, ApplicationGateways
from diagrams.azure.compute import VM, VMScaleSet, AutomanagedVM, VMClassic, VMLinux, WMWindows, Compute, OsImages, AvailabilitySets, ServiceFabricClusters, SpringCloud, CitrixVirtualDesktopsEssentials, CloudServices, CloudServicesClassic, ContainerInstances, BatchAccounts, FunctionApps, MeshApplications, SharedImageGalleries, DiskEncryptionSets, Disks, ImageDefinitions, ImageVersions
from diagrams.azure.database import SQL, SQLServers, SQLDatabases, SQLManagedInstances, SQLServerStretchDatabases, SQLVM, CosmosDb, ManagedDatabases, ElasticDatabasePools, InstancePools, DataLake, DatabaseForMariadbServers, DatabaseForMysqlServers, DatabaseForPostgresqlServers, VirtualDatacenter
from diagrams.azure.storage import StorageAccounts, BlobStorage, TableStorage, DataLakeStorage, NetappFiles, Azurefxtedgefiler, StorageExplorer
from diagrams.azure.identity import ActiveDirectory, ADDomainServices, ManagedIdentities
from diagrams.azure.iot import DeviceProvisioningServices, IotHub, Maps, DigitalTwins
from diagrams.azure.ml import MachineLearningStudioWorkspaces, MachineLearningServiceWorkspaces, MachineLearningStudioWebServices
from diagrams.azure.integration import ServiceBus, LogicApps
from diagrams.azure.web import AppServiceCertificates, AppServiceEnvironments, AppServiceDomains, AppServicePlans
from diagrams.azure.analytics import EventHubClusters, EventHubs, LogAnalyticsWorkspaces, StreamAnalyticsJobs, DataExplorerClusters, AnalysisServices, Hdinsightclusters, Databricks, DataFactories, DataFusion
from diagrams.azure.devops import Boards, Pipelines, Repos, Artifacts, Devops, TestPlans, LabServices, ReleaseManagement, ApplicationInsights
from diagrams.azure.general import Resourcegroups, Resource, Subscriptions, Quickstartcenter, Managementgroups, Tags, Supportrequests, Userprivacy, Userresource, Userhealthicon, Twousericon, Whatsnew, Information, Developertools, Helpsupport, Recent, Azurehome, Azure, Reservations, GeneralStorage, Allresources
from diagrams.programming.language import Python, PowerShell, Bash, Csharp
from diagrams.programming.framework import Dotnet, Angular, Flask, Spring, React
from diagrams.custom import Custom
from diagrams.onprem.network import Apache, Nginx, Consul, HAProxy, Envoy, Istio, Linkerd, Caddy, Traefik, Gunicorn
from diagrams.onprem.compute import Server, Nomad
from diagrams.onprem.database import MySQL, MongoDB, Cassandra, MariaDB, PostgreSQL, CockroachDB, CouchDB, Clickhouse, HBase, Redis, InfluxDB, JanusGraph, Neo4J, MSSQL, Oracle, Druid, Elasticsearch, Solr
from diagrams.onprem.storage import Ceph, Glusterfs, Portworx
from diagrams.onprem.logic import Airflow, NiFi
from diagrams.onprem.queue import ActiveMQ, RabbitMQ, Kafka, Celery, Centrifugo
from diagrams.onprem.certificates import CertManager
from diagrams.onprem.auth import Dex, Boundary, Okta, Auth0
from diagrams.onprem.messaging import EMQX
from diagrams.onprem.inmemory import Hazelcast, Memcached, Aerospike
from diagrams.onprem.analytics import Flink, Beam, Presto, Superset, PowerBI, Tableau, Storm, Hive, Metabase, Dremio, Spark, Analytics
from diagrams.onprem.workflow import Airflow, Digdag
from diagrams.onprem.ci import Jenkins, GitlabCI, GithubActions, CircleCI, TravisCI, Teamcity, ZuulCI, Spinnaker, DroneCI, ArgoCD, Atlantis, ConcourseCI
from diagrams.onprem.vcs import Git, Github, Gitlab, Gitea, Svn
from diagrams.onprem.security import Trivy, Bitwarden
from diagrams.onprem.tracing import Jaeger, Tempo
from diagrams.onprem.observability import Grafana, Prometheus, PrometheusOperator, Uptime
from diagrams.onprem.aggregator import Vector, Fluentd
from diagrams.onprem.container import Docker, Containerd, Crio, LXC, RKT, Kubernetes, K8S, K3S, VMWare, Virtualbox, Qemu, XEN
from diagrams.onprem.iac import Ansible, Pulumi, Puppet, Terraform, KubeFlow, Mlflow, Polyaxon
from diagrams.onprem.monitoring import Datadog, Sentry, Nagios, SyslogNg, Loki, Mimir, Newrelic, Humio, Cortex, Thanos, Zabbix
from diagrams.onprem.etl import Embulk
from diagrams.onprem.mlops import Mlflow
from diagrams.onprem.driver import Canon, Fitbit, Oculus, Tesla, Waymo, Nest
from diagrams.programming.flowchart import StartEnd, Decision, Action, Document, Display, InputOutput, Inspection, Delay, Merge, ManualInput, ManualLoop, LoopLimit, PredefinedProcess, Preparation, Collate, Sort, SummingJunction, StoredData, MultipleDocuments, OffPageConnectorLeft, OffPageConnectorRight, Or

AZURE = "azure"


class AzureStackQuickStarts(Diagram):
    def __init__(self):
        super().__init__(
            "AzureStack-QuickStart-Templates",
            filename="azure_stack_quickstarts",
            direction="LR",
            outformat=["png", "svg"],
            graph_attr={"label": "AzureStack-QuickStart-Templates Repository", "labelloc": "t"},
        )

    def add_components(self):
        # Repository organization
        self.add_box("100-Blank-Template", "Blank Template", AZURE)
        self.add_box("101-series", "Basic Building Blocks", AZURE)
        self.add_box("201-series", "Advanced Deployments", AZURE)
        self.add_box("301-series", "Enterprise Infrastructure", AZURE)
        self.add_box("Bicep/", "Bicep-Deployed ARM Templates", AZURE)
        self.add_box("sample-hybrid-application", "Northwind Insurance Web App", AZURE)
        self.add_box("ethereum-consortium-blockchain", "Ethereum PoW Consortium", AZURE)
        self.add_box("ethereum-consortium-blockchain-poa", "Ethereum PoA Consortium", AZURE)

        # Key template components from 201-series
        sql_alwayson = self.add_box("sql-2016-alwayson", "SQL Always On (2-node AG)", AZURE)
        self.add_box("service-fabric-cluster", "Service Fabric Cluster", AZURE)
        hadoop_cluster = self.add_box("mongodb-cluster", "Hadoop Cluster", AZURE)
        iostorm_vm = self.add_box("iostorm-vm-iops-latency", "IoStorm VM", AZURE)
        iostormplus_vm = self.add_box("iostormplus-vm-iops-latency", "IoStormPlus VM", AZURE)
        jetstress_vm = self.add_box("jetstress-2013-exchange-loadtest", "JetStress VM", AZURE)

        # Nested deployments for SQL Always On
        vnet = self.add_box("sql-vnet", "VNET", AZURE)
        storage = self.add_box("sql-storage", "Storage", AZURE)
        lb = self.add_box("sql-lb", "Load Balancer", AZURE)
        nic = self.add_box("sql-nics", "NICs", AZURE)
        ad_dc = self.add_box("ad-dc", "AD DC VM", AZURE)
        sql_vm = self.add_box("sql-vms", "SQL VMs", AZURE)
        witness = self.add_box("file-witness", "File Share Witness", AZURE)
        dns = self.add_box("sql-dns", "DNS", AZURE)
        dsc = self.add_box("dsc-cluster", "DSC Cluster Config", AZURE)

        # Hybrid application components
        web_app = self.add_box("northwind-webapp", "ASP.NET MVC WebApp", AZURE)
        sql_vm_hybrid = self.add_box("northwind-sqlvm", "SQL VM", AZURE)
        vpn = self.add_box("s2s-vpn", "S2S VPN", AZURE)
        traffic_manager = self.add_box("traffic-manager", "Traffic Manager", AZURE)
        web_app_azure = self.add_box("azure-webapp", "Azure WebApp", AZURE)
        web_app_stack = self.add_box("stack-webapp", "AzureStack WebApp", AZURE)

        # Blockchain components
        genesis = self.add_box("genesis-block", "Genesis Block", AZURE)
        mining_node = self.add_box("mining-node", "Mining Node", AZURE)
        tx_node = self.add_box("tx-node", "TX Node", AZURE)
        admin_ui = self.add_box("etheradmin", "EtherAdmin UI", AZURE)
        rpc = self.add_box("rpc-endpoint", "RPC Endpoint", AZURE)
        storage_share = self.add_box("storage-account", "Storage Account", AZURE)
        poa_orchestrator = self.add_box("poa-orchestrator", "POA Orchestrator", AZURE)
        poa_validator = self.add_box("poa-validator", "Validator", AZURE)
        poa_etheradmin = self.add_box("poa-etheradmin", "EtherAdmin", AZURE)
        poa_ethstat = self.add_box("poa-ethstat", "EthStat", AZURE)
        key_vault = self.add_box("key-vault", "Key Vault", AZURE)

        # Infrastructure building blocks from 101-series
        self.add_box("vnet-101", "VNet", AZURE)
        self.add_box("dns-101", "DNS", AZURE)
        self.add_box("nsg-101", "NSG", AZURE)
        self.add_box("storage-101", "Storage", AZURE)
        self.add_box("vm-101", "VM", AZURE)
        self.add_box("vmss-101", "VMSS", AZURE)
        self.add_box("avset-101", "Availability Sets", AZURE)

        # Enterprise infrastructure from 301-series
        s2d_storage = self.add_box("s2d-storage", "S2D Storage", AZURE)
        ecs_storage = self.add_box("ecs-object-storage", "ECS Object Storage", AZURE)
        rds_ha = self.add_box("rds-ha", "RDS HA", AZURE)

        # Load testing artifacts
        diskspd = self.add_box("diskspd", "DiskSpd", AZURE)
        workload_task = self.add_box("vmioworkloadtask", "VMIOWorkloadTask", AZURE)
        smb_signal = self.add_box("smb-signal", "SMB Signal Files", AZURE)
        diskpool = self.add_box("storage-pool", "Storage Pool", AZURE)
        report = self.add_box("html-report", "HTML/CSV Report", AZURE)

        # Application frameworks
        self.add_box("ef-core", "Entity Framework", AZURE)
        self.add_box("bootstrap4", "Bootstrap 4", AZURE)
        self.add_box("jquery", "jQuery 1.10.2", AZURE)

        # Blockchain technologies
        self.add_box("pow", "Proof of Work", AZURE)
        self.add_box("poa", "Proof of Authority", AZURE)
        self.add_box("docker", "Docker", AZURE)

        # Orchestration & config
        self.add_box("powershell-dsc", "PowerShell DSC", AZURE)
        self.add_box("nested-deployments", "Nested ARM Deployments", AZURE)
        self.add_box("azuredeploy", "azuredeploy.json", AZURE)
        self.add_box("parameters", "parameters.json", AZURE)
        self.add_box("metadata", "metadata.json", AZURE)

        # Diagram layout: connect components
        self.connect("100-Blank-Template", "101-series", Edge.Curved)
        self.connect("101-series", "201-series", Edge.Curved)
        self.connect("201-series", "301-series", Edge.Curved)
        self.connect("100-Blank-Template", "Bicep/", Edge.Curved)
        self.connect("201-series", "sample-hybrid-application", Edge.Curved)
        self.connect("201-series", "ethereum-consortium-blockchain", Edge.Curved)
        self.connect("201-series", "ethereum-consortium-blockchain-poa", Edge.Curved)

        # SQL Always On nested deployments
        self.connect("sql-vnet", "vnet", "Stage VNET")
        self.connect("vnet", "storage", "Nested Deployment")
        self.connect("storage", "sql-lb", "Nested Deployment")
        self.connect("sql-lb", "nic", "Nested Deployment")
        self.connect("nic", "ad-dc", "Nested Deployment")
        self.connect("ad-dc", "sql-vms", "Nested Deployment")
        self.connect("sql-vms", "witness", "Nested Deployment")
        self.connect("witness", "dns", "Nested Deployment")
        self.connect("dns", "dsc-cluster", "DSC Config")
        self.connect("ad-dc", "sql-vms", "Cluster Join")
        self.connect("sql-vms", "sql-alwayson", "Always On")

        # Service Fabric & Hadoop
        self.connect("service-fabric-cluster", "ad-dc", "X.509 Cert")
        self.connect("service-fabric-cluster", "key-vault", "Key Vault")
        self.connect("hadoop-cluster", "ad-dc", "Join Domain")
        self.connect("hadoop-cluster", "vnet", "RDMA")

        # Load testing
        self.connect("iostorm_vm", "controller", "SMB Signal")
        self.connect("iostorm_vm", "workload-vms", "SMB Signal")
        self.connect("iostorm_vm", "smb-signal", "SMB Shares")
        self.connect("iostormplus_vm", "workload-task", "Resumable Task")
        self.connect("iostormplus_vm", "storage-pool", "Storage Pool")
        self.connect("iostormplus_vm", "report", "HTML/CSV Report")
        self.connect("jetstress_vm", "exchange-iso", "DSC Extract")
        self.connect("jetstress_vm", "diskspd", "IO Testing")

        # Hybrid application
        self.connect("northwind-webapp", "web-app-azure", "Cross-Cloud")
        self.connect("northwind-webapp", "web-app-stack", "Cross-Cloud")
        self.connect("web-app-azure", "traffic-manager", "Traffic Manager")
        self.connect("web-app-stack", "traffic-manager", "Traffic Manager")
        self.connect("traffic-manager", "web-app-azure", "Scale Function")
        self.connect("traffic-manager", "web-app-stack", "Scale Function")
        self.connect("northwind-webapp", "sql-vm-hybrid", "S2S VPN")
        self.connect("sql-vm-hybrid", "vpn", "Private Link")
        self.connect("bootstrap4", "northwind-webapp", "Frontend")
        self.connect("jquery", "northwind-webapp", "Frontend")
        self.connect("ef-core", "northwind-webapp", "Backend")

        # Blockchain PoW
        self.connect("genesis-block", "mining-node", "Genesis Data")
        self.connect("genesis-block", "tx-node", "Genesis Data")
        self.connect("mining-node", "storage-share", "Download")
        self.connect("tx-node", "storage-share", "Download")
        self.connect("mining-node", "mining-node", "Proof of Work")
        self.connect("mining-node", "genesis-block", "Mining")
        self.connect("tx-node", "rpc-endpoint", "RPC")
        self.connect("admin-ui", "rpc-endpoint", "Admin Access")
        self.connect("mining-node", "admin-ui", "Leader")

        # Blockchain PoA
        self.connect("poa-orchestrator", "poa-validator", "Lease")
        self.connect("poa-orchestrator", "key-vault", "Passphrase")
        self.connect("poa-validator", "poa-etheradmin", "UI")
        self.connect("poa-validator", "poa-ethstat", "Stats")
        self.connect("poa-validator", "key-vault", "Identity")

        # Enterprise infrastructure
        self.connect("s2d-storage", "301-series", "Enterprise")
        self.connect("ecs-object-storage", "301-series", "Enterprise")
        self.connect("rds-ha", "301-series", "Enterprise")

        # Repository structure
        self.connect("100-Blank-Template", "azuredeploy", "Template")
        self.connect("100-Blank-Template", "parameters", "Template")
        self.connect("100-Blank-Template", "metadata", "Template")
        self.connect("101-series", "azuredeploy", "Nested")
        self.connect("201-series", "nested-deployments", "Nested")
        self.connect("sample-hybrid-application", "hybrid-azure", "Deploy-Solution")
        self.connect("sample-hybrid-application", "hybrid-azurestack", "Deploy-Solution")
        self.connect("Bicep/", "azuredeploy", "Bicep Deploy")

        # Security & config
        self.connect("ad-dc", "powershell-dsc", "xActiveDirectory")
        self.connect("sql-vms", "powershell-dsc", "Cluster Config")
        self.connect("key-vault", "ServiceFabric", "Cluster Cert")
        self.connect("key-vault", "rds-ha", "Certificate Update")
        self.connect("key-vault", "poa-validator", "Passphrase")


if __name__ == "__main__":
    AzureStackQuickStarts().add_components()