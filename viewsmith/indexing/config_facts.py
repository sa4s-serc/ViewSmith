"""Config and infrastructure facts (between the fact extractor's merge and inventory cleaning). No model.

The fact extractor reads the selected files one SLM call at a time and misses parts that only exist in
infrastructure code, cloud SDK calls or dependency manifests (the development ground-truth check found ENIs, NLBs,
gateways, API Gateway, ECR and similar missing). This step parses those sources deterministically over the whole
repository (vendored and generated folders skipped) and adds what it finds to the inventory:

- Terraform:        resource "type" "name" and module "name" blocks; a reference type.name inside another block is a
                    depends_on relation. Plumbing types (IAM, policies, attachments, rules, keys, random/null/tls) are skipped.
- CloudFormation / SAM / serverless.yml: Resources with a Type such as AWS::SQS::Queue.
- ARM templates / Bicep: resources with a type such as Microsoft.Storage/storageAccounts.
- Compose files:    services, with depends_on / links as relations, and the image's technology (postgres -> PostgreSQL).
- Kubernetes:       Deployment, StatefulSet, DaemonSet, CronJob, Job and Ingress names.
- More infrastructure files: serverless.yml functions and their
                    event sources, Azure Functions function.json bindings, App Engine app.yaml / cron.yaml, Cloud Foundry
                    manifest.yml applications and Procfile process types.
- Cloud SDK calls:  boto3.client('s3') / boto3.resource('dynamodb'), Azure and Google Cloud client imports.
- Dependency manifests (requirements.txt, setup.py, pyproject.toml, package.json, pom.xml, build.gradle, go.mod,
                    composer.json, Gemfile): packages that name a known database, broker, search engine or cache.

The technology tables are general knowledge (like the extractor's ALIASES), never taken from evaluation data.
Each added element carries source "config" and cites file:line, so it is checked like any other fact.

Usage: python -m viewsmith.indexing.config_facts <inventory.json> <repo_dir> <out.json>
"""
import json
import os
import re
import sys

from viewsmith.indexing.fact_extractor import norm
from viewsmith.repo import is_vendored, vendored_dirs
from viewsmith.sanitize import sanitize_text

SKIP_DIRS = {'.git', 'node_modules', 'vendor', 'third_party', 'thirdparty', 'dist', 'build', 'target', '.terraform',
             'venv', '.venv', '__pycache__', 'site-packages', 'bower_components'}
MAX_BYTES = 400_000

# resource type (lower case, provider prefix kept) -> kind; first match wins; None = plumbing, skipped
TYPE_KIND = [
    (r'iam|polic|role|permission|attachment|association|_rule\b|rule_|key_pair|_key\b|secret_version|random_|null_|tls_|'
     r'local_file|template_file|time_|archive_|_tag\b|^tags?$|tags|record|dns_record|output|variable|parameter$', None),
    (r'rds|aurora|dynamodb|sql|postgres|mysql|mariadb|cosmos|documentdb|mongo|redshift|bigquery|spanner|datastore|'
     r'firestore|database|_db\b|db_|elasticache|redis|memcache|cache|neptune|timestream|keyspaces', 'database'),
    (r's3|bucket|storage|blob|file_system|efs|filestore|disk|volume|ecr|registry|container_registry', 'database'),
    (r'sqs|sns|queue|topic|kinesis|eventhub|event_hub|servicebus|service_bus|pubsub|kafka|msk|eventbridge|'
     r'event_grid|eventgrid|firehose|stream', 'queue'),
    (r'lambda|function|cloud_run|app_service|web_app|webapp|logic_app|step_function|sfn|state_machine|batch|glue|'
     r'dataflow|databricks|synapse|machine_learning|sagemaker|cognitive|api_management', 'service'),
    (r'instance|virtual_machine|vm\b|_vm|compute|ec2|ecs|eks|aks|gke|kubernetes|cluster|container|node_pool|'
     r'autoscaling|scale_set|beanstalk|fargate|bastion|jenkins', 'server'),
    (r'gateway|load_balancer|_lb\b|lb_|alb|nlb|elb|cloudfront|cdn|front_door|api_?gw|apigateway|traffic_manager|'
     r'route53|dns|vpc|vnet|virtual_network|subnet|network_interface|eni|nat|firewall|security_group|nsg|vpn|'
     r'mirror|endpoint|peering|private_link|waf', 'deployment_resource'),
    (r'cognito|auth|identity|active_directory|key_vault|kms|secrets_manager|monitor|insights|cloudwatch|log_analytics|'
     r'logging|alarm|dashboard|grafana|prometheus|sentinel', 'external_service'),
]

