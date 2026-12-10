"""Fact extractor (component 2 of SLM-ArchView).

One small SLM call per selected file (or per chunk of a large file) lists the architectural facts the file
names, as schema-constrained JSON. A deterministic merge then builds the repository fact inventory.

- Model: any GGUF served by llama.cpp's llama-server, started with `--reasoning off` (thinking off), or the same
  model served by vLLM (thinking is then switched off per request; see llm.py).
- Output is constrained by a JSON schema (response_format). An answer cut off at the token limit
  (finish_reason "length") or that does not parse is never kept: the chunk is split in half and each half
  is asked again, down to 10-line pieces; a half that answers is kept when the other fails, and every
  failure is recorded (error, partial_errors). Lines over LINE_CHARS are cut into numbered pieces.
- Each element name must appear in the cited file (case-insensitive); unverified facts are kept but flagged.
- Merge: union over files; duplicates joined only on the same normalised name or a fixed technology alias.
  Nothing is ranked or shortened away.
- Cache: one answer per (model tag, call identity, prompt and schema, file, chunk text); see cache_key.

Usage:
  python -m viewsmith.indexing.fact_extractor <repo_dir> <selection.json> --server http://127.0.0.1:8090 --model-tag 9b --out <dir>
"""
import argparse
import hashlib
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor

from viewsmith import jsonio
from viewsmith.llm import RequestRejected, ask_with_usage, call_identity
from viewsmith.sanitize import sanitize_text

ELEMENT_KINDS = ['service', 'server', 'client', 'database', 'queue', 'external_service', 'technology',
                 'deployment_resource', 'subsystem', 'package', 'class', 'function', 'actor']
RELATION_KINDS = ['calls', 'http', 'reads_writes', 'publishes_subscribes', 'deploys_to', 'contains',
                  'depends_on', 'inherits']

SCHEMA = {
    'type': 'object',
    'properties': {
        'elements': {'type': 'array', 'maxItems': 40, 'items': {
            'type': 'object',
            'properties': {'name': {'type': 'string', 'maxLength': 80},
                           'kind': {'type': 'string', 'enum': ELEMENT_KINDS},
                           'line': {'type': 'integer'}},
            'required': ['name', 'kind', 'line']}},
        'relations': {'type': 'array', 'maxItems': 40, 'items': {
            'type': 'object',
            'properties': {'source': {'type': 'string', 'maxLength': 80},
                           'target': {'type': 'string', 'maxLength': 80},
                           'kind': {'type': 'string', 'enum': RELATION_KINDS},
                           'line': {'type': 'integer'}},
            'required': ['source', 'target', 'kind', 'line']}},
    },
    'required': ['elements', 'relations'],
}

ANSWER_TOKENS = 1600  # the answer alone; with thinking on, llm.py adds THINK_BUDGET

SYSTEM = """You list the architecture facts named in ONE file of a software repository.
Elements: the parts of the system this file defines, configures, deploys or connects to:
services, servers, clients, databases, queues and brokers, external services and APIs,
runtime technologies (web servers, frameworks that run as components), cloud and deployment resources,
sub-systems, packages or modules, and the main classes or functions of source code.
Also people or systems that use it (actor), if the file names them.
Do not list local variables, small helpers, test fixtures, or libraries used only as utilities.
Relations: only links the file itself shows (a call, an HTTP request, a read or write, a message,
a deployment, containment, a dependency, inheritance).
Write every name exactly as it is written in the file. "line" is the line number where the name appears.
If the file names nothing architectural, return empty lists."""

ALIASES = {  # fixed technology aliases; extended only from general knowledge, never from evaluation data
    'postgres': 'postgresql', 'pg': 'postgresql', 'mongo': 'mongodb', 'k8s': 'kubernetes', 'es': 'elasticsearch',
    'mysqldb': 'mysql', 'rabbit': 'rabbitmq', 'gcp': 'googlecloud', 'aws': 'amazonwebservices',
}
CHUNK_CHARS = 16000  # about 4k tokens per call


