"""Roles of a system's own parts by name, for the layered family of styles. Code only, no model.

Used in two places:
- evidence.py: when the spec names a layered, clean, onion, hexagonal or MVC style, folders get their role as an
  evidence hint ("[ring: use cases]"); the SLM may use it, nothing is forced;
- tidy.py rule V8: dependency arrows between layers follow the style's rule.

The role words restate common layer and ring vocabularies, not any repository:
  layered: presentation -> business/application -> data access (Buschmann et al. 1996, Layers; Fowler 2002, PoEAA)
  clean:   frameworks/drivers -> interface adapters -> use cases -> entities; dependencies point inward (Martin 2017)
  onion:   infrastructure -> application services -> domain services -> domain model (Palermo 2008)
  MVC:     view / controller / model (Krasner and Pope 1988)
"""
import re

# role -> words that name it (matched as whole words of a split name, also with a plural -s: api = apis)
ROLE_WORDS = {
    'presentation': ['presentation', 'ui', 'view', 'views', 'page', 'pages', 'screen', 'screens', 'frontend', 'front',
                     'web', 'client', 'gui', 'template', 'templates', 'component', 'components', 'presenter', 'cli'],
    'api': ['controller', 'controllers', 'route', 'routes', 'router', 'routers', 'handler', 'handlers', 'endpoint',
            'endpoints', 'api', 'rest', 'resource', 'resources', 'boundary', 'adapter', 'adapters', 'port', 'ports'],
    'application': ['usecase', 'usecases', 'use', 'case', 'cases', 'application', 'service', 'services', 'interactor',
                    'interactors', 'workflow', 'business', 'logic', 'facade', 'facades', 'manager'],
    'domain': ['entity', 'entities', 'domain', 'model', 'models', 'core', 'aggregate', 'aggregates'],
    'data_access': ['repository', 'repositories', 'repo', 'dao', 'daos', 'persistence', 'storage', 'store', 'db',
                    'database', 'orm', 'gateway', 'gateways', 'mapper', 'mappers', 'datasource', 'provider', 'providers'],
    'infrastructure': ['infrastructure', 'infra', 'framework', 'frameworks', 'driver', 'drivers', 'config', 'configuration',
                       'deploy', 'deployment', 'external'],
}
# position in each style; for 'down' styles arrows go from a lower number to a higher one, for 'in' styles from a
# higher number (outer ring) to a lower one (inner ring)
LAYERED = {'presentation': 0, 'api': 1, 'application': 2, 'domain': 3, 'data_access': 4}
CLEAN = {'domain': 0, 'application': 1, 'api': 2, 'presentation': 2, 'data_access': 2}  # frameworks left out: arrows to
# a database or web framework are uses, not source dependencies, so the inward rule is applied to rings 0-2 only
MVC = {'presentation': 'view', 'api': 'controller', 'domain': 'model', 'data_access': 'model', 'application': 'controller'}
RING_NAME = {0: 'entities', 1: 'use cases', 2: 'interface adapters'}
LAYER_NAME = {0: 'presentation', 1: 'API', 2: 'business logic', 3: 'domain', 4: 'data access'}
STYLE_FAMILY = {'layered': 'layered', 'clean': 'clean', 'onion': 'clean', 'hexagonal': 'clean', 'MVC': 'mvc',
                'MVVM': 'mvc', 'MVI': 'mvc'}


def tokens(name):
    s = re.sub(r'([a-z])([A-Z])', r'\1 \2', name or '')
    return re.findall(r'[a-z0-9]+', s.lower())


def role_of(name):
    """The role a name states, or None. 'Use case' is read before 'case'; the last matching word of a path wins
    (internal/usecase/repository -> data_access)."""
    toks = tokens(name)
    for i in range(len(toks) - 1):  # 'use case(s)' read as one word, in its place, so a later role word still wins
        if toks[i] == 'use' and toks[i + 1] in ('case', 'cases'):
            toks[i], toks[i + 1] = 'usecase', ''
    hit = None
    for t in toks:
        for role, ws in ROLE_WORDS.items():
            if (t in ws or (t.endswith('s') and t[:-1] in ws)) and t not in ('use', 'uses', 'case', 'cases'):
                hit = role
    return hit


def family(spec):
    for s in str(spec.get('Architectural Styles', '')).split(','):
        f = STYLE_FAMILY.get(s.strip())
        if f:
            return f
    return None


def hint(name, fam):
    r = role_of(name)
    if not r or not fam:
        return ''
    if fam == 'clean':
        return f'ring: {RING_NAME[CLEAN[r]]}' if r in CLEAN else ''
    if fam == 'layered':
        return f'layer: {LAYER_NAME[LAYERED[r]]}' if r in LAYERED else ''
    return f'MVC part: {MVC[r]}' if r in MVC else ''


def rank(name, fam):
    r = role_of(name)
    table = CLEAN if fam == 'clean' else LAYERED if fam == 'layered' else None
    return table.get(r) if table and r else None
