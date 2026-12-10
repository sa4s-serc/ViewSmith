"""Inventory cleaning (between the fact extractor's merge and the evidence step). No model.

Elements that config_facts.py parsed from infrastructure code, SDK calls or manifests are never dropped.
Every rule is about what kind of name something is, never about a particular repository or ground-truth element.
Each removed or merged element is recorded with the rule that removed it, so the cleaning can be audited.

Drop rules (an element is dropped when the rule holds for it):
- not_word:       none of its names occurs as a whole word in the files that cite it or in the root README (the
                  extractor's check is a substring test, so "kiban" passed inside "kibana"; the README fallback keeps a
                  part cited only inside an identifier, like Jenkins "agent" at agent_count, that the README names).
- not_a_name:     every name is an e-mail address, a URL or a plain number.
- image_or_diagram_file: every name is an image or diagram file name (arch.png, flow.drawio, c4.puml).
- constant:       every name is an UPPER_CASE_WITH_UNDERSCORE identifier (configuration constants).
- variable:       every cited line uses it as a variable or setting: an assignment (also to a member), a key in a settings file,
                  the value of a setting, a command-line flag or a keyword-argument value. A service defined in a
                  compose/Kubernetes file is a part, not a setting. Cited line numbers may be off by up to
                  LINE_SLACK lines; the nearest line with the name is used.
                  In documentation, a list item "- Name: some words" or a definition line "Name: some words"
                  (prose, no code punctuation) names a part, not a setting.
- standard_lib:   a Python built-in (Exception, dict), or a standard-library module that every citing file imports
                  or includes, judged in the citing file's own language (Python, Node.js, Go, Java, C/C++): a Python
                  `import queue` says nothing about a JavaScript "Queue", nor does a relative import of ./queue.
- test_framework: a test framework (tests are not architecture).
- credits:        an actor cited only in documentation, on a credit line or under a credits heading
                  (author, maintainer, contributors, copyright, thanks).

Merge rules (elements that name the same thing become one):
- version suffix: a trailing API version segment is ignored (scalemgmt/v2 -> scalemgmt).
- client library -> product (also qualified names that start with the library): a fixed map of well-known database and broker client libraries to the product they
  connect to (motor -> mongodb). General knowledge only, never extended from evaluation data. Not when the name is
  the repository's own: a code file or folder of that name, or a cited line that defines it (a robot's "class Motor"
  is not MongoDB's client).

Usage: python -m viewsmith.indexing.fact_inventory <inventory.json> <repo_dir> <out.json>
"""
import builtins
import json
import os
import re
import sys

from viewsmith.indexing.fact_extractor import norm
from viewsmith.sanitize import sanitize_text

CLIENT_TO_PRODUCT = {
    # MongoDB
    'motor': 'mongodb', 'pymongo': 'mongodb', 'mongoose': 'mongodb', 'mongoengine': 'mongodb', 'mgo': 'mongodb',
    'mongodbdriver': 'mongodb',
    # PostgreSQL
    'psycopg': 'postgresql', 'psycopg2': 'postgresql', 'asyncpg': 'postgresql', 'gopg': 'postgresql',
    'pgx': 'postgresql', 'libpq': 'postgresql', 'npgsql': 'postgresql', 'pgpromise': 'postgresql',
    # MySQL / MariaDB
    'pymysql': 'mysql', 'mysqlclient': 'mysql', 'mysqlconnector': 'mysql', 'mysql2': 'mysql',
    'gosqldrivermysql': 'mysql', 'drivermysql': 'mysql', 'aiomysql': 'mysql',
    # Redis
    'redispy': 'redis', 'ioredis': 'redis', 'jedis': 'redis', 'goredis': 'redis', 'aioredis': 'redis',
    'lettuce': 'redis', 'stackexchangeredis': 'redis',
    # Elasticsearch
    'elasticsearchpy': 'elasticsearch', 'elasticsearchdsl': 'elasticsearch',
    # Message brokers
    'pika': 'rabbitmq', 'amqplib': 'rabbitmq', 'kafkapython': 'kafka', 'confluentkafka': 'kafka',
    'kafkajs': 'kafka', 'sarama': 'kafka', 'paho': 'mqtt', 'pahomqtt': 'mqtt',
    # Cloud SDKs
    'boto3': 'amazonwebservices', 'botocore': 'amazonwebservices', 'awssdk': 'amazonwebservices',
    # SQLite
    'sqlite3': 'sqlite', 'bettersqlite3': 'sqlite',
}
TEST_FRAMEWORKS = {'pytest', 'unittest', 'nose', 'nose2', 'jest', 'mocha', 'chai', 'jasmine', 'karma', 'junit',
                   'testng', 'mockito', 'rspec', 'minitest', 'phpunit', 'xunit', 'nunit', 'gtest', 'googletest',
                   'catch2', 'cypress', 'selenium', 'supertest', 'sinon', 'vitest', 'testify', 'gomock'}