# Last parts that name a role, not a thing: frontend/service and backend/service are two parts of a monorepo.
ROLE_WORDS = {'service', 'services', 'server', 'api', 'app', 'client', 'web', 'worker', 'backend', 'frontend', 'core',
              'common', 'ui', 'src', 'main', 'lib', 'gateway', 'db', 'database', 'admin', 'auth'}


# A name ending in a file extension is a file, not a qualified name: package.json, nginx.conf and index.html must not
# all become 'json', 'conf', 'html' (which merged unrelated files into one element).
FILE_EXT = re.compile(r'\.(go|py|js|jsx|ts|tsx|mjs|cjs|java|kt|scala|rb|php|cs|rs|c|cc|cpp|h|hpp|swift|dart|lua|ex|exs|'
                      r'json|ya?ml|xml|html?|s?css|less|conf|cfg|ini|toml|lock|txt|md|rst|properties|env|sql|sh|ps1|bat|'
                      r'gradle|tf|proto|graphql|gql|vue|svelte|ipynb|csv|dockerfile)$')


def norm(name):
    # A qualified name (core.MasterDb, pkg::Type, entities/Account) joins its last part when that part is
    # a real name (4+ characters). Added after the first pilot view showed core.MasterDb next to MasterDb.
    # A folder path whose last part is a role word keeps its parent folder (frontend/service -> frontendservice).
    parts = [p for p in re.split(r'\.|::|/|\\', name.strip()) if p]
    folders = [p for p in re.split(r'[/\\]', name.strip()) if p and p not in ('.', '..')]
    if len(folders) > 1 and folders[-1].lower() in ROLE_WORDS and not re.match(r'\w+:', name.strip()):
        name = folders[-2] + folders[-1]
    elif len(parts) > 1 and len(re.sub(r'[^a-z0-9]', '', parts[-1].lower())) >= 4 and not FILE_EXT.search(name.lower()):
        name = parts[-1]
    n = re.sub(r'[^a-z0-9]', '', name.lower())
    return ALIASES.get(n, n)


LINE_CHARS = 2000  # a longer line (minified code, data) is cut into pieces, each with its line number


def chunks(text):
    """(first line number, body) pieces of about CHUNK_CHARS, each line prefixed with its number. A line longer than
    LINE_CHARS becomes several numbered pieces, so no chunk grows past the limit and citations keep the line."""
    out, cur, size, start = [], [], 0, 1
    for i, line in enumerate(text.splitlines(), 1):
        for k in range(0, max(len(line), 1), LINE_CHARS):
            if not cur:
                start = i
            piece = line[k:k + LINE_CHARS]
            cur.append(f'{i}: {piece}')
            size += len(piece) + 8
            if size >= CHUNK_CHARS:
                out.append((start, '\n'.join(cur)))
                cur, size = [], 0
    if cur:
        out.append((start, '\n'.join(cur)))
    return out or [(1, '')]


def ask(server, path, body):
    msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': f'File: {path}\n\n{body}'}]
    # no seed: temperature 0 (the v1.1 request had none either); llm.py adds the vLLM-only fields
    content, finish, usage, dt = ask_with_usage(server, msgs, ANSWER_TOKENS, 0, None, SCHEMA, schema_name='facts')
    if finish == 'length':
        raise TooLong(dt, usage)
    return json.loads(content), dt, usage.get('prompt_tokens', 0), usage.get('completion_tokens', 0)


class TooLong(Exception):
    """The answer hit the token limit, so its JSON is cut off."""

    def __init__(self, dt, usage):
        super().__init__('answer hit the token limit' + (' while thinking (ARCHVIEW_THINK_BUDGET)'
                                                         if usage.get('cut_in_thinking') else ''))
        self.dt, self.usage = dt, usage


