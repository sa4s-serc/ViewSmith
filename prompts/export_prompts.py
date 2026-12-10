"""Writes every prompt of ViewSmith as plain text into prompts/, from the code itself, so the text files cannot drift
from what the models were sent. The user messages are templates: {braces} mark what the pipeline fills in.

Usage: python prompts/export_prompts.py        (tests/test_prompts_current.py checks the files are up to date)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from viewsmith.design import component_designer as cd, connector as cn  # noqa: E402
from viewsmith.indexing import fact_extractor as fx  # noqa: E402

SPEC = {'Repository Name': '{repository}', **{f: '{' + f + '}' for f in cd.GIVEN}}


def files():
    out = {}
    out['fact_extractor_system.txt'] = fx.SYSTEM
    out['fact_extractor_user.txt'] = 'File: {path}\n\n{numbered lines of the file or of one chunk}'
    out['fact_extractor_schema.json'] = json.dumps(fx.SCHEMA, indent=1)
    view = '\n'.join(f'{f}: {SPEC[f]}' for f in ['Repository Name'] + cd.GIVEN)
    out['component_proposer_system.txt'] = cd.SYSTEM
    out['component_proposer_user_1_reason.txt'] = (
        f'# View specification\n{view}\n\n# What the view must contain\n{{rules of the Contract Builder}}\n\n'
        '# Evidence from the repository\n{numbered evidence of the Evidence Builder}\n\n'
        'First think briefly, in plain text and at most 250 words: what does this system do, which parts does THIS '
        'view need at this level of detail, and which evidence supports each part? If the evidence does not support '
        'a part, leave it out.')
    out['component_proposer_user_2_answer.txt'] = (
        'Now give the components of the view as JSON, using your reasoning above. '
        'Cite evidence by its number (for example D1, F3, C2, K5).\n\n'
        '[only if the answer was cut off at its token limit, once:] '
        '... Keep each responsibility under 12 words.')
    out['connection_proposer_system.txt'] = cn.SYSTEM
    static, _ = cn.prompt(dict(SPEC, Behavior='static'), [{'name': '{component}', 'type': '{type}',
                                                             'responsibility': '{responsibility}'}],
                          __import__('collections').Counter(), '{README excerpt, first 600 words}')
    out['connection_proposer_user_1_reason.txt'] = static.replace('Behavior: static', 'Behavior: {Behavior}').replace(
        '- none found', '- {component} {link kind} {component} ({n} files)   [the 40 most frequent code links]').replace(
        'This view is static: connections are dependencies or uses, without order.',
        'This view is static: connections are dependencies or uses, without order.\n'
        '[for a dynamic view instead:] This view shows behaviour: also decide the order of the connections as the '
        'numbered steps of the main scenario.')
    out['connection_proposer_user_2_answer.txt'] = (
        'Now give the connections as JSON, using your reasoning above[, in scenario order].\n'
        '[only if the specification asks for nested components:] The view nests components: also give the groups that '
        'contain them (for example the host, cloud, cluster, layer or subsystem they belong to); a group may be one of '
        'the components.\n[only if the answer was cut off at its token limit, once:] ... Keep each label under 5 words.')
    return out


if __name__ == '__main__':
    for name, text in files().items():
        open(os.path.join(HERE, name), 'w', encoding='utf-8').write(text.rstrip('\n') + '\n')
    print(f'{len(files())} prompt files written to prompts/')
