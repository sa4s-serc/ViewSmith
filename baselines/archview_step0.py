"""Baseline: ArchView (ICSA 2026) exactly as in CodeToDiagram, run on a local small model instead of a cloud API.

The two stages are the CodeToDiagram scripts, line for line (paths in that repository):
  Stage 1  experiments/Repo_Summary_Extraction/Summary_extraction.py      (there: Gemini 2.0 Flash)
           repository tree (`tree -L 3`) + every kept file's contents, split into 50,000-word chunks; one summary per
           chunk; then the partial summaries are always merged into one report (at most 4000 tokens).
  Stage 2  experiments/promptTechniques/ArchView/<model>/Code/viewGeneration.py   (there: GPT-4o / Claude / DeepSeek)
           Prompt Builder -> View Generator (temperature 0.7, max_tokens 1024; here 4096, deviation 9) -> run the Python it wrote; on an
           error, ask again with the error and the code (3 attempts in all).

The same prompts, file filters, chunking rule, sampling temperature, token limits, retry rule and success rule. What a
local small model forces, and nothing else (each one recorded in step0_meta.json):
  1. The model server (llama.cpp or vLLM) instead of the Gemini / OpenAI APIs, with a fixed seed so a rerun repeats.
  2. Context length. Gemini's context took any 50,000-word chunk; a small model's does not (UnoCash's first chunk is
     265k Qwen tokens). A chunk whose prompt does not fit is halved (by words; a single word longer than the context,
     as minified or binary text gives, by characters) until it does, and a merge input that
     does not fit is merged in rounds with the same merge prompt. Chunks that fit are exactly the original ones.
  3. Sampling the API left at its default: the summaries are asked at temperature 1.0 (Gemini 2.0 Flash's default)
     with up to 8192 output tokens (its default limit); the final merge keeps the original 4000.
  4. `tree` is not installed on the DGX or the laptop: its `tree -L 3 <path>` output is produced in Python.
  5. Running the generated code has a timeout (RUN_TIMEOUT), so one hung script cannot stop an unattended run.
  6. One sentence added to the view prompt (IMPORT_FORM_NOTE, decided by the author 2026-11-27): the import list
     writes every entry as one dotted path (diagrams.aws.general.Client), and small models copied it as
     `import diagrams.aws.general.Client`, which Python cannot run (Client is a class, not a module); every smoke-test
     attempt of Qwen3.5-4B failed this way. The note says how an entry becomes an import. The rest of the prompt is
     the original, word for word.
  7. The input is data/repos_clean, the same copy ViewSmith reads: no .git, and diagram sources and images
     (.puml, .drawio, .mmd, diagram blocks in docs, image links, notebook images) removed, so neither system can
     copy the ground-truth diagram. The original read a fresh clone.
  8. A failed model call (server down) fails that repository, recorded in step0_log.jsonl and redone on resume; the
     original wrote the error text in place of that chunk's summary and went on. The summary calls answered before
     an interruption are kept (summary_calls.jsonl) and not asked again on resume; the answers are the model's own.
  9. The view code may be up to CODEGEN_MAX_TOKENS (4096) tokens instead of the original 1024 (decided by the author
     2026-11-30). GPT-4o's code fit in 1024; a small model's is longer: with 1024, Qwen3.5-4B drew 0 of 79 sample
     repositories, and 126 of its 237 attempts were cut off mid-file (finish_reason length) and could not run. A longer
     limit changes nothing when the code fits; invented imports and other errors still fail, as in the original.
  Sampling is the original's per stage: stage 1 Gemini 2.0 Flash's defaults (top_p 0.95, top_k 40), stage 2 only
  temperature 0.7 (no top_k, top_p 1, no min_p); the pipeline's own sampler is not used. Files are read in sorted
  order, and the view image is the first image file written (the original took the first file of any kind, which
  for graphviz's render() could be the .gv source).
Everything else, including what counts as success (exit code 0 and at least one file written), is the original.

Usage:
  python -m baselines.archview_step0 <repos_dir> <specs_dir> <out_dir> --server URL --model-tag TAG
         [--seed 20261108] [--context N] [--force] [--i-mean-test] [key ...]
Writes <out_dir>/<key>/{summary_calls.jsonl, summary.json, attempt_N.py, view.png (when an image was written), step0_meta.json}.
"""
import argparse
import glob
import hashlib
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