MIN_SPLIT_LINES = 10


class NoValidPiece(Exception):
    """No piece of a split chunk gave valid JSON: a property of the chunk, so asking again gives the same."""


# Failures that come from the chunk itself and recur on every attempt. Anything else (HTTP errors, timeouts) is
# passing: it fails the whole chunk, which is then not cached as done and is asked again on the next run.
LASTING = (TooLong, json.JSONDecodeError, NoValidPiece, RequestRejected)


def ask_split(server, rel, body, depth=0):
    """Ask once; if the answer is cut off or does not parse, split the chunk in two halves and ask for each.
    Returns merged facts, cost, the number of splits and the errors of pieces that failed: a half that answers is
    kept when the other fails. Raises only when no piece gave valid JSON."""
    try:
        facts, dt, pt, ct = ask(server, rel, body)
        return facts, dt, pt, ct, 0, []
    except (TooLong, json.JSONDecodeError) as e:
        dt0 = getattr(e, 'dt', 0)
        lines = body.splitlines()
        if len(lines) < 2 * MIN_SPLIT_LINES or depth >= 4:
            raise
        half = len(lines) // 2
        out = {'elements': [], 'relations': []}
        u0 = getattr(e, 'usage', {})  # the cut-off call was paid for too
        dt, pt, ct, splits, errors, ok = dt0, u0.get('prompt_tokens', 0), u0.get('completion_tokens', 0), 1, [], 0
        for part in ('\n'.join(lines[:half]), '\n'.join(lines[half:])):
            try:
                f, d, p, c, s, errs = ask_split(server, rel, part, depth + 1)
            except LASTING as err:  # this half cannot be answered; the other may still answer
                errors.append(f'lines from {part.split(":", 1)[0]}: {err}'[:200])
                continue
            ok += 1
            out['elements'] += f.get('elements', [])
            out['relations'] += f.get('relations', [])
            dt, pt, ct, splits, errors = dt + d, pt + p, ct + c, splits + s, errors + errs
        if not ok:
            raise NoValidPiece('; '.join(errors)[:300])
        return out, dt, pt, ct, splits, errors


def cache_key(server, tag, rel, start, body):
    """Everything that decides the answer: the model and how it is asked (llm.call_identity), the prompt, schema and
    answer limit, and the chunk. A change to any of them is a new key, so a stale answer is never reused."""
    ident = json.dumps({'tag': tag, 'call': call_identity(server), 'system': SYSTEM, 'schema': SCHEMA,
                        'answer_tokens': ANSWER_TOKENS, 'file': rel, 'start': start}, sort_keys=True)
    return hashlib.sha256((ident + '\n' + body).encode()).hexdigest()[:24]


def one_call(server, tag, outdir, rel, start, body):
    key = cache_key(server, tag, rel, start, body)
    cpath = os.path.join(outdir, 'cache', key + '.json')
    if os.path.exists(cpath):
        try:
            rec = json.load(open(cpath))
        except ValueError:  # an unreadable cache file (older runs wrote non-atomically) is asked again
            rec = {'error': 'unreadable cache file'}
        if not rec.get('error'):
            return rec  # failed answers are retried, valid ones reused
    try:
        facts, dt, pt, ct, splits, errors = ask_split(server, rel, body)
        rec = {'file': rel, 'chunk_start': start, 'facts': facts, 'seconds': dt,
               'prompt_tokens': pt, 'completion_tokens': ct, 'splits': splits, 'error': None,
               'partial_errors': errors}
    except Exception as e:  # keep going; record the failure (a passing one is marked, so prepare redoes the repo)
        rec = {'file': rel, 'chunk_start': start, 'facts': {'elements': [], 'relations': []},
               'seconds': 0, 'prompt_tokens': 0, 'completion_tokens': 0, 'splits': 0, 'error': str(e)[:300],
               'passing': not isinstance(e, LASTING)}
    jsonio.dump(rec, cpath)
    return rec


