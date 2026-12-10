"""One call to the local model server: llama.cpp's llama-server or vLLM (both speak the OpenAI-style chat API).

Every model call of the pipeline (fact extraction, step C, step E, the Step 0 baseline) goes through here.

Backend detection (once per server URL, cached): GET /v1/models; vLLM answers with owned_by "vllm". It can be forced
with ARCHVIEW_BACKEND=vllm|llamacpp. What differs per backend:

- llama.cpp: the request body is exactly what the v1.1 development runs sent (messages, temperature, max_tokens,
  seed, response_format), so runs on the laptop reproduce. Thinking is set on the server (--reasoning on|off).
- vLLM: thinking is set per request through the model's own chat-template switch (thinking_kwargs below), and the
  served model name is sent. Sampling is the same for every model: with thinking on, THINKING_SAMPLING (below)
  for every call; with thinking off, the step's own temperature with llama-server's default sampler
  (top_k 40, top_p 0.95, min_p 0.05; ARCHVIEW_SAMPLING overrides). vLLM is started with --generation-config vllm
  so no model's generation_config.json adds anything.

Thinking (decided 2026-11-26: OFF for the experiments, as in v1.1. A blind-judged comparison on 4 dev repos found
thinking on 7-17x slower and not better. K2-Horizon has no off switch; with thinking off its answer turn starts with
an empty, closed think block, see build_request):
  ARCHVIEW_THINKING=on|off (default off). With it on, the server's reasoning parser moves the thinking into reasoning_content,
  so the pipeline still receives only the answer, and a JSON schema constrains only the answer (after thinking).
  Each call's max_tokens was sized for the answer alone, so with thinking on ARCHVIEW_THINK_BUDGET tokens
  (default 16384) are added to it, lowered when prompt + max_tokens would not fit the served context (fit_context).
  An answer cut off before it began is marked usage['cut_in_thinking']. With thinking on, K2-Horizon's depth is
  ARCHVIEW_REASONING_EFFORT (high|medium|low, default high, the model card's recommendation).

Concurrency: ARCHVIEW_MAX_INFLIGHT=N caps the requests this process has open at once (all threads together), so
many repositories can run concurrently without flooding the server queue. 0 (default) means no cap.
"""
import hashlib
import json
import os
import threading
import time
import urllib.error
from collections import OrderedDict
import urllib.request

LLAMACPP_DEFAULT_SAMPLING = {'top_k': 40, 'top_p': 0.95, 'min_p': 0.05}
THINKING = (os.environ.get('ARCHVIEW_THINKING') or 'off').strip().lower() in ('on', '1', 'true', 'yes')  # anything else: off
THINK_BUDGET = int(os.environ.get('ARCHVIEW_THINK_BUDGET', '16384'))
REASONING_EFFORT = os.environ.get('ARCHVIEW_REASONING_EFFORT', 'high')
# With thinking on, every call (whatever temperature the step asks for) uses one shared thinking-mode sampler: the
# setting all three model cards recommend for thinking (Qwen3.5, Ling-3.0, K2-Horizon: temperature 1.0, top_p 0.95;
# Qwen and Ling add top_k 20). Greedy decoding does not work with thinking: on Qwen3.5-4B all 4 fact-extraction
# requests at temperature 0 thought until the 18k-token limit and returned nothing; with this sampler all 4 finished
# with valid JSON (serving/thinking_probe.py, 2026-11-25). Override with ARCHVIEW_THINKING_SAMPLING='{...}'.
THINKING_SAMPLING = json.loads(os.environ.get('ARCHVIEW_THINKING_SAMPLING') or
                               '{"temperature": 1.0, "top_p": 0.95, "top_k": 20, "min_p": 0.0}')
RETRY_HTTP = {429, 500, 502, 503, 504}
ATTEMPTS = int(os.environ.get('ARCHVIEW_LLM_ATTEMPTS', '5'))
# A thinking request at full concurrency can decode for over an hour (Ling-3.0-tiny on the Spark: 6 tokens/s per
# request with 200 in flight, up to 18k tokens). A timed-out request is not resent: resending starts it from zero.
TIMEOUT = float(os.environ.get('ARCHVIEW_LLM_TIMEOUT', '14400'))