# service name in an SDK call or an image / package name -> (display name, kind)
TECH = {
    'postgres': ('PostgreSQL', 'database'), 'postgresql': ('PostgreSQL', 'database'), 'psycopg2': ('PostgreSQL', 'database'),
    'psycopg': ('PostgreSQL', 'database'), 'pg': ('PostgreSQL', 'database'), 'asyncpg': ('PostgreSQL', 'database'),
    'mysql': ('MySQL', 'database'), 'mariadb': ('MariaDB', 'database'), 'pymysql': ('MySQL', 'database'),
    'mysqlclient': ('MySQL', 'database'), 'mysql2': ('MySQL', 'database'), 'mongo': ('MongoDB', 'database'),
    'mongodb': ('MongoDB', 'database'), 'pymongo': ('MongoDB', 'database'), 'mongoose': ('MongoDB', 'database'),
    'redis': ('Redis', 'database'), 'ioredis': ('Redis', 'database'), 'memcached': ('Memcached', 'database'),
    'sqlite': ('SQLite', 'database'), 'sqlite3': ('SQLite', 'database'), 'cassandra': ('Cassandra', 'database'),
    'neo4j': ('Neo4j', 'database'), 'couchdb': ('CouchDB', 'database'), 'influxdb': ('InfluxDB', 'database'),
    'elasticsearch': ('Elasticsearch', 'database'), 'opensearch': ('OpenSearch', 'database'),
    'kibana': ('Kibana', 'external_service'), 'logstash': ('Logstash', 'service'),
    'rabbitmq': ('RabbitMQ', 'queue'), 'pika': ('RabbitMQ', 'queue'), 'amqplib': ('RabbitMQ', 'queue'),
    'kafka': ('Kafka', 'queue'), 'confluent-kafka': ('Kafka', 'queue'), 'kafka-python': ('Kafka', 'queue'),
    'kafkajs': ('Kafka', 'queue'), 'zookeeper': ('ZooKeeper', 'service'), 'nats': ('NATS', 'queue'),
    'rocketmq': ('RocketMQ', 'queue'), 'activemq': ('ActiveMQ', 'queue'), 'celery': ('Celery', 'queue'),
    'nginx': ('Nginx', 'server'), 'httpd': ('Apache HTTP Server', 'server'), 'traefik': ('Traefik', 'server'),
    'minio': ('MinIO', 'database'), 'keycloak': ('Keycloak', 'external_service'), 'vault': ('Vault', 'external_service'),
    'prometheus': ('Prometheus', 'external_service'), 'grafana': ('Grafana', 'external_service'),
    'jenkins': ('Jenkins', 'server'), 'nacos': ('Nacos', 'service'), 'etcd': ('etcd', 'database'),
    'consul': ('Consul', 'service'), 'flink': ('Apache Flink', 'service'), 'spark': ('Apache Spark', 'service'),
    'pyspark': ('Apache Spark', 'service'), 'hadoop': ('Hadoop', 'service'), 'airflow': ('Airflow', 'service'),
    # boto3 service names
    's3': ('Amazon S3', 'database'), 'dynamodb': ('Amazon DynamoDB', 'database'), 'sqs': ('Amazon SQS', 'queue'),
    'sns': ('Amazon SNS', 'queue'), 'kinesis': ('Amazon Kinesis', 'queue'), 'firehose': ('Amazon Kinesis Firehose', 'queue'),
    'lambda': ('AWS Lambda', 'service'), 'ec2': ('Amazon EC2', 'server'), 'ecs': ('Amazon ECS', 'server'),
    'eks': ('Amazon EKS', 'server'), 'ecr': ('Amazon ECR', 'database'), 'rds': ('Amazon RDS', 'database'),
    'elbv2': ('Elastic Load Balancing', 'deployment_resource'), 'elb': ('Elastic Load Balancing', 'deployment_resource'),
    'apigateway': ('Amazon API Gateway', 'deployment_resource'), 'cloudwatch': ('Amazon CloudWatch', 'external_service'),
    'logs': ('Amazon CloudWatch Logs', 'external_service'), 'cognito-idp': ('Amazon Cognito', 'external_service'),
    'secretsmanager': ('AWS Secrets Manager', 'external_service'), 'ssm': ('AWS Systems Manager', 'external_service'),
    'stepfunctions': ('AWS Step Functions', 'service'), 'sagemaker': ('Amazon SageMaker', 'service'),
    'rekognition': ('Amazon Rekognition', 'external_service'), 'comprehend': ('Amazon Comprehend', 'external_service'),
    'cloudformation': ('AWS CloudFormation', 'deployment_resource'), 'iot-data': ('AWS IoT Core', 'external_service'),
    'events': ('Amazon EventBridge', 'queue'), 'athena': ('Amazon Athena', 'service'), 'glue': ('AWS Glue', 'service'),
    'polly': ('Amazon Polly', 'external_service'), 'translate': ('Amazon Translate', 'external_service'),
    'textract': ('Amazon Textract', 'external_service'), 'ses': ('Amazon SES', 'external_service'),
}
SDK_IMPORT = [  # import of a cloud client library -> technology
    (r'azure\.storage\.blob|@azure/storage-blob', ('Azure Blob Storage', 'database')),
    (r'azure\.cosmos|@azure/cosmos', ('Azure Cosmos DB', 'database')),
    (r'azure\.servicebus|@azure/service-bus', ('Azure Service Bus', 'queue')),
    (r'azure\.eventhub|@azure/event-hubs', ('Azure Event Hubs', 'queue')),
    (r'azure\.keyvault|@azure/keyvault', ('Azure Key Vault', 'external_service')),
    (r'azure\.cognitiveservices\.vision\.face|@azure/cognitiveservices-face|azure-cognitiveservices-vision-face',
     ('Azure Face API', 'external_service')),
    (r'google\.cloud\.storage|@google-cloud/storage', ('Google Cloud Storage', 'database')),
    (r'google\.cloud\.(pubsub|pubsub_v1)|@google-cloud/pubsub', ('Google Cloud Pub/Sub', 'queue')),
    (r'google\.cloud\.bigquery|@google-cloud/bigquery', ('BigQuery', 'database')),
    (r'google\.cloud\.firestore|@google-cloud/firestore|firebase_admin|firebase-admin', ('Firebase', 'database')),
    (r'google\.cloud\.vision|@google-cloud/vision', ('Google Cloud Vision', 'external_service')),
    (r'\btwilio\b', ('Twilio', 'external_service')), (r'\bstripe\b', ('Stripe', 'external_service')),
    (r'\btweepy\b|twitter4j|twitter-api', ('Twitter API', 'external_service')),
    (r'\bopenai\b', ('OpenAI API', 'external_service')),
]
MANIFESTS = re.compile(r'(^|/)(requirements[\w.-]*\.txt|setup\.py|pyproject\.toml|package\.json|pom\.xml|build\.gradle(\.kts)?|'
                       r'go\.mod|composer\.json|Gemfile|Pipfile)$')