NODE_BUILTINS = {'assert', 'async_hooks', 'buffer', 'child_process', 'cluster', 'console', 'constants', 'crypto',
                 'dgram', 'dns', 'domain', 'events', 'fs', 'http', 'http2', 'https', 'inspector', 'module', 'net',
                 'os', 'path', 'perf_hooks', 'process', 'punycode', 'querystring', 'readline', 'repl', 'stream',
                 'string_decoder', 'sys', 'timers', 'tls', 'trace_events', 'tty', 'url', 'util', 'v8', 'vm',
                 'wasi', 'worker_threads', 'zlib'}
C_HEADERS = {'stdio', 'stdlib', 'string', 'stdint', 'stddef', 'stdbool', 'stdarg', 'math', 'time', 'errno',
             'assert', 'ctype', 'limits', 'signal', 'unistd', 'pthread', 'fcntl', 'iostream', 'vector', 'map',
             'memory', 'algorithm', 'functional', 'thread', 'mutex', 'sstream', 'fstream', 'cstdio', 'cstdlib',
             'cstring', 'chrono', 'unordered_map', 'set', 'queue', 'list', 'utility', 'stdexcept', 'socket',
             'netinet', 'arpa', 'sys'}
_PY39_STDLIB = {
    'abc', 'argparse', 'array', 'ast', 'asyncio', 'atexit', 'base64', 'bdb', 'binascii', 'bisect',
    'builtins', 'bz2', 'calendar', 'cgi', 'cgitb', 'chunk', 'cmath', 'cmd', 'code', 'codecs',
    'codeop', 'collections', 'colorsys', 'compileall', 'concurrent', 'configparser', 'contextlib',
    'contextvars', 'copy', 'copyreg', 'cProfile', 'crypt', 'csv', 'ctypes', 'curses', 'dataclasses',
    'datetime', 'dbm', 'decimal', 'difflib', 'dis', 'distutils', 'doctest', 'email', 'encodings',
    'enum', 'errno', 'faulthandler', 'fcntl', 'filecmp', 'fileinput', 'fnmatch', 'fractions',
    'ftplib', 'functools', 'gc', 'getopt', 'getpass', 'gettext', 'glob', 'graphlib', 'grp', 'gzip',
    'hashlib', 'heapq', 'hmac', 'html', 'http', 'imaplib', 'imghdr', 'imp', 'importlib', 'inspect',
    'io', 'ipaddress', 'itertools', 'json', 'keyword', 'lib2to3', 'linecache', 'locale', 'logging',
    'lzma', 'mailbox', 'mailcap', 'marshal', 'math', 'mimetypes', 'mmap', 'modulefinder',
    'multiprocessing', 'netrc', 'nis', 'nntplib', 'numbers', 'operator', 'optparse', 'os',
    'pathlib', 'pdb', 'pickle', 'pickletools', 'pipes', 'pkgutil', 'platform', 'plistlib', 'poplib',
    'posix', 'posixpath', 'pprint', 'profile', 'pstats', 'pty', 'pwd', 'py_compile', 'pyclbr',
    'pydoc', 'queue', 'quopri', 'random', 're', 'readline', 'reprlib', 'resource', 'rlcompleter',
    'runpy', 'sched', 'secrets', 'select', 'selectors', 'shelve', 'shlex', 'shutil', 'signal',
    'site', 'smtpd', 'smtplib', 'sndhdr', 'socket', 'socketserver', 'sqlite3', 'ssl', 'stat',
    'statistics', 'string', 'stringprep', 'struct', 'subprocess', 'sunau', 'symtable', 'sys',
    'sysconfig', 'syslog', 'tabnanny', 'tarfile', 'telnetlib', 'tempfile', 'termios', 'test',
    'textwrap', 'threading', 'time', 'timeit', 'tkinter', 'token', 'tokenize', 'tomllib', 'trace',
    'traceback', 'tracemalloc', 'tty', 'turtle', 'types', 'typing', 'unicodedata', 'unittest',
    'urllib', 'uu', 'uuid', 'venv', 'warnings', 'wave', 'weakref', 'webbrowser', 'wsgiref',
    'xdrlib', 'xml', 'xmlrpc', 'zipapp', 'zipfile', 'zipimport', 'zlib', 'zoneinfo',
}
PY_STDLIB = set(getattr(sys, 'stdlib_module_names', _PY39_STDLIB))
BUILTINS = {n for n in dir(builtins) if not n.startswith('_')}  # Exception, dict, ... (case-sensitive)
GO_STD_TOP = {'bufio', 'bytes', 'context', 'crypto', 'database', 'encoding', 'errors', 'flag', 'fmt', 'io', 'log',
              'math', 'net', 'os', 'path', 'reflect', 'regexp', 'runtime', 'sort', 'strconv', 'strings', 'sync',
              'syscall', 'testing', 'time', 'unicode'}

