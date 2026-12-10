"""Step B of the proposed approach: the view contract (IEEE 42010 viewpoint, made explicit for one view).

From the view specification only (never the ground truth), it states:
- the concern the view answers (Concern), as a viewpoint rule: what kind of elements such a view is made of;
- the architectural style (Architectural Styles), as a style card: which elements the style prescribes and how they
  are named (the layers of a layered or clean architecture, model / view / controller, producers / broker / consumers);
- behaviour (Behavior): static structure, or the participants of a scenario;
- level of detail and size (Granularity), as before;
- the allowed element types, used as the type enum of step C's JSON schema (constrained decoding), so the model
  cannot answer a deployment view with code modules.

The rules restate textbook viewpoint and style definitions (Views and Beyond, Clements et al. 2010; C4; the 42010
viewpoint catalogue) in one or two sentences each. No ground-truth view was used to write them.
"""
from viewsmith.names import LEVEL_TEXT, NATURE_TO_KINDS, SIZE

CONCERN = {
    'deployment': ('Deployment view: where the system runs. Elements are runtime and infrastructure nodes (machines, '
                   'containers, cloud services, networks, data stores), the external systems they talk to and the users. '
                   'Code modules are not elements of this view.',
                   {'deployment_resource', 'server', 'database', 'queue', 'external_service', 'external_system', 'client',
                    'technology', 'service'}),
    'control_flow': ('Control-flow view: who calls or triggers whom at run time. Elements are the runtime participants '
                     '(users, clients, services, modules, external systems) of the main use case.',
                     {'client', 'service', 'server', 'external_service', 'external_system', 'database', 'queue', 'subsystem'}),
    'data_flow': ('Data-flow view: how data moves. Elements are data sources, processing stages, data stores and sinks.',
                  {'external_service', 'external_system', 'service', 'database', 'data_store', 'queue', 'process_step'}),
    'connectivity': ('Connectivity view: how the parts communicate. Elements are the communicating endpoints, networks, '
                     'brokers and gateways.',
                     {'client', 'server', 'service', 'deployment_resource', 'queue', 'external_service', 'external_system'}),
    'security': ('Security view: what protects what. Elements are the parts inside and outside trust boundaries, and the '
                 'security mechanisms (authentication, gateways, firewalls, secret stores).',
                 {'client', 'server', 'service', 'deployment_resource', 'external_service', 'external_system', 'database'}),
    'performance': ('Performance view: what carries the load. Elements are the processing units, caches, queues, load '
                    'balancers and data stores on the critical path.',
                    {'server', 'service', 'deployment_resource', 'queue', 'database', 'client', 'external_service'}),
    'general': ('General view: the main building blocks of the system and how they depend on each other.', set()),
}

# A layer or ring is a set of modules (Views and Beyond, layered style), so when the
# view nests, its members are shown inside it rather than four empty layer boxes.
_PARTS = ('The view nests components: show each layer (ring, part) as a container and name its main parts from the '
          'repository (two to four per layer, for example controllers, use cases, repositories, models, the database) '
          'as the components inside it. The components you list are these parts (and the layers as well).')
LAYER_STYLES = {'layered', 'clean', 'hexagonal', 'onion', 'MVC', 'MVVM', 'MVI'}