from viewsmith import jsonio, llm, manifest
from viewsmith.batch import repo_bytes
from viewsmith.guard import refuse_test
from viewsmith.llm import ask_with_usage, build_request, call_identity, prompt_tokens, server_info

HERE = os.path.dirname(os.path.abspath(__file__))
# The Python that runs the generated code: CodeToDiagram's environment had diagrams 0.24.4, graphviz 0.20.3 and
# plantuml 0.3.0 (the three libraries the prompt names). requirements-baseline.txt pins them.
VENV_PY = os.environ.get('ARCHVIEW_BASELINE_PYTHON') or os.environ.get('ARCHVIEW_DIAGRAMS_PYTHON') or sys.executable
IMPORTS = os.path.join(HERE, 'diagrams_import_reference.txt')  # copied unchanged from CodeToDiagram (same in all 3)
RUN_TIMEOUT = 600

# ---- Stage 1: Summary_extraction.py ------------------------------------------------------------------------------
TOKEN_LIMIT = 50000  # words per chunk (the original's name)
SUMMARY_TEMPERATURE = 1.0  # Gemini 2.0 Flash's default; the original set none
PARTIAL_MAX_TOKENS = 8192  # Gemini 2.0 Flash's default output limit; the original set none
# The sampler each stage had in the original (vLLM, thinking off; the pipeline's own top_k/top_p/min_p is not used):
SUMMARY_SAMPLING = {'top_p': 0.95, 'top_k': 40}  # stage 1: Gemini 2.0 Flash's defaults (the original set none)
VIEW_SAMPLING = {}  # stage 2: only temperature 0.7 was sent (GPT-4o etc.): vLLM's neutral top_p 1, no top_k, no min_p
MERGE_MAX_TOKENS = 4000  # the original's generation_config
CONTEXT_MARGIN = 256

EXCLUDE_EXTENSIONS = {
    '.csv', '.tsv', '.xlsx', '.xls', '.json',
    '.sqlite', '.db', '.sql', '.parquet', '.avro', '.orc',
    '.lock', '.gradle', '.maven', '.sbt',
    '.exe', '.dll', '.so', '.dylib', '.a', '.lib', '.obj', '.o',
    '.bin', '.dat', '.zip', '.tar', '.gz', '.bz2', '.xz', '.7z',
    '.rar', '.jar', '.war', '.ear',
    '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg', '.ico',
    '.webp', '.raw', '.cr2', '.nef', '.arw',
    '.mp3', '.wav', '.flac', '.aac', '.ogg', '.mp4', '.avi', '.mkv',
    '.mov', '.wmv', '.flv', '.webm', '.m4a', '.wma',
    '.pdf', '.ppt', '.pptx', '.xls', '.xlsx',
    '.ttf', '.otf', '.woff', '.woff2', '.eot',
    '.pickle', '.pkl', '.npy', '.npz', '.mat', '.rds', '.feather'
}
EXCLUDE_FILENAMES = {
    'package-lock.json', 'yarn.lock', 'composer.lock', 'Pipfile.lock',
    'poetry.lock', 'pnpm-lock.yaml', 'npm-shrinkwrap.json',
    'CMakeLists.txt', 'build.gradle', 'build.sbt',
    'Dockerfile', '.gitignore', '.dockerignore', '.eslintignore', '.prettierignore'
}
SKIP_DIRS = {
    '.git', 'node_modules', '__pycache__', '.pytest_cache',
    'venv', 'env', '.venv', 'dist', 'target',
}
CLEANER_MARKER = '.clean_done'  # written by our dataset cleaner, not part of the repository


def chunk_text(text, max_tokens=TOKEN_LIMIT):
    """Splits text into chunks of max_tokens length."""
    words = text.split()
    chunks = []
    current_chunk = []
    for word in words:
        current_chunk.append(word)
        if len(current_chunk) >= max_tokens:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    return chunks


def is_likely_data_file(content, filename):
    """Check if a file content looks like it contains mostly data."""
    if any(filename.lower().endswith(ext) for ext in ['.py', '.js', '.java', '.cpp', '.c', '.h', '.md', '.txt', '.rst']):
        return False
    lines = content.split('\n')
    if len(lines) < 10:
        return False
    comma_lines = sum(1 for line in lines if line.count(',') > 5)
    pipe_lines = sum(1 for line in lines if line.count('|') > 3)
    tab_lines = sum(1 for line in lines if line.count('\t') > 3)
    data_lines = comma_lines + pipe_lines + tab_lines
    return data_lines > len(lines) * 0.5