IMPORT_LINE = re.compile(r'^\s*(import\b|from\s+\S+\s+import\b|#\s*include\b|using\s+[\w.]+\s*;|require\b|'
                         r'.*\brequire\s*\(|package\s+\w+\s*;|"[\w./-]+"\s*$|\w+\s+"[\w./-]+"\s*$)')
CREDIT_LINE = re.compile(r'author|maintain|contribut|copyright|thank|acknowledg|written by|created by|license|@',
                         re.I)
VERSION_SEG = re.compile(r'[/.:]v\d+$', re.I)
COMPOSE_FILE = re.compile(r'(^|/)(docker-)?compose[^/]*\.ya?ml$|(^|/)(k8s|kubernetes|helm|manifests)/', re.I)


def lines_of(repo, rel, cache):
    if rel not in cache:
        try:
            cache[rel] = sanitize_text(rel, open(os.path.join(repo, rel), encoding='utf-8',
                                                 errors='ignore').read())[0].splitlines()  # line-preserving
        except OSError:
            cache[rel] = []
    return cache[rel]


LINE_SLACK = 5  # the extractor's line numbers can be a few lines off


def cited_lines(e, repo, cache):
    """The cited line for each citation; when the name is not on it, the nearest line within LINE_SLACK that has it."""
    out = []
    pats = [word_re(n) for n in e['names']]
    for ref in e['files']:
        rel, _, ln = ref.rpartition(':')
        ls = lines_of(repo, rel, cache)
        i = int(ln) - 1 if ln.isdigit() else -1
        best = ls[i] if 0 <= i < len(ls) else ''
        if not any(p.search(best) for p in pats):
            for d in range(1, LINE_SLACK + 1):
                hit = next((ls[j] for j in (i - d, i + d) if 0 <= j < len(ls) and any(p.search(ls[j]) for p in pats)), None)
                if hit is not None:
                    best = hit
                    break
        out.append((rel, best))
    return out


def word_re(name):
    return re.compile(r'(?<![\w])' + re.escape(name) + r'(?![\w])', re.I)


