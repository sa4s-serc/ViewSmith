"""File selector (component 1 of SLM-ArchView).

Decides which files the fact extractor reads, in which order. No model.

Rules are fixed before any measurement and come from general sources:
- Vendored files: GitHub Linguist's vendor.yml (fetched 2026-10-28), minus the entries that are CI or
  deployment configuration (.github/, Jenkinsfile, Vagrantfile, .gitpod.Dockerfile, dist/ kept out as before),
  because tier 1 needs those. Plus: a sub-directory that is a git submodule, or carries its own LICENSE/COPYING
  file naming a different copyright holder from the root licence, is bundled third-party code (repo.vendored_dirs,
  the one rule shared with steps A and E).
- Generated files: minified bundles, source maps, protobuf/grpc output, lock files, files whose first
  lines say "generated" and "do not edit". A .js/.css file whose lines average over 110 characters is minified
  (Linguist's generated.rb rule, minified_files?), whatever its name: a copied library such as flatpickr.js.
- Tier 1 (read first): infrastructure-as-code, deployment, CI, manifests, READMEs/docs, entry points. At most
  T1_SHARE of the budget, so a docs- or manifest-heavy repository still gets its code read; past that, docs are left
  out first, then the deepest paths (T1_SHARE = 0.6 [hand]; no development repository comes near it, the largest
  has 48).
- Tier 2 (read within budget): the project's own source code, breadth-first over directories,
  then by how many other files mention the file's name.
- Tier 3 (read last): tests.

Changed after the first run on the 13 diagnostic repositories (general gaps, not tuned to any element):
markdown outside docs/ and Jupyter notebooks were dropped as "other"; they are now tier 2.
JSON/YAML over 50 KB is treated as data, not configuration.

Usage: python file_selector.py <repo_dir> [--budget N] > selection.json
"""
import argparse
import json
import os
import re
from collections import defaultdict

from viewsmith.repo import vendored_dirs
from viewsmith.sanitize import diagram_file