STYLE = {
    'client-server': ('Client-server style: show the clients, the server side (split into its main parts if the level '
                      'asks for it) and the data stores the server uses.', {'client', 'server', 'service', 'database'}),
    'layered': ('Layered style: the layers, named by their role (for example presentation, business logic, data '
                'access), each layer using only the one below.', {'layer'}),
    'clean': ('Clean architecture: the main elements are its rings, named by role: entities, use cases, interface '
              'adapters (controllers, repositories, presenters, validators) and frameworks and drivers (web, database). '
              'Do not answer with frontend / backend tiers. Dependencies point inward, toward the entities.',
              {'layer', 'package', 'class', 'database'}),
    'hexagonal': ('Hexagonal style: the application core, its ports, and the adapters on each side.',
                  {'layer', 'package', 'service', 'database'}),
    'onion': ('Onion style: the concentric layers (domain model, domain services, application services, '
              'infrastructure).', {'layer', 'package'}),
    'MVC': ('MVC style: the main elements are the model, view and controller parts (and the data store the model '
            'uses), named after the repository\'s own parts.', {'package', 'class', 'layer', 'database'}),
    'MVVM': ('MVVM style: model, view and view-model parts.', {'package', 'class', 'layer'}),
    'MVI': ('MVI style: model, view and intent parts.', {'package', 'class', 'layer'}),
    'SOA': ('Service-oriented style: each service is an element, with the bus or gateway between them and the data '
            'stores they own.', {'service', 'queue', 'database', 'external_service'}),
    'microservices': ('Microservices style: each microservice is an element, with the API gateway, the message broker '
                      'and each service\'s own data store.', {'service', 'queue', 'database', 'deployment_resource'}),
    'event-driven': ('Event-driven style: event producers, the event channel or broker, and event consumers.',
                     {'service', 'queue', 'external_service'}),
    'publish-subscribe': ('Publish-subscribe style: publishers, the broker or topic, and subscribers.',
                          {'service', 'queue', 'client'}),
    'pipes-and-filters': ('Pipes-and-filters style: the processing stages (filters) in their order, joined by pipes.',
                          {'process_step', 'service'}),
    'map-reduce': ('Map-reduce style: input, map, shuffle, reduce and output stages.', {'process_step'}),
    'rest': ('REST style: the clients, the REST API and the resources or services behind it.',
             {'client', 'service', 'database'}),
    'P2P': ('Peer-to-peer style: the peers and the network or protocol joining them.', {'client', 'server', 'service'}),
    'smart-contracts': ('Smart-contract style: the contracts, the chain they run on, and the clients or wallets that '
                        'call them.', {'class', 'external_service', 'client'}),
}

NATURE_EXTRA = {'layers': {'layer'}, 'steps': {'process_step'}, 'processes': {'process_step'},
                'DBs': {'data_store'}, 'data': {'data_store'}}
ALWAYS = {'actor', 'external_system'}  # users and outside systems belong in most views


def split(v):
    return [x.strip() for x in str(v or '').split(',') if x.strip() and x.strip() != 'NA']


def contract(spec):
    """Returns (text for the prompt, allowed element types)."""
    gran = str(spec.get('Granularity', '')).strip()
    types = set(ALWAYS)
    for n in split(spec.get('Components Nature')):
        types |= NATURE_TO_KINDS.get(n, set()) | NATURE_EXTRA.get(n, set())
    lines = []
    for c in split(spec.get('Concern')):
        if c in CONCERN:
            lines.append(CONCERN[c][0]); types |= CONCERN[c][1]
    for s in split(spec.get('Architectural Styles')):
        if s in STYLE:
            card = STYLE[s][0]
            if s in LAYER_STYLES and str(spec.get('Nested Components?', '')).strip().lower().startswith('y'):
                card = card.replace('the main elements are', 'the containers are').replace('the main elements ARE',
                                                                                           'the containers are')
            lines.append(card); types |= STYLE[s][1]
    if set(split(spec.get('Architectural Styles'))) & LAYER_STYLES and \
            str(spec.get('Nested Components?', '')).strip().lower().startswith('y'):
        lines.append(_PARTS)
    beh = split(spec.get('Behavior'))
    if 'dynamic' in beh:
        lines.append('The view shows behaviour: choose the participants of the main scenario; their interactions are '
                     'ordered in a later step.')
    else:
        lines.append('The view shows static structure.')
    if split(spec.get('Architectural Styles')):
        lines.append('Where the style names its elements, follow the style even if the level of detail below says otherwise.')
    if str(spec.get('Architecture Scope', '')).strip().lower() == 'part':  # Rozanski and Woods: scope
        lines.append('The view covers one part of the system: show that part\'s components and the elements it talks to '
                     'directly, at the same level of abstraction as a view of the whole system (not its source files).')
    lines.append(f'Level of detail: {LEVEL_TEXT.get(gran, LEVEL_TEXT["medium"])}.')
    lines.append(f'Number of components: {SIZE.get(gran, "8 to 16")}.')
    lines.append(f'Component types allowed in this view: {", ".join(sorted(types))}.')
    return '\n'.join(lines), sorted(types)