_max_inflight = int(os.environ.get('ARCHVIEW_MAX_INFLIGHT', '0') or 0)
_gate = threading.BoundedSemaphore(_max_inflight) if _max_inflight > 0 else None
_info, _info_lock = {}, threading.Lock()
# K2-Horizon's chat template refuses an assistant turn in the history without its thinking ("Assistant message is
# missing a thinking field"). Steps C and E send the think call's answer back as an assistant turn, so the
# reasoning of each answer is kept here (answer text -> reasoning) and attached when that answer comes back.
_reasoning_of, _reasoning_lock = OrderedDict(), threading.Lock()
REASONING_KEEP = 4096  # most recent answers kept (a think answer comes back seconds later)


def set_max_inflight(n):
    """Cap on open requests for this process (the batch driver sets it from --max-inflight)."""
    global _gate
    _gate = threading.BoundedSemaphore(n) if n and n > 0 else None


def server_info(server):
    """{'backend': 'vllm' | 'llamacpp', 'model': served model id or None}, cached per server URL."""
    server = server.rstrip('/')
    with _info_lock:
        if server in _info:
            return _info[server]
        backend, model = os.environ.get('ARCHVIEW_BACKEND'), os.environ.get('ARCHVIEW_MODEL')
        for attempt in range(ATTEMPTS):
            try:
                with urllib.request.urlopen(server + '/v1/models', timeout=30) as resp:
                    data = (json.load(resp).get('data') or [{}])[0]
                break
            except (urllib.error.URLError, OSError, ValueError) as e:
                err = e
                if attempt < ATTEMPTS - 1:
                    time.sleep(min(60, 2 * (attempt + 1) ** 2))
        else:  # never cached: a guess made while the server was still loading would fix the wrong request format
            raise RuntimeError(f'model server {server} did not answer /v1/models ({err}); is it up?')
        backend = backend or ('vllm' if str(data.get('owned_by', '')).lower() == 'vllm' else 'llamacpp')
        _info[server] = {'backend': backend, 'model': model or data.get('id'), 'max_model_len': data.get('max_model_len')}
        return _info[server]


def is_vllm(server):
    return server_info(server)['backend'] == 'vllm'


def thinking_kwargs(model):
    """The chat-template switch for thinking, per model family (from each model card / chat_template.jinja)."""
    m = (model or '').lower()
    if 'k2-horizon' in m:  # no off switch: reasoning_effort high | medium | low; "off" is an empty, closed think
        return {'reasoning_effort': REASONING_EFFORT if THINKING else 'high'}  # block (build_request)
    return {'enable_thinking': THINKING}  # Qwen3 / Qwen3.5, Ling-3.0 (and other Qwen-style templates)


def call_identity(server):
    """What decides a model's answers besides the prompt: backend, served model, thinking and sampling. Stored with
    every cached or reused output, so an output is reused only by a run that would have asked the same model the
    same way."""
    info = server_info(server)
    vllm = info['backend'] == 'vllm'
    k2 = 'k2-horizon' in (info['model'] or '').lower()
    think = vllm and THINKING
    return {'backend': info['backend'], 'model': info['model'], 'thinking': THINKING if vllm else 'server setting',
            'think_budget': THINK_BUDGET if think else 0,
            'sampling': THINKING_SAMPLING if think else (_sampling() if vllm else 'request temperature'),
            'reasoning_effort': thinking_kwargs(info['model'])['reasoning_effort'] if k2 else None,
            **({'k2_off': 'empty closed think block'} if vllm and k2 and not THINKING else {}),
            **({'max_model_len': info.get('max_model_len')} if vllm else {})}  # vLLM: fit_context cuts max_tokens to it


def _sampling():
    raw = os.environ.get('ARCHVIEW_SAMPLING')
    return json.loads(raw) if raw else dict(LLAMACPP_DEFAULT_SAMPLING)