def extract_contents(root_folder, shown_root):
    """The original extract_contents; files are read in sorted order (the original's order was the file system's) and
    headed with the path the original's clone had (./repos/<owner>_<repo>/...)."""
    extracted_data = []
    for dirpath, dirnames, filenames in os.walk(root_folder):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for filename in sorted(filenames):
            if filename == CLEANER_MARKER:
                continue
            file_path = os.path.join(dirpath, filename)
            _, ext = os.path.splitext(filename.lower())
            if ext in EXCLUDE_EXTENSIONS:
                continue
            if filename.lower() in EXCLUDE_FILENAMES:  # as the original: compares the lower-cased name
                continue
            if filename.lower().endswith(('.json', '.lock', '.xml')) and any(
                    build_word in filename.lower() for build_word in ['package', 'composer', 'build', 'gradle', 'maven']):
                continue
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                    content = file.read()
                    if len(content) > 2_000_000:
                        continue
                    if is_likely_data_file(content, filename):
                        continue
                    shown = os.path.join(shown_root, os.path.relpath(file_path, root_folder))
                    extracted_data.append(f"--- File: {shown} ---\n")
                    extracted_data.append(content)
                    extracted_data.append("\n\n")
            except Exception:
                continue
    return "\n".join(extracted_data)


def tree_L3(root, shown_root):
    """What `tree -L 3 <shown_root>` prints (tree 2.x defaults: names sorted, hidden entries left out, a summary line)."""
    lines, counts = [shown_root], {'d': 0, 'f': 0}

    def walk(path, prefix, depth):
        try:
            names = sorted(n for n in os.listdir(path) if not n.startswith('.'))
        except OSError:
            return
        for i, n in enumerate(names):
            last = i == len(names) - 1
            full = os.path.join(path, n)
            lines.append(prefix + ('└── ' if last else '├── ') + n)
            if os.path.isdir(full) and not os.path.islink(full):
                counts['d'] += 1
                if depth < 3:
                    walk(full, prefix + ('    ' if last else '│   '), depth + 1)
            else:
                counts['f'] += 1

    walk(root, '', 1)
    d, f = counts['d'], counts['f']
    lines += ['', f'{d} director{"y" if d == 1 else "ies"}, {f} file{"" if f == 1 else "s"}']
    return '\n'.join(lines) + '\n'


def chunk_prompt(i, n, repo_structure, chunk):
    return f"""
            This is part {i+1} of {n} from the GitHub repository analysis.

            Repository Structure:
            {repo_structure}

            Repository Contents (Chunk {i+1}):
            {chunk}

            Please analyze this part and generate a summary that includes:
            - Key functionalities and components
            - Important files and their roles
            - Architectural insights (if relevant)
            - Any notable design patterns

            This is only one part of the full repository. Keep your response modular so that it can be merged with other parts.
            """


def merge_prompt(final_summary):
    return f"""
        The following are partial summaries from an analysis of a GitHub repository:

        {final_summary}

        Please merge these summaries into a single, well-structured report. Ensure that:
        - There is no repetition
        - The information flows logically
        - The final report provides a cohesive overview of the important components, functionality, and architecture.
        IMPORTANT: Your response must not exceed 4000 tokens. Prioritize the most critical information.
        """


def context_of(server, given=None):
    """Tokens the server takes per request: --context, else vLLM's max_model_len, else llama-server's n_ctx."""
    if given:
        return given
    ctx = server_info(server).get('max_model_len')
    if ctx:
        return ctx
    try:
        with urllib.request.urlopen(server.rstrip('/') + '/props', timeout=30) as r:
            return int(json.load(r)['default_generation_settings']['n_ctx'])
    except (OSError, ValueError, KeyError):
        raise RuntimeError('cannot tell the model context; pass --context')