COMPOSE = re.compile(r'(^|/)(docker-)?compose[\w.-]*\.ya?ml$', re.I)


def walk(repo):
    vend = vendored_dirs(repo)  # bundled third-party code (own licence, submodules), as file selection and steps A/E
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith('.') or d in ('.github',))
        dirs[:] = [d for d in dirs if not is_vendored(os.path.relpath(os.path.join(root, d), repo).replace(os.sep, '/'), vend)]
        for f in sorted(files):
            p = os.path.join(root, f)
            try:
                if os.path.getsize(p) <= MAX_BYTES:
                    yield os.path.relpath(p, repo)
            except OSError:
                pass


PREFIX = re.compile(r'^(aws|azurerm|azuread|google|oci_core|oci_load_balancer|oci|digitalocean|kubernetes|helm|ibm|'
                    r'alicloud|openstack)_')
ACRONYM = {'ecs', 'ecr', 'eks', 'aks', 'gke', 'alb', 'nlb', 'elb', 'lb', 'vpc', 'vcn', 'nat', 'vm', 'sqs', 'sns', 's3',
           'iam', 'api', 'dns', 'cdn', 'waf', 'rds', 'efs', 'ec2', 'sql', 'db', 'eni', 'ip', 'vpn', 'msk', 'iot'}


