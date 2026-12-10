"""Element kinds and name matching shared by the steps.

- the element kinds a view may show, and how the specification's fields map to them;
- words that are not architecture elements by type;
- name normalisation used to decide that two names mean the same element.
"""
import re

NATURE_TO_KINDS = {
    'technologies': {'technology', 'external_service'}, 'DBs': {'database'}, 'clients': {'client'},
    'sub-systems': {'subsystem'}, 'servers': {'server'}, 'packages': {'package'},
    'layers': {'package', 'subsystem'}, 'APIs': {'service', 'external_service'}, 'functions': {'function'},
    'containers': {'deployment_resource', 'service', 'server'}, 'services': {'service'}, 'classes': {'class'},
    'network_components': {'deployment_resource'}, 'hardware_components': {'deployment_resource', 'server'},
    'devices': {'deployment_resource', 'client'}, 'VMs': {'deployment_resource', 'server'},
    'firewalls': {'deployment_resource'}, 'steps': {'function', 'service'}, 'processes': {'function', 'service'},
    'data': {'database', 'class'}, 'interfaces': {'class'}, 'bus': {'queue'}, 'communication_channels': {'queue'},
}
# From the 39 development ground truths (split/dev_gt_structure.json): middle half of element counts per granularity.
SIZE = {'high': '5 to 12', 'medium': '8 to 16', 'low': '6 to 12'}
ALL_KINDS = {'service', 'server', 'client', 'database', 'queue', 'external_service', 'technology',
             'deployment_resource', 'subsystem', 'package', 'class', 'function', 'actor'}
LEVEL_TEXT = {'high': 'whole systems, deployable services, data stores, external systems and users; no code',
              'medium': 'major modules, packages, layers and services, with the data stores and external systems '
                        'they use; no single functions',
              # "low" is finer components of the same kind, not code ;
              # classes and functions only in UML class or sequence views (UML 2.5 diagram types; C4 levels)
              'low': 'finer-grained components of the same kind: individual services, jobs, stores and main modules; '
                     'classes and functions only when the notation is a UML class or sequence diagram'}

# Technologies that are attributes of an element, never elements themselves (C4: "technology" is a property of a
# container or component): programming languages, protocols and formats, developer tools. General knowledge.
NOT_ELEMENT = {re.sub(r'[^a-z0-9]', '', w) for w in '''python java javascript typescript go golang c c++ c# csharp rust php ruby
kotlin swift scala r matlab perl bash shell powershell html css sql json xml yaml csv markdown http https tcp udp ip rest
restful grpc websocket websockets wifi bluetooth ssh ftp sftp smtp dns tls ssl oauth jwt git github gitlab bitbucket docker
docker-compose npm yarn pip maven gradle nuget make cmake vscode visual-studio intellij eclipse jupyter notebook arduino-ide
cli az-cli azure-cli aws-cli gcloud terraform ansible travis ci cd jenkins-file readme license node nodejs node.js .net
dotnet net framework library sdk api app application system server client user web internet cloud png jpg jpeg gif svg
webp bmp pdf eot otf ttf woff woff2 webfont less scss sass stylus postcss webassembly wasm mit-license apache-license
azure aws amazon google gcp microsoft oracle oci ibm alibaba digitalocean heroku-cli'''.split()}
VENDOR_WORDS = {'azure', 'aws', 'amazon', 'google', 'gcp', 'cloud', 'microsoft', 'oracle', 'oci', 'ibm', 'the'}


def merge_key(name):
    """Same element under vendor-prefixed, spaced or plural spellings: 'Azure Event Hubs' = 'Event Hub'."""
    ws = [w[:-1] if len(w) > 3 and w.endswith('s') and not w.endswith('ss') else w
          for w in re.findall(r'[a-z0-9]+', name.lower()) if w not in VENDOR_WORDS]
    return ''.join(ws) or re.sub(r'[^a-z0-9]', '', name.lower()) or name.strip().lower()  # no ASCII: the name itself


STOP = set('''the and for with from into this that service services system systems module modules layer layers
component components server client data api app application manager handler main core base common util utils
'''.split())


def words(name):
    ws = re.findall(r'[a-z0-9]+', re.sub(r'([a-z])([A-Z])', r'\1 \2', name).lower())
    ws = [w[:-3] + 'y' if len(w) > 4 and w.endswith('ies') else w[:-1] if len(w) > 3 and w.endswith('s') and not w.endswith('ss')
          else w for w in ws]  # users = user, entities = entity
    return {w for w in ws if len(w) >= 3 and w not in STOP}


def not_element(name, config=False):
    """v1.1 change 1.4: evidence items that are not architecture elements by type (C4: a technology is an attribute of an
    element; constants, variables and file names are code details). v3's not_element rules, applied to the evidence."""
    k = re.sub(r'[^a-z0-9]', '', (name or '').lower())
    if not k or k in NOT_ELEMENT or 'license' in k:
        return True
    if re.search(r'\.[A-Za-z0-9]{2,5}$', name.strip()) and not re.search(r'\.(com|net|org|io|ai|js)$', name.strip(), re.I):
        return True  # a file name
    if re.fullmatch(r'[A-Z0-9_]+', name.strip()) and ('_' in name or len(name.strip()) >= 8):
        return True  # a constant or environment variable
    if config and re.fullmatch(r'[a-z][a-z0-9]*(_[a-z0-9]+)+', name.strip()):
        return True  # a snake_case setting such as agent_shape (Terraform variables, config keys)
    return False


def similar(a, b):
    na, nb = re.sub(r'[^a-z0-9]', '', a.lower()), re.sub(r'[^a-z0-9]', '', b.lower())
    if not na or not nb:  # a name with no ASCII letter or digit (数据库): only the same name is similar
        return a.strip().lower() == b.strip().lower()
    if na == nb:
        return True
    wa, wb = words(a) or {na}, words(b) or {nb}
    match = lambda x, y: x == y or (min(len(x), len(y)) >= 5 and (x.startswith(y) or y.startswith(x)))  # config = configuration
    same_a = {x for x in wa for y in wb if match(x, y)}
    same_b = {y for y in wb for x in wa if match(x, y)}  # counted from both sides, so similar(a, b) == similar(b, a)
    return bool(same_a) and max(len(same_a), len(same_b)) / len(wa | wb) >= 0.5


def name_words(c):
    """Distinctive words of a component's names; a name made only of generic words (Data, Utils) keeps them."""
    names = [c['name']] + c.get('variants', [])
    ws = {w for n in names for w in words(n)}
    if not ws:
        ws = {w[:-1] if len(w) > 3 and w.endswith('s') else w for n in names
              for w in re.findall(r'[a-z0-9]+', n.lower()) if len(w) >= 3}
    return ws