def tokens(server, prompt):
    """Prompt tokens of one user message, with the server's own tokenizer (vLLM /tokenize, else llama-server's)."""
    msgs = [{'role': 'user', 'content': prompt}]
    n = prompt_tokens(server, build_request(server, msgs, 1, SUMMARY_TEMPERATURE, 0))
    if n is not None:
        return n
    if server_info(server).get('max_model_len'):
        # vLLM refuses to count a prompt longer than its context (HTTP 400), so prompt_tokens gives None: the prompt
        # does not fit. (Its /tokenize has no llama-server 'content' form to fall back on: that gave a near-zero
        # count, the chunk was not halved, and the call failed, 2026-11-30, serverdevcamp_camp4_quadcore.)
        return float('inf')
    req = urllib.request.Request(server.rstrip('/') + '/tokenize', data=json.dumps({'content': prompt}).encode(),
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=600) as r:
        return len(json.load(r)['tokens']) + 32  # + the chat template around one user message


def load_calls(path):
    """The summary calls answered so far (summary_calls.jsonl), by key; a line cut off by a kill is skipped."""
    done = {}
    for line in (open(path, encoding='utf-8') if path and os.path.exists(path) else []):
        try:
            r = json.loads(line)
            done[r['h']] = r
        except (ValueError, KeyError):
            pass
    return done