def type_name(t):
    """oci_core_internet_gateway -> Internet Gateway; AWS::EC2::NatGateway -> NAT Gateway; create_traffic_mirror_session
    -> Traffic Mirror Session. The readable type is a second name, so a terse label (JenkinsIG) still matches."""
    t = t.split('::')[-1] if '::' in t else t.split('/')[-1] if '/' in t else PREFIX.sub('', t.lower())
    words = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', t).replace('_', ' ').replace('-', ' ').split()
    return ' '.join(w.upper() if w.lower() in ACRONYM else w.capitalize() for w in words)


def type_kind(t):
    t = t.lower()
    for rx, kind in TYPE_KIND:
        if re.search(rx, t):
            return kind
    return 'deployment_resource'


class Facts:
    def __init__(self):
        self.elements, self.relations = {}, []

    def add(self, name, kind, ref, how):
        k = norm(name)
        if not k or len(k) < 2:
            return None
        e = self.elements.setdefault(k, {'names': [], 'kinds': {}, 'files': [], 'how': set()})
        if name not in e['names']:
            e['names'].append(name)
        e['kinds'][kind] = e['kinds'].get(kind, 0) + 1
        if ref not in e['files']:
            e['files'].append(ref)
        e['how'].add(how)
        return k

    def alias(self, k, name):
        if k and name and name not in self.elements[k]['names']:
            self.elements[k]['names'].append(name)

    def rel(self, a, b, kind, ref):
        if a and b and a != b:
            self.relations.append({'source': a, 'target': b, 'kind': kind, 'files': [ref]})


def terraform(rel, text, F):
    blocks, cur = [], None
    for i, line in enumerate(text.splitlines(), 1):
        m = re.match(r'\s*resource\s+"([\w-]+)"\s+"([\w-]+)"', line)
        n = re.match(r'\s*module\s+"([\w-]+)"', line)
        if m:
            kind = type_kind(m.group(1))
            cur = None
            if kind:
                label = m.group(2) if m.group(2) not in ('this', 'main', 'default') else type_name(m.group(1))
                k = F.add(label, kind, f'{rel}:{i}', 'terraform')
                F.alias(k, type_name(m.group(1)))
                cur = (f'{m.group(1)}.{m.group(2)}', k)
                blocks.append(cur)
            continue
        if n:
            k = F.add(n.group(1), 'subsystem', f'{rel}:{i}', 'terraform')
            cur = (f'module.{n.group(1)}', k)
            blocks.append(cur)
            continue
        if re.match(r'\s*(data|output|locals|variable|provider|terraform|moved|import|check)\b[^=]*\{', line):
            cur = None  # another top-level block: its references belong to no resource
            continue
        if cur:
            for ref, k in blocks:
                if ref != cur[0] and re.search(rf'\b{re.escape(ref)}\b', line):
                    F.rel(cur[1], k, 'depends_on', f'{rel}:{i}')


RESOURCE_ATTRIBUTES = {'Properties', 'Resources', 'Metadata', 'DependsOn', 'Condition', 'DeletionPolicy',
                       'UpdateReplacePolicy', 'CreationPolicy', 'UpdatePolicy'}


def cfn(rel, text, F):
    """CloudFormation / SAM / serverless.yml (YAML or JSON): logical id followed by a Type line."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r'\s*"?Type"?\s*:\s*"?((AWS|Alexa)::[\w:]+)"?', line)
        if not m:
            continue
        indent = len(line) - len(line.lstrip())
        for j in range(i - 1, max(i - 4, -1), -1):
            lid = re.match(r'(\s*)"?([A-Za-z][\w]*)"?\s*:\s*\{?\s*$', lines[j])
            # the logical id is the Type line's parent key (less indented), not a sibling attribute (DependsOn: ...)
            if lid and len(lid.group(1)) < indent and lid.group(2) not in RESOURCE_ATTRIBUTES:
                kind = type_kind(m.group(1).replace('::', '_'))
                if kind:
                    F.alias(F.add(lid.group(2), kind, f'{rel}:{j + 1}', 'cloudformation'), type_name(m.group(1)))
                break


def arm(rel, text, F):
    """ARM JSON and Bicep: a Microsoft.X/y type with a literal name nearby."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.search(r"['\"]?(Microsoft\.[\w]+/[\w/]+)@?[\w-]*['\"]?", line)
        if not m or not re.search(r'"type"|resource\s+\w+', line):
            continue
        name = None
        for j in range(max(i - 3, 0), min(i + 6, len(lines))):
            nm = re.search(r'"name"\s*:\s*"([^"\[\]]+)"|^\s*name\s*:\s*\'([^\'$]+)\'', lines[j])
            if nm:
                name = nm.group(1) or nm.group(2)
                break
        bicep = re.match(r'\s*resource\s+(\w+)\s', line)
        name = name or (bicep.group(1) if bicep else None)
        kind = type_kind(m.group(1).replace('.', '_').replace('/', '_'))
        if name and kind:
            F.alias(F.add(name, kind, f'{rel}:{i + 1}', 'arm'), type_name(m.group(1)))