def extract(repo, selection, server, tag, outdir, workers=1):
    os.makedirs(os.path.join(outdir, 'cache'), exist_ok=True)
    files = [s['file'] for s in json.load(open(selection))['selected']]
    jobs, texts = [], {}
    unread = []
    for rel in files:
        try:
            raw_text = open(os.path.join(repo, rel), encoding='utf-8', errors='ignore').read()
        except OSError as e:  # recorded like a failed call; the other files go on
            unread.append({'file': rel, 'chunk_start': 1, 'facts': {'elements': [], 'relations': []}, 'seconds': 0,
                           'prompt_tokens': 0, 'completion_tokens': 0, 'splits': 0, 'error': f'unreadable: {e}'[:300]})
            continue
        text, _ = sanitize_text(rel, raw_text)  # contamination hygiene again at read time (docs, notebooks, data URIs)
        texts[rel] = text.lower()
        for start, body in chunks(text):
            jobs.append((rel, start, body))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        recs = unread + list(pool.map(lambda j: one_call(server, tag, outdir, *j), jobs))
    per_file, log = [], []
    for rec in recs:
        for e in rec['facts'].get('elements', []):
            e['verified'] = e['name'].lower() in texts[rec['file']]
        per_file.append(rec)
        log.append({k: rec.get(k, 0) for k in ('file', 'chunk_start', 'seconds', 'prompt_tokens', 'completion_tokens', 'splits', 'error',
                                              'partial_errors', 'passing')})
    return per_file, log


def merge(per_file):
    inv = {}
    rels = {}
    for rec in per_file:
        for e in rec['facts'].get('elements', []):
            k = norm(e['name'])
            if not k:
                continue
            item = inv.setdefault(k, {'id': None, 'names': [], 'kinds': {}, 'files': [], 'verified': False})
            if e['name'] not in item['names']:
                item['names'].append(e['name'])
            item['kinds'][e['kind']] = item['kinds'].get(e['kind'], 0) + 1
            ref = f"{rec['file']}:{e['line']}"
            if ref not in item['files']:
                item['files'].append(ref)
            item['verified'] = item['verified'] or e['verified']
        for r in rec['facts'].get('relations', []):
            a, b = norm(r['source']), norm(r['target'])
            if not a or not b or a == b:
                continue
            rr = rels.setdefault((a, b, r['kind']), {'source': a, 'target': b, 'kind': r['kind'], 'files': []})
            rr['files'].append(f"{rec['file']}:{r['line']}")
    for i, (k, item) in enumerate(sorted(inv.items()), 1):
        item['id'] = i
        item['key'] = k
        item['kind'] = max(item['kinds'], key=item['kinds'].get)
    relations = [r for r in rels.values() if r['source'] in inv and r['target'] in inv]
    return {'elements': sorted(inv.values(), key=lambda x: x['id']), 'relations': relations}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('repo')
    ap.add_argument('selection')
    ap.add_argument('--server', default='http://127.0.0.1:8090')
    ap.add_argument('--model-tag', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=1, help='parallel calls; match llama-server --parallel')
    a = ap.parse_args()
    per_file, log = extract(a.repo, a.selection, a.server, a.model_tag, a.out, a.workers)
    inv = merge(per_file)
    name = os.path.basename(os.path.normpath(a.repo))
    json.dump(inv, open(os.path.join(a.out, f'{name}.inventory.json'), 'w'), indent=1)
    json.dump(log, open(os.path.join(a.out, f'{name}.log.json'), 'w'), indent=1)
    secs = sum(x['seconds'] for x in log)
    print(json.dumps({'repo': name, 'calls': len(log), 'errors': sum(1 for x in log if x['error']),
                      'seconds': round(secs), 'elements': len(inv['elements']),
                      'verified': sum(e['verified'] for e in inv['elements']), 'relations': len(inv['relations'])}))