def summarize_repo(repo_dir, key, server, seed, context, calls_path=None, ident=None):
    """Stage 1. Returns the summary and what it cost; 'adapted' lists every place the context forced a split.

    calls_path: every answered call is appended there at once, keyed by its prompt, output limit, seed, sampling and
    the call identity (ident); a rerun after an interruption takes a call with the same key from there instead of
    asking again, so a stopped giant loses only the calls in flight. The answers are the ones the model gave; the
    tokens of a reused call count once, in this record, as in an uninterrupted run."""
    t0 = time.time()
    shown_root = f'./repos/{key}'
    repo_structure = tree_L3(repo_dir, shown_root)
    repo_contents = extract_contents(repo_dir, shown_root)
    pieces = chunk_text(repo_contents, max_tokens=TOKEN_LIMIT)
    budget = lambda max_out: context - max_out - CONTEXT_MARGIN
    usage = {'prompt_tokens': 0, 'completion_tokens': 0, 'calls': 0, 'calls_reused': 0}
    adapted = []

    lock = threading.Lock()
    answered = load_calls(calls_path)

    def ask(prompt, max_out, s):
        h = hashlib.sha256(json.dumps([prompt, max_out, s, SUMMARY_TEMPERATURE, SUMMARY_SAMPLING, ident],
                                      sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        r = answered.get(h)
        if r is None:
            txt, fin, u, _ = ask_with_usage(server, [{'role': 'user', 'content': prompt}], max_out, SUMMARY_TEMPERATURE,
                                            s, sampling=SUMMARY_SAMPLING)
            r = {'h': h, 'seed': s, 'txt': txt, 'fin': fin, 'prompt_tokens': u['prompt_tokens'],
                 'completion_tokens': u['completion_tokens']}
            if calls_path:
                with lock, open(calls_path, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(r, ensure_ascii=False) + '\n')
                    f.flush()
        else:
            with lock:
                usage['calls_reused'] += 1
        with lock:
            usage['prompt_tokens'] += r['prompt_tokens']
            usage['completion_tokens'] += r['completion_tokens']
            usage['calls'] += 1
        return r['txt'], r['fin']

    def ask_all(jobs):  # independent calls, each with its own seed, sent together; answers kept in order
        with ThreadPoolExecutor(max_workers=CHUNK_WORKERS) as pool:
            return list(pool.map(lambda j: ask(*j), jobs))

    # chunks: the original 50,000-word ones, each halved until its prompt fits the context
    chunks, todo = [], list(pieces)
    while todo:
        c = todo.pop(0)
        if tokens(server, chunk_prompt(0, len(pieces), repo_structure, c)) <= budget(PARTIAL_MAX_TOKENS) or len(c) < 2:
            chunks.append(c)
        elif len(c.split()) >= 2:
            w = c.split()
            todo[:0] = [' '.join(w[:len(w) // 2]), ' '.join(w[len(w) // 2:])]
        else:  # one 'word' too long for the context (minified or binary text, 0.4-1.2M characters): halved by characters
            todo[:0] = [c[:len(c) // 2], c[len(c) // 2:]]
    if len(chunks) != len(pieces):
        adapted.append(f'{len(pieces)} chunks of {TOKEN_LIMIT} words split into {len(chunks)} to fit {context} tokens')

    partial_summaries = [txt for txt, _ in ask_all(
        [(chunk_prompt(i, len(chunks), repo_structure, chunk), PARTIAL_MAX_TOKENS, seed + i + 1)
         for i, chunk in enumerate(chunks)])]

    # merge: always, as the original; in rounds when the partial summaries do not fit one prompt
    rounds = 0
    while True:
        joined = "\n\n".join(partial_summaries)
        if tokens(server, merge_prompt(joined)) <= budget(MERGE_MAX_TOKENS) or len(partial_summaries) == 1:
            summary, fin = ask(merge_prompt(joined), MERGE_MAX_TOKENS, seed)
            break
        rounds += 1
        groups, cur = [], []
        for p in partial_summaries:
            if cur and tokens(server, merge_prompt("\n\n".join(cur + [p]))) > budget(MERGE_MAX_TOKENS):
                groups.append(cur)
                cur = []
            cur.append(p)
        groups.append(cur)
        if len(groups) == len(partial_summaries) and all(len(g) == 1 for g in groups) and len(groups) > 1:
            groups = [partial_summaries[i:i + 2] for i in range(0, len(partial_summaries), 2)]  # pairs at least
        partial_summaries = [txt for txt, _ in ask_all(
            [(merge_prompt("\n\n".join(g)), MERGE_MAX_TOKENS, seed + 1000 * rounds + j) for j, g in enumerate(groups)])]
    if rounds:
        adapted.append(f'merged in {rounds + 1} rounds to fit {context} tokens')
    return {'summary': summary, 'merge_finish_reason': fin, 'chunks_original': len(pieces), 'chunks': len(chunks),
            'adapted': adapted, **usage, 'seconds': round(time.time() - t0, 3)}


# Deviation 6 (see the module docstring): inserted after the original instruction 8, which gives the import list.
IMPORT_ANCHOR = "Please do not hallucinate any other imports.\n"
IMPORT_FORM_NOTE = ("9.  Each entry of that import list is the module path followed by the class name. Import it as "
                    "`from <module path> import <ClassName>`, for example `from diagrams.aws.general import Client` for "
                    "the entry diagrams.aws.general.Client, never as `import diagrams.aws.general.Client`.\n")


CHUNK_WORKERS = 32  # a repository's chunk summaries (and merges in a round) are independent: sent together, not one by one
CODEGEN_MAX_TOKENS = 4096  # deviation 9: the original's 1024 cut off most of a small model's code


# ---- Stage 2: viewGeneration.py ----------------------------------------------------------------------------------
def prompt_builder(view_details, error_message=None, code=None):
    """The original Prompt Builder, unchanged (it reads diagrams_import_reference.txt from its own folder)."""
    python_library = "diagrams"
    if view_details.get("Architectural Notation") == "boxes_and_arrows":
        python_library = "graphviz"
    elif view_details.get("Architectural Notation") == "UML":
        python_library = "plantuml"

    with open(IMPORTS, "r") as f:
        import_content = ",".join(line.strip() for line in f)

    system_prompt=f"""You are an expert Software Architect specializing in software architecture views and also you are proficient in python. Your task in the hand is generating a python code which represents a view given summary and other meta information.
    You are given architectural knowledge extracted from a software repository. This input includes a summary of the architecture and additional metadata fields that describe different aspects of the architectural view.
    Your task is to **generate valid Python code** that produces a diagram of the architecture described in the summary and metadata.The diagram should represent the architecture visually, incorporating components, connectors, styles, and metadata into the final structure.
    The Python code must be self-contained, executable, and use a standard visualization library {python_library}. Type of diagram should be decided based on the metadata information. Do not return plain text explanations only Python code that, when run, generates the diagram.
    Below is the detailed explanation of the each field of metadata.
    {view_details["summary"]} provides a textual description of the architecture and should be treated as the primary guide for the overall structure and relationships in the diagram.
    {view_details["Concern"]} describes the main purpose or goal of this architectural view, such as performance, scalability, or maintainability, and the diagram should highlight this focus accordingly.
    {view_details["Behavior"]} denotes the system behavior, these should be represented through connectors, arrows, or annotations where appropriate.
    {view_details["Granularity"]} indicates the level of abstraction, whether at the system, subsystem, module, or component level, and should guide whether the diagram depicts coarse-grained or fine-grained elements.
    {view_details["Components Nature"]} specifies the types of elements involved, such as services, APIs, classes, etc., and these must be represented as nodes in the diagram.
    {view_details["Connectors Nature"]} describes the ways in which these components communicate, such as through function calls, REST APIs, message queues, etc., and these interactions should be shown as edges styled appropriately.
    {view_details["QAs"]} outline non-functional requirements like scalability, fault tolerance, or security; the diagram should visually suggest how these qualities are addressed.
    {view_details["Architecture Scope"]} defines the breadth of the view, whether it represents the entire system, a subsystem, or a specific feature slice, and the diagram should remain consistent with this scope.
    {view_details["Architectural Notation"]} identifies whether the description follows UML, icons and arrows, or informal diagramming conventions, and the choice of notation should inform the diagram’s node and connector styles.
    {view_details["Architectural Styles"]} identifies whether the description follows layered, microservices, client-server, event-driven, or hexagonal styles, and the choice of style should inform the diagram’s structure.
    {view_details["Shapes"]} and {view_details["Colored?"]} fields specify how nodes should be visually represented and whether different types of components or technologies should be distinguished with colors or not.
    {view_details["Connectors Direction"]} indicates whether links are unidirectional, bidirectional, or mixed, and should be represented with suitable arrow styles.
    {view_details["Legend?"]} gives information about legend presence, {view_details["Nested Components?"]} notifies the presence of components within other components, {view_details["Explicit Ports/Interfaces?"]} notifies the presence of explicit ports or interfaces, {view_details["Explicit Connectors?"]} notifies the presence of explicit connectors.
    **Instructions & Constraints:**
1.  **Output Format:** Your response MUST contain ONLY the Python code. Do not include any explanations, apologies, or markdown fences.
2.  **Adherence to Data:** The diagram must accurately represent the components, connectors, behaviors, and architectural styles described in the user's metadata.
3.  **Architectural Reasoning:** Apply your knowledge of software architecture to create a logical and well-structured diagram that respects the specified concern and scope.
4.  **Completeness:** Ensure all key components and their primary relationships from the metadata are visible in the diagram.
5.  **Clarity:** You are also specializing in creating clear diagrams in a 'box and arrows' style using Python syntax.
6.  **Architectural Notation:** Use appropriate syntax given in the metadata and conventions to represent the architectural elements accurately **please use given python library {python_library} as only means of representation**.
7.  Output must be only raw Python code, without any Markdown code fences (no python or ), without explanations, and without surrounding text. The response should begin directly with Python code and end with Python code.
8.  If using 'diagrams' library, please use the imports given in this string {import_content}. Not any other. Please do not hallucinate any other imports.
IMPORTANT NOTE : when using diagrams library, please refer the new documentation to look for the imports as your knowledge is not updated **https://diagrams.mingrammer.com/docs/nodes/**.
PLEASE CHECK FOR THE IMPORTS NEW VERSION AND USE THEM. DO NOT USE THE OLD VERSION. PLEASE REFER TO THE NEW DOCUMENTATION.**https://diagrams.mingrammer.com/docs/nodes/**
"""
    if error_message:
        retry_instruction = f"""**CRITICAL CORRECTION:** A previous attempt failed. You MUST fix the error and generate a valid diagram.
- **Error from previous attempt:** {error_message}
- **Problematic Code to fix:**
{code}
"""

    user_prompt = "Generate an architectural view diagram."

    system_prompt = system_prompt.replace(IMPORT_ANCHOR, IMPORT_ANCHOR + IMPORT_FORM_NOTE, 1)  # deviation 6
    final_system_prompt = system_prompt + retry_instruction if error_message else system_prompt

    return final_system_prompt, user_prompt


def strip_fences(python_code):
    """The original image_generator's rule: a ```python first line and ``` last line are dropped, nothing else."""
    lines = python_code.strip().splitlines()
    if (len(lines) >= 2 and
            lines[0].strip() == "```python" and
            lines[-1].strip() == "```"):
        return "\n".join(lines[1:-1])
    return python_code


IMAGE_EXT = ('.png', '.jpg', '.jpeg', '.svg', '.pdf', '.gif')


def code_compiler(input_path, out_dir):
    """The original Image Renderer: success = exit code 0 and at least one file written; the error message is the full
    stderr (or the original's no-output message). The original moved the first file glob listed, whatever its type;
    here every written file is kept, and view.png is the first image among them (None when there is none)."""
    with tempfile.TemporaryDirectory() as temp_dir:
        try:
            result = subprocess.run([VENV_PY, os.path.abspath(input_path)], capture_output=True, text=True,
                                    cwd=temp_dir, timeout=RUN_TIMEOUT)
        except subprocess.TimeoutExpired:
            return False, f'Timed out after {RUN_TIMEOUT} s', [], None
        if result.returncode != 0:
            return False, result.stderr, [], None
        generated_files = sorted(glob.glob(os.path.join(temp_dir, "*")))
        if not generated_files:
            return False, "Script ran successfully but generated no output file.", [], None
        kept = []
        for f in generated_files:
            dst = os.path.join(out_dir, 'outputs', os.path.basename(f))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            (shutil.copytree if os.path.isdir(f) else shutil.copy2)(f, dst)
            kept.append(os.path.basename(f))
        image = next((f for f in kept if f.lower().endswith(IMAGE_EXT)), None)
        if image:
            shutil.copy2(os.path.join(out_dir, 'outputs', image), os.path.join(out_dir, 'view' + os.path.splitext(image)[1].lower()))
        return True, os.path.join(out_dir, 'outputs', kept[0]), kept, image


def run_step0_one(repo_dir, spec, out_dir, key, server, seed=20261108, model_tag='slm', context=None, force=False):
    d = os.path.join(out_dir, key)
    os.makedirs(d, exist_ok=True)
    sum_path = os.path.join(d, 'summary.json')
    made = {'model_tag': model_tag, 'call_identity': call_identity(server), 'seed': seed,
            'sampling': {'summary': SUMMARY_SAMPLING, 'view': VIEW_SAMPLING}}  # call_identity's sampler is the pipeline's
    sum_rec = json.load(open(sum_path, encoding='utf-8')) if os.path.exists(sum_path) and not force else {}
    if {k: sum_rec.get(k) for k in made} != made:  # reused only by the same model, asked the same way, same seed
        calls_path = os.path.join(d, 'summary_calls.jsonl')
        if force and os.path.exists(calls_path):  # a forced rerun asks every call again (the old answers kept aside)
            shutil.move(calls_path, calls_path + '.previous_' + time.strftime('%Y%m%d_%H%M%S'))
        sum_rec = dict(summarize_repo(repo_dir, key, server, seed, context_of(server, context), calls_path=calls_path,
                                      ident=made), **made)
        jsonio.dump(sum_rec, sum_path, indent=1, ensure_ascii=False)

    view_details = dict(spec, summary=sum_rec['summary'])
    old = [f for f in os.listdir(d) if f == 'outputs' or f.startswith('view.') or f.startswith('attempt_')]
    if old:  # a forced rerun: an earlier run's image must not stand in for this one's (kept aside, not deleted)
        prev = os.path.join(d, 'previous_' + time.strftime('%Y%m%d_%H%M%S'))
        os.makedirs(prev)
        for f in old:
            shutil.move(os.path.join(d, f), prev)
    attempts, error_message, python_code, success = [], None, None, False
    for attempt in range(1, 4):  # max_retries = 3
        system_prompt, user_prompt = prompt_builder(view_details, error_message=error_message, code=python_code)
        python_code, fin, u, dt = ask_with_usage(
            server, [{'role': 'system', 'content': system_prompt}, {'role': 'user', 'content': user_prompt}],
            CODEGEN_MAX_TOKENS, 0.7, seed + attempt * 100, sampling=VIEW_SAMPLING)
        file_path = os.path.join(d, f'attempt_{attempt}.py')
        open(file_path, 'w', encoding='utf-8').write(strip_fences(python_code))
        success, error_message, outputs, image = code_compiler(file_path, d)
        attempts.append({'attempt': attempt, 'success': success, 'finish_reason': fin, 'outputs': outputs,
                         'image': image, 'error': '' if success else error_message[-2000:],
                         'prompt_tokens': u['prompt_tokens'], 'completion_tokens': u['completion_tokens'],
                         'seconds': dt})
        if success:
            break

    meta = {
        'key': key, 'model_tag': model_tag, 'call_identity': made['call_identity'], 'seed': seed,
        'success': success,                                    # the original's criterion
        'image': attempts[-1]['image'] if success else None,   # an image among the files written (None: not a picture)
        'attempts_used': len(attempts),
        'summary_chunks_original': sum_rec['chunks_original'], 'summary_chunks': sum_rec['chunks'],
        'summary_adapted': sum_rec['adapted'], 'summary_merge_finish_reason': sum_rec['merge_finish_reason'],
        'summary_calls': sum_rec['calls'], 'summary_seconds': sum_rec['seconds'],
        'summary_prompt_tokens': sum_rec['prompt_tokens'], 'summary_completion_tokens': sum_rec['completion_tokens'],
        'codegen_max_tokens': CODEGEN_MAX_TOKENS,              # deviation 9 (the original: 1024)
        'codegen_seconds': round(sum(a['seconds'] for a in attempts), 3),
        'codegen_prompt_tokens': sum(a['prompt_tokens'] for a in attempts),
        'codegen_completion_tokens': sum(a['completion_tokens'] for a in attempts),
        'run_python': VENV_PY,
        'attempts': attempts,
    }
    jsonio.dump(meta, os.path.join(d, 'step0_meta.json'), indent=1, ensure_ascii=False)
    return {'key': key, 'success': success, 'image': meta['image'], 'attempts': len(attempts),
            'seconds': round(meta['summary_seconds'] + meta['codegen_seconds'], 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repos_dir')
    ap.add_argument('specs_dir')
    ap.add_argument('out_dir')
    ap.add_argument('keys', nargs='*')
    ap.add_argument('--server', default='http://127.0.0.1:8091')
    ap.add_argument('--model-tag', required=True)
    ap.add_argument('--seed', type=int, default=20261108)
    ap.add_argument('--context', type=int, help='tokens per request, if the server does not report it')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--i-mean-test', action='store_true', help='guard: the test set is run once, when approved')
    ap.add_argument('--allow-change', action='store_true', help='resume with other code or call identity')
    ap.add_argument('--workers', type=int, default=1, help='repositories at once (a vLLM server batches them)')
    ap.add_argument('--max-inflight', type=int, default=0, help='cap on open model requests (0: none)')
    args = ap.parse_args()

    keys = args.keys or sorted(os.path.splitext(f)[0] for f in os.listdir(args.specs_dir) if f.endswith('.json'))
    refuse_test(keys, args.i_mean_test)
    manifest.write(args.out_dir, 'baselines.archview_step0', args, args.server, args.allow_change)
    llm.set_max_inflight(args.max_inflight)
    todo = []
    for k in keys:
        repo_dir = os.path.join(args.repos_dir, k)
        spec_path = os.path.join(args.specs_dir, f'{k}.json')
        meta_done = os.path.join(args.out_dir, k, 'step0_meta.json')
        if not os.path.isdir(repo_dir) or not os.path.isfile(spec_path):
            continue
        if os.path.exists(meta_done) and not args.force:
            done = json.load(open(meta_done, encoding='utf-8'))
            if (done.get('model_tag'), done.get('call_identity'), done.get('seed')) != \
                    (args.model_tag, call_identity(args.server), args.seed):
                sys.exit(f'{meta_done} was made by another model, setting or seed; use another out_dir or --force')
            continue
        todo.append(k)
    # largest repositories first (bytes, as viewsmith.batch), so the longest summaries do not trail at the end of
    # the run with the GPU half idle; ties keep the given order. The order changes no output (each call is seeded).
    todo.sort(key=lambda k: -repo_bytes(os.path.join(args.repos_dir, k)))

    lock = threading.Lock()

    def one(k):
        t0 = time.time()
        try:
            spec = json.load(open(os.path.join(args.specs_dir, f'{k}.json'), encoding='utf-8'))
            res = run_step0_one(os.path.join(args.repos_dir, k), spec, args.out_dir, k, args.server, seed=args.seed,
                                model_tag=args.model_tag, context=args.context, force=args.force)
        except Exception as exc:  # one repository failing never stops the run; it is logged and has no step0_meta
            res = {'key': k, 'error': f'{type(exc).__name__}: {exc}'[:500]}
        res['wall_seconds'] = round(time.time() - t0, 1)
        with lock:
            with open(os.path.join(args.out_dir, 'step0_log.jsonl'), 'a', encoding='utf-8') as f:
                f.write(json.dumps(res, ensure_ascii=False) + '\n')
        return res

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        for fut in as_completed([pool.submit(one, k) for k in todo]):
            print(json.dumps(fut.result()), flush=True)


if __name__ == '__main__':
    main()
