"""Checks a running server before any benchmark or pipeline run. Exit code 1 if any check fails.

1. backend detected as vLLM, served model name found
2. thinking follows ARCHVIEW_THINKING (default off; K2-Horizon: an empty, closed think block): reasoning is in reasoning_content, never in the answer
3. JSON-schema output: a fact-extraction request returns JSON that parses and keeps the enums
4. the think -> JSON two-turn shape of steps C and E works (assistant turn in the history)
5. seeds: the same seed at temperature 0.7 gives the same text twice (sequentially, so same batch shape)
6. the chat template's tool calling works through the server's tool parser (not used by the pipeline, but it
   shows the template and parser match the model)

Usage: python serving/smoke_test.py --server http://127.0.0.1:8000
"""
import argparse
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from viewsmith import llm  # noqa: E402
from viewsmith.indexing.fact_extractor import ELEMENT_KINDS, SCHEMA, SYSTEM  # noqa: E402

CODE = """1: from flask import Flask
2: import redis
3: app = Flask(__name__)
4: cache = redis.Redis(host='redis', port=6379)
5: @app.route('/orders')
6: def orders():
7:     return OrderService(cache).list()
"""


def raw(server, body):
    r = urllib.request.Request(server.rstrip('/') + '/v1/chat/completions', data=json.dumps(body).encode(),
                               headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=3600) as resp:
        return json.load(resp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--server', default='http://127.0.0.1:8000')
    s = ap.parse_args().server
    ok = True

    def check(name, cond, detail=''):
        nonlocal ok
        ok &= bool(cond)
        print(f'{"PASS" if cond else "FAIL"}  {name}  {detail}'[:400], flush=True)

    info = llm.server_info(s)
    check('backend', info['backend'] == 'vllm' and info['model'], json.dumps(info))

    msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': f'File: app.py\n\n{CODE}'}]
    body = llm.build_request(s, msgs, 1600, 0, None, SCHEMA, 'facts')
    out = raw(s, body)
    m = out['choices'][0]['message']
    content = m.get('content') or ''
    reasoning = m.get('reasoning_content') or m.get('reasoning') or ''
    want = llm.THINKING  # K2-Horizon with thinking off answers after an empty, closed think block
    check('thinking ' + ('on' if want else 'off'), '<think>' not in content and bool(reasoning) == want,
          f'{len(reasoning)} reasoning chars, {out["usage"].get("completion_tokens")} completion tokens: {reasoning[:80]!r}')
    try:
        facts = json.loads(content)
        kinds_ok = all(e['kind'] in ELEMENT_KINDS for e in facts['elements'])
        check('json schema', kinds_ok and isinstance(facts['relations'], list),
              f'{len(facts["elements"])} elements: {[e["name"] for e in facts["elements"]][:8]}')
    except Exception as e:
        check('json schema', False, f'{type(e).__name__}: {content[:200]}')

    think_msgs = [{'role': 'system', 'content': 'You are a software architect.'},
                  {'role': 'user', 'content': f'Think briefly (under 80 words): what components does this code show?\n{CODE}'}]
    thought, fin, u, _ = llm.ask_with_usage(s, think_msgs, 300, 0.7, 20261108)
    schema = {'type': 'object', 'required': ['components'], 'properties': {'components': {'type': 'array', 'minItems': 1,
              'items': {'type': 'object', 'required': ['name', 'type'], 'properties': {
                  'name': {'type': 'string', 'maxLength': 50}, 'type': {'type': 'string', 'enum': ['service', 'database']}}}}}}
    j, fin2, u2, _ = llm.ask_with_usage(s, think_msgs + [{'role': 'assistant', 'content': thought},
                                                         {'role': 'user', 'content': 'Now give them as JSON.'}],
                                        500, 0.0, 20261108, schema, 'components')
    try:
        check('think -> json', json.loads(j)['components'], j[:200])
    except Exception as e:
        check('think -> json', False, f'{type(e).__name__}: {j[:200]}')

    again, _, _, _ = llm.ask_with_usage(s, think_msgs, 300, 0.7, 20261108)
    check('seeded sampling repeatable', again == thought, '' if again == thought else
          f'differs after {next((i for i, (a, b) in enumerate(zip(again, thought)) if a != b), min(len(again), len(thought)))} chars')

    tools = [{'type': 'function', 'function': {'name': 'get_file', 'description': 'Read a repository file',
                                               'parameters': {'type': 'object', 'required': ['path'],
                                                              'properties': {'path': {'type': 'string'}}}}}]
    tb = {'model': info['model'], 'messages': [{'role': 'user', 'content': 'Read the file src/app.py using the tool.'}],
          'tools': tools, 'tool_choice': 'auto', 'max_tokens': 200 + llm.THINK_BUDGET, 'temperature': 0,
          'chat_template_kwargs': llm.thinking_kwargs(info['model']), 'seed': 7}
    if llm.THINKING:
        tb.update(llm.THINKING_SAMPLING)
    try:
        tc = raw(s, tb)['choices'][0]['message'].get('tool_calls') or []
        check('tool calling', tc and tc[0]['function']['name'] == 'get_file',
              tc[0]['function']['arguments'] if tc else 'no tool_calls')
    except Exception as e:
        check('tool calling', False, f'{type(e).__name__}: {e}')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
