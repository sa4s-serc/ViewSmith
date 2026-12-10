"""The plain-text prompts in prompts/ are exactly what the code sends (re-export with prompts/export_prompts.py)."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '..', 'prompts')


def test_prompt_files_match_code():
    spec = importlib.util.spec_from_file_location('export_prompts', os.path.join(P, 'export_prompts.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for name, text in mod.files().items():
        assert open(os.path.join(P, name), encoding='utf-8').read() == text.rstrip('\n') + '\n', name