def compose(rel, text, F):
    lines = text.splitlines()
    svc_indent, svc, in_services, deps = None, None, False, {}
    for i, line in enumerate(lines, 1):
        if re.match(r'^services\s*:\s*$', line):
            in_services = True
            continue
        if in_services and re.match(r'^\S', line):
            in_services = False
        if not in_services:
            continue
        m = re.match(r'^(\s+)([\w.-]+)\s*:\s*$', line)
        if m and (svc_indent is None or len(m.group(1)) == svc_indent):
            svc_indent = len(m.group(1))
            svc = F.add(m.group(2), 'service', f'{rel}:{i}', 'compose')
            continue
        img = re.match(r'\s+image\s*:\s*["\']?([\w./-]+)', line)
        if img and svc:
            base = img.group(1).split('/')[-1].split(':')[0].lower()
            for key, (disp, kind) in TECH.items():
                if base == key or base.startswith(key + '-'):
                    F.elements[svc]['kinds'][kind] = F.elements[svc]['kinds'].get(kind, 0) + 2
                    if disp not in F.elements[svc]['names']:
                        F.elements[svc]['names'].append(disp)
                    break
        dep = re.match(r'\s+-\s*["\']?([\w.-]+)["\']?\s*$', line)
        if dep and svc:
            deps.setdefault(svc, []).append((dep.group(1), f'{rel}:{i}'))
    for a, ds in deps.items():
        for d, ref in ds:
            if norm(d) in F.elements:
                F.rel(a, norm(d), 'depends_on', ref)


def k8s(rel, text, F):
    for doc in re.split(r'^---\s*$', text, flags=re.M):
        m = re.search(r'^kind:\s*(Deployment|StatefulSet|DaemonSet|CronJob|Job|Ingress)\s*$', doc, re.M)
        n = re.search(r'^metadata:\s*\n(?:\s+.*\n)*?\s+name:\s*["\']?([\w.-]+)', doc, re.M)
        if m and n:
            line = text[:text.find(doc)].count('\n') + doc[:n.start(1)].count('\n') + 1
            kind = {'Ingress': 'deployment_resource', 'CronJob': 'service', 'Job': 'service'}.get(m.group(1), 'service')
            F.add(n.group(1), kind, f'{rel}:{line}', 'kubernetes')


def sdk(rel, text, F):
    boto = 'boto3' in text
    for i, line in enumerate(text.splitlines(), 1):
        for m in re.finditer(r'boto3\.(?:client|resource)\(\s*["\']([\w-]+)["\']', line):
            if m.group(1) in TECH:
                F.add(*TECH[m.group(1)], f'{rel}:{i}', 'sdk')
        if boto:  # a resource the code creates through the AWS SDK, e.g. create_traffic_mirror_session, describe_network_interfaces
            for m in re.finditer(r'\.(create|describe)_([a-z][a-z0-9_]+?)s?\(', line):  # created or read
                kind = type_kind(m.group(2))
                if kind:
                    F.add(type_name(m.group(2)), kind, f'{rel}:{i}', 'sdk')
        if re.search(r'^\s*(import|from)\s|require\(|^\s*import\s.*from\s', line):
            for rx, (disp, kind) in SDK_IMPORT:
                if re.search(rx, line):
                    F.add(disp, kind, f'{rel}:{i}', 'sdk')


def manifest(rel, text, F):
    for i, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        for tok in re.findall(r'[a-z0-9][a-z0-9_.-]*', low):
            base = tok.split('/')[-1]
            if base in TECH and not base in ('s3', 'sqs', 'sns', 'ec2', 'ecs', 'eks', 'ecr', 'rds', 'elb', 'elbv2',
                                             'logs', 'events', 'glue', 'lambda', 'ses', 'ssm', 'polly', 'translate',
                                             'athena', 'pg', 'vault', 'spark', 'nats', 'consul'):
                F.add(*TECH[base], f'{rel}:{i}', 'manifest')
        for rx, (disp, kind) in SDK_IMPORT:
            if re.search(rx, low):
                F.add(disp, kind, f'{rel}:{i}', 'manifest')