LINGUIST_VENDOR = r"""(^|/)cache/
^[Dd]ependencies/
^deps/
(^|/)configure$
(^|/)config\.guess$
(^|/)config\.sub$
(^|/)aclocal\.m4
(^|/)libtool\.m4
(^|/)ltoptions\.m4
(^|/)ltsugar\.m4
(^|/)ltversion\.m4
(^|/)lt~obsolete\.m4
(^|/)dotnet-install\.(ps1|sh)$
(^|/)cpplint\.py
(^|/)node_modules/
(^|/)\.yarn/releases/
(^|/)\.yarn/plugins/
(^|/)\.yarn/sdks/
(^|/)\.yarn/versions/
(^|/)\.yarn/unplugged/
(^|/)_esy$
(^|/)bower_components/
^rebar$
(^|/)erlang\.mk
(^|/)Godeps/_workspace/
(^|/)testdata/
(^|/)\.indent\.pro
(\.|-)min\.(js|css)$
([^\s]*)import\.(css|less|scss|styl)$
(^|/)bootstrap([^/.]*)(\..*)?\.(js|css|less|scss|styl)$
(^|/)custom\.bootstrap([^\s]*)(js|css|less|scss|styl)$
(^|/)font-?awesome\.(css|less|scss|styl)$
(^|/)font-?awesome/.*\.(css|less|scss|styl)$
(^|/)foundation\.(css|less|scss|styl)$
(^|/)normalize\.(css|less|scss|styl)$
(^|/)skeleton\.(css|less|scss|styl)$
(^|/)[Bb]ourbon/.*\.(css|less|scss|styl)$
(^|/)animate\.(css|less|scss|styl)$
(^|/)materialize\.(css|less|scss|styl|js)$
(^|/)select2/.*\.(css|scss|js)$
(^|/)bulma\.(css|sass|scss)$
(3rd|[Tt]hird)[-_]?[Pp]arty/
(^|/)vendors?/
(^|/)[Ee]xtern(als?)?/
(^|/)[Vv]+endor/
^debian/
(^|/)run\.n$
(^|/)bootstrap-datepicker/
(^|/)jquery([^.]*)\.js$
(^|/)jquery\-\d\.\d+(\.\d+)?\.js$
(^|/)jquery\-ui(\-\d\.\d+(\.\d+)?)?(\.\w+)?\.(js|css)$
(^|/)jquery\.(ui|effects)\.([^.]*)\.(js|css)$
(^|/)jquery\.fn\.gantt\.js
(^|/)jquery\.fancybox\.(js|css)
(^|/)fuelux\.js
(^|/)jquery\.fileupload(-\w+)?\.js$
(^|/)jquery\.dataTables\.js
(^|/)bootbox\.js
(^|/)pdf\.worker\.js
(^|/)slick\.\w+.js$
(^|/)Leaflet\.Coordinates-\d+\.\d+\.\d+\.src\.js$
(^|/)leaflet\.draw-src\.js
(^|/)leaflet\.draw\.css
(^|/)Control\.FullScreen\.css
(^|/)Control\.FullScreen\.js
(^|/)leaflet\.spin\.js
(^|/)wicket-leaflet\.js
(^|/)\.sublime-project
(^|/)\.sublime-workspace
(^|/)\.vscode/
(^|/)prototype(.*)\.js$
(^|/)effects\.js$
(^|/)controls\.js$
(^|/)dragdrop\.js$
(.*?)\.d\.ts$
(^|/)mootools([^.]*)\d+\.\d+.\d+([^.]*)\.js$
(^|/)dojo\.js$
(^|/)MochiKit\.js$
(^|/)yahoo-([^.]*)\.js$
(^|/)yui([^.]*)\.js$
(^|/)ckeditor\.js$
(^|/)tiny_mce([^.]*)\.js$
(^|/)tiny_mce/(langs|plugins|themes|utils)
(^|/)ace-builds/
(^|/)fontello(.*?)\.css$
(^|/)MathJax/
(^|/)Chart\.js$
(^|/)[Cc]ode[Mm]irror/(\d+\.\d+/)?(lib|mode|theme|addon|keymap|demo)
(^|/)shBrush([^.]*)\.js$
(^|/)shCore\.js$
(^|/)shLegacy\.js$
(^|/)angular([^.]*)\.js$
(^|\/)d3(\.v\d+)?([^.]*)\.js$
(^|/)react(-[^.]*)?\.js$
(^|/)flow-typed/.*\.js$
(^|/)modernizr\-\d\.\d+(\.\d+)?\.js$
(^|/)modernizr\.custom\.\d+\.js$
(^|/)knockout-(\d+\.){3}(debug\.)?js$
(^|/)docs?/_?(build|themes?|templates?|static)/
(^|/)admin_media/
(^|/)env/
(^|/)fabfile\.py$
(^|/)waf$
(^|/)\.osx$
\.xctemplate/
\.imageset/
(^|/)Carthage/
(^|/)Sparkle/
(^|/)Crashlytics\.framework/
(^|/)Fabric\.framework/
(^|/)BuddyBuildSDK\.framework/
(^|/)Realm\.framework
(^|/)RealmSwift\.framework
(^|/)\.gitattributes$
(^|/)\.gitignore$
(^|/)\.gitmodules$
(^|/)gradlew$
(^|/)gradlew\.bat$
(^|/)gradle/wrapper/
(^|/)mvnw$
(^|/)mvnw\.cmd$
(^|/)\.mvn/wrapper/
-vsdoc\.js$
\.intellisense\.js$
(^|/)jquery([^.]*)\.validate(\.unobtrusive)?\.js$
(^|/)jquery([^.]*)\.unobtrusive\-ajax\.js$
(^|/)[Mm]icrosoft([Mm]vc)?([Aa]jax|[Vv]alidation)(\.debug)?\.js$
(^|/)[Pp]ackages\/.+\.\d+\/
(^|/)extjs/
(^|/)html5shiv\.js$
(^|/)[Tt]ests?/fixtures/
(^|/)[Ss]pecs?/fixtures/
(^|/)cordova([^.]*)\.js$
(^|/)cordova\-\d\.\d(\.\d)?\.js$
(^|/)foundation(\..*)?\.js$
(^|/)\.[Dd][Ss]_[Ss]tore$
(^|/)inst/extdata/
(^|/)octicons\.css
(^|/)sprockets-octicons\.scss
(^|/)activator$
(^|/)activator\.bat$
(^|/)proguard\.pro$
(^|/)proguard-rules\.pro$
(^|/)puphpet/
(^|/)\.google_apis/
(^|/)\.obsidian/
(^|/)\.teamcity/
(^|/)xvba_modules/"""
# Left out on purpose (CI/deployment config that tier 1 needs): (^|/)\.github/  (^|/)Jenkinsfile$
# (^|/)Vagrantfile$  (^|/)\.gitpod\.Dockerfile$  (^|/)dist/ (build output, handled as generated below)
VENDOR_RES = [re.compile(p) for p in LINGUIST_VENDOR.splitlines() if p.strip()]

SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache', 'venv', '.venv', 'dist', 'build', 'target', '.idea', '.history',
             '.ipynb_checkpoints',
             '.terraform', '.serverless', '.aws-sam'}  # downloaded modules and packaged copies made by deploy tools
T1_SHARE = 0.6
GENERATED_RES = [re.compile(p) for p in [
    r'\.min\.(js|css)$', r'\.(js|css)\.map$', r'_pb2(_grpc)?\.py$', r'\.pb\.(go|cc|h)$', r'\.pb\.gw\.go$',
    r'(^|/)(package-lock\.json|yarn\.lock|pnpm-lock\.yaml|composer\.lock|Pipfile\.lock|poetry\.lock|go\.sum|Cargo\.lock|Gemfile\.lock|Gopkg\.lock)$',
]]
BINARY_EXT = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.svg', '.webp', '.tiff', '.pdf', '.ppt', '.pptx', '.doc', '.docx',
              '.xls', '.xlsx', '.zip', '.tar', '.gz', '.bz2', '.xz', '.7z', '.rar', '.jar', '.war', '.ear', '.exe', '.dll', '.so',
              '.dylib', '.a', '.lib', '.o', '.obj', '.bin', '.dat', '.class', '.pyc', '.mp3', '.wav', '.mp4', '.mov', '.avi',
              '.ttf', '.otf', '.woff', '.woff2', '.eot', '.pkl', '.pickle', '.npy', '.npz', '.h5', '.onnx', '.pt', '.pth', '.ckpt',
              '.tflite', '.parquet', '.avro', '.orc', '.sqlite', '.db', '.mat', '.feather', '.csv', '.tsv', '.drawio', '.vsdx'}
# Architecture diagram sources (by extension, by content, or mingrammer diagram code) are never read, since one of
# them may be the ground-truth view itself: sanitize.diagram_file.

CODE_EXT = {'.py', '.java', '.kt', '.kts', '.scala', '.go', '.rs', '.c', '.h', '.cc', '.cpp', '.hpp', '.cs', '.fs', '.vb', '.js', '.jsx',
            '.ts', '.tsx', '.mjs', '.cjs', '.vue', '.svelte', '.rb', '.php', '.swift', '.m', '.mm', '.dart', '.ex', '.exs', '.erl',
            '.clj', '.lua', '.r', '.jl', '.sh', '.bash', '.ps1', '.groovy', '.sol', '.proto', '.graphql', '.gql', '.sql', '.apex',
            '.cls', '.trigger', '.html', '.ino', '.zig', '.nim', '.hs', '.ml', '.elm'}

T1_NAME = re.compile(r'''(?ix)(^|/)(
    dockerfile[^/]* | [^/]*\.dockerfile | docker-compose[^/]*\.ya?ml | compose\.ya?ml |
    jenkinsfile | vagrantfile | makefile | procfile | \.gitlab-ci\.ya?ml | \.travis\.ya?ml | azure-pipelines[^/]*\.ya?ml |
    bitbucket-pipelines\.ya?ml | cloudbuild\.ya?ml | appveyor\.ya?ml | app\.ya?ml | serverless\.ya?ml | template\.ya?ml |
    samconfig\.toml | netlify\.toml | vercel\.json | fly\.toml | heroku\.yml | app\.json | chart\.yaml | values[^/]*\.ya?ml |
    kustomization\.ya?ml | skaffold\.ya?ml | nginx[^/]*\.conf | [^/]*\.tf | [^/]*\.tfvars | [^/]*\.bicep | [^/]*\.hcl |
    package\.json | pom\.xml | build\.gradle(\.kts)? | settings\.gradle(\.kts)? | go\.mod | gopkg\.toml | cargo\.toml |
    requirements[^/]*\.txt | setup\.py | setup\.cfg | pyproject\.toml | pipfile | environment\.ya?ml | composer\.json |
    gemfile | [^/]*\.csproj | [^/]*\.sln | mix\.exs | build\.sbt | pubspec\.yaml | cmakelists\.txt | meson\.build |
    application[^/]*\.(ya?ml|properties) | settings\.py | config\.(ya?ml|toml|json|js|ts) | \.env\.example | [^/]*\.env\.sample |
    readme[^/]* | architecture[^/]* | design[^/]*\.md | contributing\.md )$''')
