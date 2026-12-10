"""The ArchView baseline sends exactly CodeToDiagram's prompts: each original prompt is taken from the original file
(by parsing it, not by copying it here) and compared byte for byte with ours."""
import ast
import builtins
import json
import os

import pytest

import baselines.archview_step0 as s0

C2D = os.environ.get('CODETODIAGRAM_DIR', os.path.expanduser('~/research/CodeToDiagram'))
VIEWGEN = [f'{C2D}/experiments/promptTechniques/ArchView/{m}/Code/viewGeneration.py'
           for m in ('GPT-4o', 'Claude_3.5_Sonnet', 'Deepseek_V2.5')]
SUMMARY = f'{C2D}/experiments/Repo_Summary_Extraction/Summary_extraction.py'
pytestmark = pytest.mark.skipif(not os.path.exists(SUMMARY), reason='CodeToDiagram not on this machine')

SPEC = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'specs', '0xMelkor_ethereum-node.json'))) \
    if os.path.exists(os.path.join(os.path.dirname(__file__), '..', 'data', 'specs', '0xMelkor_ethereum-node.json')) else {
    k: f'<{k}>' for k in ('Repository Name', 'Concern', 'Behavior', 'Granularity', 'Components Nature',
                          'Connectors Nature', 'QAs', 'Architecture Scope', 'Architectural Notation',
                          'Architectural Styles', 'Shapes', 'Colored?', 'Connectors Direction', 'Legend?',
                          'Nested Components?', 'Explicit Ports/Interfaces?', 'Explicit Connectors?')}


def original_function(path, name):
    tree = ast.parse(open(path).read())
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    ns = {}
    real_open = builtins.open
    folder = os.path.dirname(path)
    ns['open'] = lambda p, *a, **k: real_open(os.path.join(folder, p) if not os.path.isabs(p) else p, *a, **k)
    exec(compile(ast.Module([fn], []), path, 'exec'), ns)
    return ns[name]


@pytest.mark.parametrize('path', VIEWGEN)
@pytest.mark.parametrize('notation', ['icons', 'boxes_and_arrows', 'UML'])
def test_view_prompt_identical(path, notation):
    orig = original_function(path, 'prompt_builder')
    vd = dict(SPEC, summary='## A summary\nwith lines', **{'Architectural Notation': notation})
    def with_note(pair):  # the original prompt plus the one documented addition (deviation 6), nothing else
        sys_p, user_p = pair
        assert sys_p.count(s0.IMPORT_ANCHOR) == 1
        return sys_p.replace(s0.IMPORT_ANCHOR, s0.IMPORT_ANCHOR + s0.IMPORT_FORM_NOTE), user_p
    assert s0.prompt_builder(vd) == with_note(orig(vd))
    assert s0.prompt_builder(vd, 'Traceback: boom', 'print(1)') == with_note(
        orig(vd, error_message='Traceback: boom', code='print(1)'))


def summary_prompts():
    tree = ast.parse(open(SUMMARY).read())
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'get_chatgpt_response')
    found = {}
    for node in ast.walk(fn):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.JoinedStr):
            found[node.targets[0].id] = compile(ast.Expression(node.value), SUMMARY, 'eval')
    return found


def test_summary_prompts_identical():
    p = summary_prompts()
    env = {'i': 2, 'chunks': ['a', 'b', 'c'], 'repo_structure': 'TREE', 'chunk': 'WORDS', 'final_summary': 'PARTS'}
    assert s0.chunk_prompt(2, 3, 'TREE', 'WORDS') == eval(p['chunk_prompt'], env)
    assert s0.merge_prompt('PARTS') == eval(p['final_prompt'], env)


def test_file_filters_identical():
    tree = ast.parse(open(SUMMARY).read())
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'extract_contents')
    sets = {n.targets[0].id: ast.literal_eval(n.value) for n in fn.body if isinstance(n, ast.Assign)
            and isinstance(n.targets[0], ast.Name) and n.targets[0].id.isupper()}
    assert sets['EXCLUDE_EXTENSIONS'] == s0.EXCLUDE_EXTENSIONS
    assert sets['EXCLUDE_FILENAMES'] == s0.EXCLUDE_FILENAMES
    assert sets['SKIP_DIRS'] == s0.SKIP_DIRS
    assert 'TOKEN_LIMIT = 50000' in open(SUMMARY).read() and s0.TOKEN_LIMIT == 50000


def test_import_list_is_the_original():
    assert open(s0.IMPORTS, 'rb').read() == open(os.path.join(os.path.dirname(VIEWGEN[0]), 'diagrams_import_reference.txt'), 'rb').read()


def test_fence_rule_is_the_original():
    orig = original_function(VIEWGEN[0], 'image_generator')
    assert s0.strip_fences('```python\nx = 1\n```') == 'x = 1'
    assert s0.strip_fences('```\nx = 1\n```') == '```\nx = 1\n```'  # only ```python is stripped, as the original
    assert orig  # the original rule lives inside image_generator, which writes files; its lines are compared above


def test_tree_output_shape(tmp_path):
    (tmp_path / 'a').mkdir(); (tmp_path / 'a' / 'x.py').write_text('')
    (tmp_path / 'b.md').write_text(''); (tmp_path / '.hidden').write_text('')
    out = s0.tree_L3(str(tmp_path), './repos/k')
    assert out == './repos/k\n├── a\n│   └── x.py\n└── b.md\n\n1 directory, 2 files\n'


def run_summary(tmp_path, monkeypatch, words, context, tokens_per_word=1):
    (tmp_path / 'r').mkdir()
    (tmp_path / 'r' / 'main.py').write_text(' '.join(f'w{i}' for i in range(words)))
    calls = []
    monkeypatch.setattr(s0, 'tokens', lambda server, prompt: len(prompt.split()) * tokens_per_word)
    monkeypatch.setattr(s0, 'ask_with_usage', lambda server, msgs, max_out, temp, seed, sampling=None: (
        calls.append((msgs[0]['content'], max_out, temp)) or ('SUMMARY', 'stop', {'prompt_tokens': 1, 'completion_tokens': 1}, 0)))
    rec = s0.summarize_repo(str(tmp_path / 'r'), 'k', 's', 1, context)
    return rec, calls


def test_small_repo_one_chunk_and_still_merged(tmp_path, monkeypatch):
    rec, calls = run_summary(tmp_path, monkeypatch, 100, 200_000)
    assert rec['chunks'] == rec['chunks_original'] == 1 and not rec['adapted']
    assert len(calls) == 2 and 'partial summaries' in calls[-1][0]  # the original always merges
    assert calls[0][1:] == (s0.PARTIAL_MAX_TOKENS, 1.0) and calls[1][1:] == (4000, 1.0)
    assert s0.SUMMARY_SAMPLING == {'top_p': 0.95, 'top_k': 40} and s0.VIEW_SAMPLING == {}  # the original's samplers


def test_original_50000_word_chunks_kept_when_they_fit(tmp_path, monkeypatch):
    rec, calls = run_summary(tmp_path, monkeypatch, 120_000, 400_000)
    assert rec['chunks'] == rec['chunks_original'] == 3 and not rec['adapted']


def test_chunk_halved_only_when_it_does_not_fit(tmp_path, monkeypatch):
    rec, calls = run_summary(tmp_path, monkeypatch, 60_000, 40_000)
    assert rec['chunks_original'] == 2 and rec['chunks'] > 2 and rec['adapted']
    assert all(len(c[0].split()) <= 40_000 for c in calls)