DOC_EXT = re.compile(r'(?i)\.(md|markdown|rst|adoc)$|(^|/)readme(\.[a-z]+)?$')


def is_variable_use(name, line, doc=False):
    n = re.escape(name)
    if doc and re.search(rf'^\s*([-*+]|\d+[.)])\s+\**{n}\**\s*:\s*\S+\s+\S+', line, re.I):
        return False  # a list item in prose, "- API Gateway: routes requests", names a part
    if doc and re.search(rf'^\s*\**{n}\**\s*:\s*[A-Za-z][^{{}}()\[\]<>;=`"\']*\s[^{{}}()\[\]<>;=`"\']*$', line, re.I):
        return False  # a definition in prose, "Redis: in-memory cache for sessions" (code would have {, (, = ...)
    return bool(re.search(rf'^\s*(export\s+|local\s+|var\s+|let\s+|const\s+|self\.|this\.|\$)?{n}\s*(:[^=]*)?=(?!=)', line, re.I)
                or re.search(rf'\w(->|\.){n}\s*=(?!=)', line, re.I)  # member assignment: conf->backlog = 160
                or re.search(rf'^\s*-?\s*[\w.-]+\s*[:=]\s*["\']?{n}["\']?\s*$', line, re.I)  # a setting's value
                or re.search(rf'^\s*-?\s*["\']?{n}["\']?\s*[:=]', line, re.I)
                or re.search(rf'--{n}\b', line, re.I)
                or re.search(rf'\w\s*=\s*([\w]+\.)*{n}\s*[,)]', line, re.I)  # keyword value, also app.Config.HOST
                or re.search(rf'\$\{{?{n}\}}?', line))


LANG = {'.py': 'py', '.pyi': 'py', '.js': 'js', '.mjs': 'js', '.cjs': 'js', '.jsx': 'js', '.ts': 'js', '.tsx': 'js',
        '.go': 'go', '.c': 'c', '.h': 'c', '.cc': 'c', '.cpp': 'c', '.cxx': 'c', '.hpp': 'c', '.hh': 'c',
        '.java': 'java', '.kt': 'java', '.scala': 'java'}


def top_of(name):
    parts = [p for p in re.split(r'[./:\\]', name.strip().strip('<>"').lower()) if p]
    return re.sub(r'\.h$', '', parts[0]) if parts else ''


def last_of(name):
    parts = [p for p in re.split(r'[./:\\]', name.strip().strip('<>"').lower()) if p]
    return parts[-1] if parts else ''


def std_name(name, lang):
    """Could name a standard module of the language (Go and Java: any name; their import line decides)."""
    top = top_of(name.replace('node:', '', 1))
    return {'py': top in PY_STDLIB, 'js': top in NODE_BUILTINS, 'go': True, 'c': top in C_HEADERS,
            'java': True}.get(lang, False)


GO_STD = '|'.join(sorted(GO_STD_TOP))


def imports(lines, names, lang):
    """The file imports (includes) one of these standard modules, written the way its language writes it:
    Python import/from, Node require/import of a built-in, a Go standard package (net/http names http), a C/C++
    system header <...>, a Java import from java./javax. (java.util.Map names Map)."""
    for n in names:
        if not std_name(n, lang):
            continue
        t, l = re.escape(top_of(n.replace('node:', '', 1))), re.escape(last_of(n))
        rx = {'py': rf'^\s*(import\s+([\w.]+\s*,\s*)*{t}\b|from\s+{t}(\.|\s))',
              'js': rf'(require\s*\(\s*|from\s+|import\s+)[\'"`](node:)?{t}(/[^\'"`]*)?[\'"`]',
              'go': rf'^\s*(import\s+)?(\w+\s+)?"({GO_STD})(/\w+)*"\s*$',
              'c': rf'^\s*#\s*include\s*<{t}(\.h)?(/[^>]*)?>',
              'java': rf'^\s*import\s+(static\s+)?javax?\.(\w+\.)*({t}|{l})\s*;'}[lang]
        for x in lines:
            m = re.search(rx, x, re.I)
            if m and (lang != 'go' or {top_of(n), last_of(n)} & set(re.findall(r'\w+', m.group(0).lower().split('"')[1]))):
                return True
    return False