T1_DIR = re.compile(r'(?i)(^|/)(\.github/workflows|\.circleci|k8s|kubernetes|helm|charts|deploy(ment)?s?|infra(structure)?|terraform|'
                    r'ansible|cloudformation|manifests|docker|ops|\.ebextensions|arm|bicep)/')
DOC_RE = re.compile(r'(?i)(^|/)docs?/.*\.(md|rst|adoc)$')
ENTRY_RE = re.compile(r'(?i)(^|/)(main|app|server|index|manage|wsgi|asgi|program|startup|application|bootstrap|cli|run)\.[a-z]+$')
TEST_RE = re.compile(r'(?i)(^|/)(tests?|specs?|__tests__|e2e|testing)/|(^|/)test_[^/]*$|_test\.[a-z]+$|\.(test|spec)\.[a-z]+$|(^|/)tests?\.[a-z]+$|(?-i:[a-z0-9]Tests?)\.[a-z]+$')  # FooTest.java, not latest.js
IAC_JSON = re.compile(r'"(AWSTemplateFormatVersion|\$schema"\s*:\s*"[^"]*deploymentTemplate|apiVersion|containerDefinitions|Resources)"')
K8S_YAML = re.compile(r'(?m)^(apiVersion|kind):\s')


def read(path, limit=None):
    try:
        with open(path, encoding='utf-8', errors='ignore') as f:
            return f.read(limit) if limit else f.read()
    except OSError:
        return ''


def is_binary(head):
    """Binary by content, whatever the extension (.key, .odg, .tgz, .STL, AppleDouble ._ files, raw keys): a NUL byte
    (git's test), or more than a third of the characters control characters or invalid UTF-8 (Perl's -B test). Text in
    an older encoding (GBK or Latin-1 comments in source code) stays."""
    if b'\0' in head:
        return True
    text = head.decode('utf-8', errors='replace')
    odd = sum(1 for ch in text if ch == '\ufffd' or (ord(ch) < 32 and ch not in '\t\n\r\f\b\x1b'))
    return bool(text) and odd * 3 > len(text)


def third_party_dirs(root):
    """Bundled third-party sub-directories (repo.vendored_dirs), each with a trailing '/'."""
    return {d + '/' for d in vendored_dirs(root)}


def classify(rel, path, tp_dirs):
    low = rel.lower()
    ext = os.path.splitext(low)[1]
    if not os.path.isfile(path):  # a named pipe or socket would hang every read below
        return 'drop', 'not a regular file'
    if any(r.search(rel) for r in VENDOR_RES):
        return 'drop', 'vendored (Linguist)'
    if any(rel.startswith(d) for d in tp_dirs):
        return 'drop', 'vendored (own LICENSE)'
    if any(r.search(rel) for r in GENERATED_RES):
        return 'drop', 'generated'
    why = diagram_file(rel, path)
    if why:
        return 'drop', why + ' (may be the ground truth)'
    if ext in BINARY_EXT:
        return 'drop', 'binary or data'
    try:
        size = os.path.getsize(path)
    except OSError:
        return 'drop', 'unreadable'
    if size > 1_000_000:
        return 'drop', 'too large'
    try:
        with open(path, 'rb') as f:
            if is_binary(f.read(8000)):
                return 'drop', 'binary or data'
    except OSError:
        return 'drop', 'unreadable'
    head = read(path, 2000)
    if re.search(r'(?i)generated', head) and re.search(r'(?i)do not edit', head):
        return 'drop', 'generated'
    if ext in ('.js', '.css'):
        lines = read(path).splitlines()
        if lines and sum(map(len, lines)) / len(lines) > 110:
            return 'drop', 'minified (Linguist)'
    if T1_NAME.search(low) or T1_DIR.search(low) or DOC_RE.search(low):
        return 1, 'architecture file'
    if ext == '.json' and IAC_JSON.search(read(path, 20000)):
        return 1, 'infrastructure template'
    if ext in ('.yml', '.yaml') and K8S_YAML.search(read(path, 20000)):
        return 1, 'deployment manifest'
    if ext in CODE_EXT:
        if TEST_RE.search(rel):
            return 3, 'test'
        if ENTRY_RE.search(low) and low.count('/') <= 2:
            return 1, 'entry point'
        return 2, 'source'
    if ext == '.ipynb':
        return (3, 'test') if TEST_RE.search(rel) else (2, 'notebook')
    if ext in ('.md', '.rst', '.adoc'):
        return 2, 'documentation'
    if ext in ('.yml', '.yaml', '.toml', '.ini', '.conf', '.cfg', '.properties', '.xml', '.json'):
        if size > 50_000:
            return 'drop', 'data-sized config'
        return 2, 'config'
    return 'drop', 'other (' + (ext or 'no extension') + ')'