BINDING = {  # Azure Functions binding type -> (display name, kind); general knowledge of the bindings reference
    'queuetrigger': ('Azure Queue Storage', 'queue'), 'queue': ('Azure Queue Storage', 'queue'),
    'servicebustrigger': ('Azure Service Bus', 'queue'), 'servicebus': ('Azure Service Bus', 'queue'),
    'eventhubtrigger': ('Azure Event Hubs', 'queue'), 'eventhub': ('Azure Event Hubs', 'queue'),
    'eventgridtrigger': ('Azure Event Grid', 'queue'), 'eventgrid': ('Azure Event Grid', 'queue'),
    'blobtrigger': ('Azure Blob Storage', 'database'), 'blob': ('Azure Blob Storage', 'database'),
    'table': ('Azure Table Storage', 'database'), 'cosmosdbtrigger': ('Azure Cosmos DB', 'database'),
    'cosmosdb': ('Azure Cosmos DB', 'database'), 'signalr': ('Azure SignalR', 'external_service'),
    'sendgrid': ('SendGrid', 'external_service'), 'twilio': ('Twilio', 'external_service'),
}
SLS_EVENT = {'http': ('Amazon API Gateway', 'deployment_resource'), 'httpapi': ('Amazon API Gateway', 'deployment_resource'),
             'sqs': ('Amazon SQS', 'queue'), 'sns': ('Amazon SNS', 'queue'), 's3': ('Amazon S3', 'database'),
             'stream': ('Amazon Kinesis / DynamoDB Streams', 'queue'), 'schedule': ('Amazon EventBridge Scheduler', 'service'),
             'eventbridge': ('Amazon EventBridge', 'queue'), 'websocket': ('Amazon API Gateway', 'deployment_resource'),
             'kinesis': ('Amazon Kinesis', 'queue'), 'dynamodb': ('Amazon DynamoDB', 'database')}


def serverless(rel, text, F):
    """serverless.yml: each function under functions: is a service; its event types name the sources that trigger it."""
    lines = text.splitlines()
    inside, fn, ind = False, None, None
    for i, line in enumerate(lines, 1):
        if re.match(r'^functions\s*:\s*$', line):
            inside = True; continue
        if inside and re.match(r'^\S', line):
            inside = False
        if not inside:
            continue
        m = re.match(r'^(\s+)([\w.-]+)\s*:\s*$', line)
        if m and (ind is None or len(m.group(1)) == ind):
            ind = len(m.group(1))
            fn = F.add(m.group(2), 'service', f'{rel}:{i}', 'serverless')
            continue
        ev = re.match(r'^\s+-\s*([a-zA-Z]+)\s*:', line)
        if ev and fn and ev.group(1).lower() in SLS_EVENT:
            src = F.add(*SLS_EVENT[ev.group(1).lower()], f'{rel}:{i}', 'serverless')
            F.rel(src, fn, 'triggers', f'{rel}:{i}')


def function_json(rel, text, F):
    """Azure Functions function.json: the function (its folder) and the services its bindings name."""
    try:
        j = json.loads(text)
    except ValueError:
        return
    fn = F.add(os.path.basename(os.path.dirname(rel)) or rel, 'service', f'{rel}:1', 'azure_functions')
    for b in j.get('bindings', []) if isinstance(j, dict) else []:
        t = str(b.get('type', '')).lower()
        if t in BINDING:
            src = F.add(*BINDING[t], f'{rel}:1', 'azure_functions')
            if str(b.get('direction', 'in')).lower() == 'in':
                F.rel(src, fn, 'triggers', f'{rel}:1')
            else:
                F.rel(fn, src, 'writes', f'{rel}:1')