def std_in_doc(lines, names):
    """Documentation (a tutorial, a README) that shows a standard module imported, in any of these languages."""
    return any(imports(lines, names, lang) for lang in ('py', 'js', 'go', 'c', 'java'))


def heading_above(lines, line):
    i = lines.index(line) if line in lines else -1
    for j in range(i, -1, -1):
        if lines[j].lstrip().startswith('#') or (j + 1 < len(lines) and re.fullmatch(r'\s*[=-]{3,}\s*', lines[j + 1])):
            return lines[j]
    return ''


def readme(repo, cache):
    if '__readme__' not in cache:
        cache['__readme__'] = '\n'.join(sanitize_text(f, open(os.path.join(repo, f), encoding='utf-8',
                                                             errors='ignore').read())[0]
                                       for f in sorted(os.listdir(repo))
                                       if re.match(r'readme', f, re.I) and os.path.isfile(os.path.join(repo, f)))
    return cache['__readme__']


def drop_reason(e, repo, cache):
    names = e['names']
    refs = cited_lines(e, repo, cache)
    texts = {rel: '\n'.join(lines_of(repo, rel, cache)) for rel, _ in refs}
    if not any(word_re(n).search(t) for n in names for t in [*texts.values(), readme(repo, cache)]):
        return 'not_word'
    if all(re.fullmatch(r'\S+@\S+\.\w+|https?://\S+|[\d.,:]+', n.strip()) for n in names):
        return 'not_a_name'
    if all(re.search(r'\.(png|jpe?g|gif|svg|webp|bmp|tiff?|pdf|drawio|dio|vsdx?|puml|plantuml|mmd|mermaid|dot|gv)$', n.strip(), re.I) for n in names):
        return 'image_or_diagram_file'
    if all(re.fullmatch(r'[A-Z][A-Z0-9]*(_[A-Z0-9]+)+', n.strip()) for n in names):
        return 'constant'
    service_key = any(COMPOSE_FILE.search(rel) and any(re.match(rf'\s*{re.escape(n)}\s*:\s*$', line) for n in names)
                      for rel, line in refs)  # a compose/Kubernetes service definition is a part
    if refs and not service_key and all(any(is_variable_use(n, line, bool(DOC_EXT.search(rel))) for n in names)
                                        for rel, line in refs):
        return 'variable'
    if any(n.strip() in BUILTINS for n in names):
        return 'standard_lib'
    langs = {rel: LANG.get(os.path.splitext(rel)[1].lower()) or ('doc' if DOC_EXT.search(rel) else None) for rel, _ in refs}
    if refs and all(langs.values()):
        if all(std_in_doc(lines_of(repo, rel, cache), names) if lang == 'doc' else
               imports(lines_of(repo, rel, cache), names, lang) for rel, lang in langs.items()):
            return 'standard_lib'
    if any(norm(n) in TEST_FRAMEWORKS for n in names):
        return 'test_framework'
    if e['kind'] == 'actor' and refs and all(re.search(r'(^|/)(readme|authors|contributors|docs?/)', rel, re.I)
                                             and (CREDIT_LINE.search(line) or CREDIT_LINE.search(heading_above(
                                                 lines_of(repo, rel, cache), line)))
                                             for rel, line in refs):
        return 'credits'
    return None


CODE_FILE = re.compile(r'(?i)\.(py|pyi|js|mjs|cjs|jsx|ts|tsx|go|c|h|cc|cpp|cxx|hpp|java|kt|scala|cs|fs|rb|php|rs|swift|m|lua|ex|exs|dart)$')
DEFINES = r'\b(class|struct|interface|enum|trait|type|def|func|function|fn|module|object|record)\s+{}\b'