def build_request(server, messages, max_tokens, temperature, seed, schema=None, schema_name='components', sampling=None):
    """sampling: the caller's own sampler (vLLM, thinking off), replacing the pipeline's; {} sends none, so vLLM's
    neutral defaults apply (top_p 1, no top_k, no min_p; the server ignores generation_config.json)."""
    req = {'messages': messages, 'temperature': temperature, 'max_tokens': max_tokens}
    if seed is not None:
        req['seed'] = seed
    if schema:
        req['response_format'] = {'type': 'json_schema', 'json_schema': {'name': schema_name, 'schema': schema}}
    info = server_info(server)
    if info['backend'] == 'vllm':
        if info['model']:
            req['model'] = info['model']
        req['chat_template_kwargs'] = thinking_kwargs(info['model'])
        if 'k2-horizon' in (info['model'] or '').lower():
            with _reasoning_lock:
                req['messages'] = [dict(m, reasoning_content=_reasoning_of.get(m.get('content') or '', ''))
                                   if m.get('role') == 'assistant' and not any(
                                       k in m for k in ('reasoning_content', 'reasoning', 'think')) else m
                                   for m in messages]
        if 'k2-horizon' in (info['model'] or '').lower() and not THINKING:
            # K2-Horizon has no thinking-off switch. At effort low it closed its thinking with the wrong tag
            # (</ifm|think> instead of </ifm|think_faster>) on 19% of extraction requests, the same files at every
            # concurrency (serving/json_probe.py, 2026-11-26); vLLM then never saw the thinking end, so the JSON
            # schema was never applied and thinking plus prose came back as the answer. Banning the wrong tags made
            # it think to the token limit instead. On the requests that worked, its thinking was empty. So "off"
            # for K2 is exactly that: the answer turn starts with an empty, closed think block (template tag and
            # vLLM's parser both at effort high), and the model writes the answer directly.
            req['messages'] = req['messages'] + [{'role': 'assistant', 'content': '', 'reasoning_content': ''}]
            req['add_generation_prompt'] = False
            req['continue_final_message'] = True
        if THINKING:
            req['max_tokens'] = max_tokens + THINK_BUDGET  # the answer keeps its own budget on top of the thinking
            req.update(THINKING_SAMPLING)
            if seed is None:  # unseeded calls (fact extraction was greedy) get a seed from their content: repeatable
                req['seed'] = int(hashlib.sha256(json.dumps(messages, sort_keys=True).encode()).hexdigest()[:8], 16)
        else:
            req.update(_sampling() if sampling is None else sampling)
    return req


TEMPLATE_MARGIN = 256  # tokens a chat template adds per message and around the conversation (generous)
PREFILL_MARGIN = 32    # K2's empty, closed think block opening the answer turn (a handful of tokens; generous)


def prompt_tokens(server, req):
    """The prompt's length in tokens, from vLLM's own tokenizer and chat template (POST /tokenize); None if unknown."""
    body = {k: req[k] for k in ('model', 'messages', 'chat_template_kwargs') if k in req}
    body['add_generation_prompt'] = True
    extra = 0
    if req.get('continue_final_message'):
        # K2 with thinking off continues a prefilled, empty think block. vLLM's /tokenize drops reasoning_content
        # and refuses that turn (HTTP 400 "Assistant message is missing a thinking field", 2026-11-26), so count
        # the conversation up to the answer turn and add the empty block's few tokens.
        body['messages'] = req['messages'][:-1]
        extra = PREFILL_MARGIN
    n = _tokenize(server, body)
    if n is not None:
        return n + extra
    # The chat form can be refused: K2's template requires the thinking of earlier assistant turns (steps C and E
    # put an answer back into the history), which /tokenize drops. Then count the raw text of every message,
    # thinking included, plus a template margin per message: never less than the real prompt.
    texts = [str(m.get(k) or '') for m in body['messages'] for k in ('content', 'reasoning_content', 'reasoning')]
    raw = {k: body[k] for k in ('model',) if k in body}
    n = _tokenize(server, dict(raw, prompt='\n'.join(texts), add_special_tokens=False))
    return None if n is None else n + TEMPLATE_MARGIN * (len(body['messages']) + 1) + extra