def projects(files):
    """Directories with their own manifest or Dockerfile = separate projects (monorepo split)."""
    marks = re.compile(r'(?i)(^|/)(package\.json|pom\.xml|build\.gradle(\.kts)?|go\.mod|cargo\.toml|setup\.py|pyproject\.toml|'
                       r'composer\.json|gemfile|[^/]*\.csproj|dockerfile|serverless\.ya?ml|main\.tf)$')
    roots = sorted({os.path.dirname(f) or '.' for f in files if marks.search(f)})
    return roots


def select(root, budget):
    tp = third_party_dirs(root)
    tiers = {1: [], 2: [], 3: []}
    dropped = defaultdict(int)
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
        for fn in sorted(fns):
            if fn == '.clean_done':
                continue
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, root).replace(os.sep, '/')
            tier, why = classify(rel, path, tp)
            if tier == 'drop':
                dropped[why] += 1
            else:
                tiers[tier].append(rel)

    # Tier 2 order: breadth-first over directories, then by how many other files mention the file's name.
    t2 = tiers[2]
    corpus = {f: read(os.path.join(root, f), 200_000) for f in t2}
    stems = {f: os.path.splitext(os.path.basename(f))[0] for f in t2}
    word_sets = {}
    doc_freq = defaultdict(int)
    for g, txt in corpus.items():
        ws = set(re.findall(r'\w+', txt))
        word_sets[g] = ws
        for w in ws:
            doc_freq[w] += 1
    word_only = re.compile(r'^\w+$')
    fan_in = {}
    for f, s in stems.items():
        if len(s) < 4:
            fan_in[f] = 0
            continue
        if word_only.match(s):
            fan_in[f] = doc_freq.get(s, 0) - (1 if s in word_sets[f] else 0)
        else:
            sub = set(re.findall(r'\w+', s))
            rx = re.compile(r'\b' + re.escape(s) + r'\b')
            if sub:
                fan_in[f] = sum(1 for g, txt in corpus.items() if g != f and sub.issubset(word_sets[g]) and rx.search(txt))
            else:
                fan_in[f] = sum(1 for g, txt in corpus.items() if g != f and rx.search(txt))
    by_dir = defaultdict(list)
    for f in t2:
        by_dir[os.path.dirname(f)].append(f)
    for d in by_dir:
        by_dir[d].sort(key=lambda f: -fan_in[f])
    ordered, rank = [], 0
    while any(by_dir.values()):
        for d in sorted(by_dir):
            if len(by_dir[d]) > rank:
                ordered.append(by_dir[d][rank])
        rank += 1
        if all(len(v) <= rank for v in by_dir.values()):
            break
    # breadth-first already covers every file once; keep stable order
    seen, t2_ordered = set(), []
    for f in ordered:
        if f not in seen:
            seen.add(f)
            t2_ordered.append(f)

    # Tier 1 over its share: keep the non-doc files first (they name the deployable parts), shallower first.
    t1_room = int(budget * T1_SHARE)
    keep = sorted(tiers[1], key=lambda f: (bool(DOC_RE.search(f.lower())), f.count('/'), f))
    t1_over = sorted(keep[t1_room:])
    selected = [(f, 1) for f in sorted(keep[:t1_room])]
    room = max(0, budget - len(selected))
    selected += [(f, 2) for f in t2_ordered[:room]]
    room = max(0, budget - len(selected))
    selected += [(f, 3) for f in sorted(tiers[3])[:room]]
    over_budget = t1_over + t2_ordered[len([s for s in selected if s[1] == 2]):] + sorted(tiers[3])[len([s for s in selected if s[1] == 3]):]

    words = sum(len(read(os.path.join(root, f)).split()) for f, _ in selected)
    return {
        'selected': [{'file': f, 'tier': t} for f, t in selected],
        'over_budget': over_budget,
        'dropped': dict(dropped),
        'third_party_dirs': sorted(tp),
        'projects': projects([f for t in tiers.values() for f in t]),
        'counts': {'tier1': len(tiers[1]), 'tier2': len(tiers[2]), 'tier3': len(tiers[3]),
                   'selected': len(selected), 'over_budget': len(over_budget), 'selected_words': words},
    }


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('repo')
    ap.add_argument('--budget', type=int, default=400, help='max files read by the fact extractor')
    a = ap.parse_args()
    print(json.dumps(select(a.repo, a.budget), indent=1))