def own_modules(repo, cache):
    """Normalised names of the repository's own code files (without extension) and folders."""
    if '__own__' not in cache:
        own = set()
        for root, dirs, files in os.walk(repo):
            dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d != 'node_modules')
            own |= {re.sub(r'[^a-z0-9]', '', n.lower()) for n in dirs}
            own |= {re.sub(r'[^a-z0-9]', '', os.path.splitext(n)[0].lower()) for n in files if CODE_FILE.search(n)}
        cache['__own__'] = own
    return cache['__own__']


def is_own(lib, e, repo, cache):
    """The name is the repository's own (a robot's "motor"), not the client library: a code file or folder of that
    name, or a cited line that defines it."""
    if lib in own_modules(repo, cache):
        return True
    names = [n for n in e['names'] if re.sub(r'[^a-z0-9]', '', n.lower()) == lib]
    return any(re.search(DEFINES.format(re.escape(n)), line, re.I) for n in names for _, line in cited_lines(e, repo, cache))


def merge_key(e, repo, cache):
    keys = []
    for n in e['names']:
        k = norm(VERSION_SEG.sub('', n.strip()))
        first = re.sub(r'[^a-z0-9]', '', re.split(r'[./:\\]', n.strip().lower())[0])
        lib = k if k in CLIENT_TO_PRODUCT else first if first in CLIENT_TO_PRODUCT else None
        keys.append(CLIENT_TO_PRODUCT[lib] if lib and not is_own(lib, e, repo, cache) else k)  # motor.X.Client -> mongodb
    # products win over the libraries that reach them; otherwise keep the element's own key
    for k in keys:
        if k in CLIENT_TO_PRODUCT.values():
            return k
    return keys[0] if keys and keys[0] else e['key']


def clean(inv, repo):
    cache, log = {}, {'dropped': [], 'merged': []}
    kept = []
    for e in inv['elements']:
        r = None if e.get('config') else drop_reason(e, repo, cache)  # parsed from config: not a model guess
        if r:
            log['dropped'].append({'key': e['key'], 'names': e['names'], 'kind': e['kind'], 'rule': r})
        else:
            kept.append(e)
    groups = {}
    for e in kept:
        groups.setdefault(merge_key(e, repo, cache), []).append(e)
    elements, remap = [], {}
    for k, es in sorted(groups.items()):
        base = {'names': [], 'kinds': {}, 'files': [], 'verified': False, 'key': k}
        for e in es:
            base['names'] += [n for n in e['names'] if n not in base['names']]
            for kd, c in e['kinds'].items():
                base['kinds'][kd] = base['kinds'].get(kd, 0) + c
            base['files'] += [f for f in e['files'] if f not in base['files']]
            base['verified'] = base['verified'] or e['verified']
            remap[e['key']] = k
        base['kind'] = max(base['kinds'], key=base['kinds'].get)
        # the display name is the one that names the merged thing itself (MongoDB, not a client class)
        base['names'].sort(key=lambda n: (re.sub(r'[^a-z0-9]', '', n.lower()) != k, norm(n) != k,
                                          '.' in n or '/' in n, n.islower(), -len(n)))
        if len(es) > 1:
            log['merged'].append({'into': k, 'from': [e['key'] for e in es]})
        elements.append(base)
    for i, e in enumerate(elements, 1):
        e['id'] = i
    rels = {}
    for r in inv['relations']:
        a, b = remap.get(r['source']), remap.get(r['target'])
        if not a or not b or a == b:
            continue
        rr = rels.setdefault((a, b, r['kind']), {'source': a, 'target': b, 'kind': r['kind'], 'files': []})
        rr['files'] += [f for f in r['files'] if f not in rr['files']]
    return {'elements': elements, 'relations': list(rels.values()), 'cleaning': log}


if __name__ == '__main__':
    inv, repo, out = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
    res = clean(inv, repo)
    json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print(json.dumps({'before': len(inv['elements']), 'after': len(res['elements']),
                      'dropped': dict(Counter(d['rule'] for d in res['cleaning']['dropped'])),
                      'merged': len(res['cleaning']['merged'])}))