def _tokenize(server, body):
    try:
        r = urllib.request.Request(server.rstrip('/') + '/tokenize', data=json.dumps(body).encode(),
                                   headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(r, timeout=120) as resp:
            return int(json.load(resp)['count'])
    except (urllib.error.URLError, OSError, ValueError, KeyError):
        return None


def fit_context(server, req):
    """vLLM refuses (HTTP 400, not retried) a request whose prompt + max_tokens exceeds the served context
    (--max-model-len). With thinking on, max_tokens = answer + THINK_BUDGET, so a long prompt would fail the call:
    max_tokens is lowered to what fits; the thinking then has less room, never the prompt. Returns the cap applied
    (None if none)."""
    ctx = server_info(server).get('max_model_len')
    if not ctx:
        return None
    # A byte-level tokenizer never makes more tokens than the text has bytes, so a request whose message bytes plus
    # the chat template's overhead plus max_tokens is within the context surely fits: no /tokenize round trip (the
    # common case; it would cost one call per request through vLLM's single API-server process).
    size = sum(len(str(m.get(k) or '').encode('utf-8')) for m in req['messages']
               for k in ('content', 'reasoning_content', 'reasoning')) + TEMPLATE_MARGIN * len(req['messages'])
    if size + TEMPLATE_MARGIN + req['max_tokens'] <= ctx:
        return None
    n = prompt_tokens(server, req)
    if n is None or n + req['max_tokens'] <= ctx:
        return None
    req['max_tokens'] = max(ctx - n, 1)
    return req['max_tokens']


class RequestRejected(RuntimeError):
    """The server refused this request (HTTP 4xx other than 429): sending it again gives the same answer."""


def _post(server, data):
    last = None
    for attempt in range(ATTEMPTS):
        try:
            r = urllib.request.Request(server.rstrip('/') + '/v1/chat/completions', data=data,
                                       headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(r, timeout=TIMEOUT) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:  # 4xx other than 429 is the request's fault: do not retry
            body = e.read().decode('utf-8', 'ignore')[:500]
            if e.code not in RETRY_HTTP:
                raise RequestRejected(f'HTTP {e.code} from model server: {body}') from e
            last = e
        except TimeoutError:
            raise
        except urllib.error.URLError as e:
            if isinstance(e.reason, TimeoutError):
                raise
            last = e
        except (ConnectionResetError, ConnectionRefusedError) as e:
            last = e
        if attempt < ATTEMPTS - 1:
            time.sleep(min(60, 2 * (attempt + 1) ** 2))
    raise last


CALL_LOG = os.environ.get('ARCHVIEW_CALL_LOG')  # a JSONL file: every request and its full answer, one line per call
_call_log_lock = threading.Lock()


def _log_call(rec):
    if CALL_LOG:
        line = json.dumps(rec, ensure_ascii=False, default=str) + '\n'
        with _call_log_lock, open(CALL_LOG, 'a', encoding='utf-8') as f:
            f.write(line)


def ask_with_usage(server, messages, max_tokens, temperature, seed, schema=None, schema_name='components',
                   sampling=None):
    req = build_request(server, messages, max_tokens, temperature, seed, schema, schema_name, sampling)
    capped = fit_context(server, req) if is_vllm(server) else None
    data = json.dumps(req).encode()
    started = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    if _gate:
        _gate.acquire()
    try:
        t0 = time.time()
        payload = _post(server, data)
        dt = round(time.time() - t0, 3)
    except Exception as e:
        _log_call({'started': started, 'thread': threading.current_thread().name, 'request': req,
                   'error': f'{type(e).__name__}: {e}', 'seconds': round(time.time() - t0, 3)})
        raise
    finally:
        if _gate:
            _gate.release()
    _log_call({'started': started, 'thread': threading.current_thread().name, 'request': req,
               'response': payload, 'seconds': dt, 'max_tokens_capped': capped})
    c = payload['choices'][0]
    u = payload.get('usage') or {}
    usage = {
        'prompt_tokens': int(u.get('prompt_tokens', 0)),
        'completion_tokens': int(u.get('completion_tokens', 0)),
        'total_tokens': int(u.get('total_tokens', u.get('prompt_tokens', 0) + u.get('completion_tokens', 0))),
        'model': payload.get('model', ''),
    }
    reasoning = c['message'].get('reasoning_content') or c['message'].get('reasoning') or ''
    if capped:
        usage['max_tokens_capped'] = capped
    if c.get('finish_reason') == 'length' and reasoning and not (c['message'].get('content') or '').strip():
        usage['cut_in_thinking'] = True  # the limit was reached before any answer: the thinking used it all
    if reasoning:
        usage['reasoning_chars'] = len(reasoning)
        if 'k2-horizon' in (usage['model'] or '').lower():
            with _reasoning_lock:
                _reasoning_of[c['message'].get('content') or ''] = reasoning
                while len(_reasoning_of) > REASONING_KEEP:
                    _reasoning_of.popitem(last=False)
    return c['message'].get('content') or '', c.get('finish_reason'), usage, dt


def ask(server, messages, max_tokens, temperature, seed, schema=None, schema_name='components'):
    content, finish_reason, _, _ = ask_with_usage(
        server, messages, max_tokens, temperature, seed, schema=schema, schema_name=schema_name
    )
    return content, finish_reason