def app_platform(rel, text, F):
    """App Engine app.yaml (runtime:), cron.yaml, Cloud Foundry manifest.yml applications, Procfile process types."""
    base = os.path.basename(rel).lower()
    if base in ('app.yaml', 'app.yml') and re.search(r'^runtime\s*:', text, re.M):
        svc = re.search(r'^service\s*:\s*["\']?([\w-]+)', text, re.M)
        gae = F.add('Google App Engine', 'server', f'{rel}:1', 'app_engine')
        if svc:
            k = F.add(svc.group(1), 'service', f'{rel}:1', 'app_engine'); F.rel(k, gae, 'deployed_on', f'{rel}:1')
    elif base in ('cron.yaml', 'cron.yml') and re.search(r'^cron\s*:', text, re.M):
        F.add('App Engine Cron Scheduler', 'service', f'{rel}:1', 'app_engine')
    elif base in ('manifest.yml', 'manifest.yaml') and re.search(r'^applications\s*:', text, re.M):
        for i, line in enumerate(text.splitlines(), 1):
            m = re.match(r'^\s*-\s*name\s*:\s*["\']?([\w.-]+)', line)
            if m:
                F.add(m.group(1), 'service', f'{rel}:{i}', 'cloud_foundry')
    elif base == 'procfile':
        for i, line in enumerate(text.splitlines(), 1):
            m = re.match(r'^([\w-]+)\s*:\s*\S', line)
            if m:
                F.add(m.group(1), 'service', f'{rel}:{i}', 'procfile')


def collect(repo):
    F = Facts()
    for rel in walk(repo):
        low = rel.lower()
        ext = os.path.splitext(low)[1]
        if ext not in ('.tf', '.yml', '.yaml', '.json', '.bicep', '.py', '.js', '.ts', '.go', '.java', '.cs', '.txt',
                       '.toml', '.xml', '.gradle', '.kts', '.mod') and not low.endswith(('gemfile', 'pipfile', 'procfile')):
            continue
        try:
            text = sanitize_text(rel, open(os.path.join(repo, rel), encoding='utf-8', errors='ignore').read())[0]
        except OSError:
            continue
        if ext == '.tf':
            terraform(rel, text, F)
        elif COMPOSE.search(rel):
            compose(rel, text, F)
        elif ext in ('.yml', '.yaml', '.json') and re.search(r'"?Type"?\s*:\s*"?AWS::', text):
            cfn(rel, text, F)
        elif (ext == '.json' and 'Microsoft.' in text and '"resources"' in text) or ext == '.bicep':
            arm(rel, text, F)
        elif ext in ('.yml', '.yaml') and re.search(r'^apiVersion:', text, re.M):
            k8s(rel, text, F)
        if re.search(r'(^|/)serverless\.ya?ml$', low):
            serverless(rel, text, F)
        elif low.endswith('function.json'):
            function_json(rel, text, F)
        elif re.search(r'(^|/)(app|cron|manifest)\.ya?ml$|(^|/)procfile$', low):
            app_platform(rel, text, F)
        if MANIFESTS.search(rel):
            manifest(rel, text, F)
        elif ext in ('.py', '.js', '.ts', '.go', '.java', '.cs'):
            sdk(rel, text, F)
    return F


def add_to(inv, F):
    """Adds config facts to an inventory: joins on the normalised name, never removes anything."""
    by_key = {e['key']: e for e in inv['elements']}
    added, joined = 0, 0
    for k, f in F.elements.items():
        e = by_key.get(k)
        if e:
            joined += 1
            e['names'] += [n for n in f['names'] if n not in e['names']]
            e['files'] += [r for r in f['files'] if r not in e['files']]
            for kind, c in f['kinds'].items():
                e['kinds'][kind] = e['kinds'].get(kind, 0) + c
            e['kind'] = max(e['kinds'], key=e['kinds'].get)
            e['config'] = sorted(f['how'])
            e['verified'] = True
        else:
            added += 1
            e = {'id': None, 'key': k, 'names': f['names'], 'kinds': f['kinds'], 'files': f['files'],
                 'kind': max(f['kinds'], key=f['kinds'].get), 'verified': True, 'config': sorted(f['how'])}
            inv['elements'].append(e)
            by_key[k] = e
    seen = {(r['source'], r['target'], r['kind']) for r in inv['relations']}
    for r in F.relations:
        if (r['source'], r['target'], r['kind']) not in seen and r['source'] in by_key and r['target'] in by_key:
            inv['relations'].append(r)
            seen.add((r['source'], r['target'], r['kind']))
    for i, e in enumerate(sorted(inv['elements'], key=lambda x: x['key']), 1):
        e['id'] = i
    inv['elements'].sort(key=lambda x: x['id'])
    inv['config_facts'] = {'added': added, 'joined': joined, 'relations': len(F.relations)}
    return inv


if __name__ == '__main__':
    inv, repo, out = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
    inv = add_to(inv, collect(repo))
    json.dump(inv, open(out, 'w'), indent=1, ensure_ascii=False)
    print(json.dumps(inv['config_facts']))
