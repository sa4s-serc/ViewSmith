"""Cost of each system on each model, for the repositories of the sample, from the experiment's own records.

Per repository (the sample's keys):
  ViewSmith  tokens of the preparation (<tag>/slm/prepared/<key>/prepare_meta.json) and of every step of the view
                (<tag>/slm/out/<key>/timing.json, the *_usage blocks); failed = no view.png
  baseline      tokens of the summary and code-generation stages and the attempts used (<tag>/baseline/<key>/
                step0_meta.json); failed = no image
Per part (summary.jsonl: one record per finished part, with its start, end and wall time):
  GPU-hours (wall time: the GPU serves one part at a time), energy of the GPU alone (mean GPU power in <tag>.gpu.csv over the part's
  window, times its length), and, when the part ran more repositories than the sample (4B and 9B ViewSmith ran all
  329), the sample's share of that time estimated by its share of the part's tokens.
Seconds per repository are latencies under concurrent load, not costs, and are not reported as costs.

Usage: python -m evaluation.telemetry OUT [--sample dataset/split/sample.json] [--out OUT/telemetry.json]
"""
import argparse
import csv
import datetime as dt
import json
import os
import statistics


def stats(v):
    v = [x for x in v if x is not None]
    if not v:
        return {'n': 0}
    return {'n': len(v), 'mean': round(statistics.fmean(v), 1), 'median': round(statistics.median(v), 1),
            'sd': round(statistics.stdev(v), 1) if len(v) > 1 else 0.0, 'total': round(sum(v), 1)}


def jload(p):
    try:
        return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return None


def slm_repo(base, key):
    pm = jload(os.path.join(base, 'prepared', key, 'prepare_meta.json')) or {}
    tm = jload(os.path.join(base, 'out', key, 'timing.json')) or {}
    usage = [v for k, v in tm.items() if k.endswith('_usage') and isinstance(v, dict)]
    pt = (pm.get('prompt_tokens') or 0) + sum(u.get('prompt_tokens', 0) for u in usage)
    ct = (pm.get('completion_tokens') or 0) + sum(u.get('completion_tokens', 0) for u in usage)
    return {'ran': bool(pm or tm), 'failed': not os.path.exists(os.path.join(base, 'out', key, 'view.png')),
            'prompt_tokens': pt, 'completion_tokens': ct, 'extraction_calls': pm.get('calls')}


def baseline_repo(base, key):
    m = jload(os.path.join(base, key, 'step0_meta.json'))
    if m is None:
        return {'ran': os.path.isdir(os.path.join(base, key)), 'failed': True, 'prompt_tokens': None,
                'completion_tokens': None, 'attempts_used': None}
    return {'ran': True, 'failed': not (m.get('success') and m.get('image')),
            'prompt_tokens': m.get('summary_prompt_tokens', 0) + m.get('codegen_prompt_tokens', 0),
            'completion_tokens': m.get('summary_completion_tokens', 0) + m.get('codegen_completion_tokens', 0),
            'attempts_used': m.get('attempts_used'), 'summary_calls': m.get('summary_calls')}


def energy_kwh(gpu_csv, start, end):
    """Mean power over [start, end] times its length, from nvidia-smi's CSV (one row every 15 s)."""
    if not os.path.exists(gpu_csv):
        return None
    watts = []
    for row in csv.reader(open(gpu_csv, encoding='utf-8')):
        try:
            t = dt.datetime.strptime(row[0].strip(), '%Y/%m/%d %H:%M:%S.%f')
            w = float(row[3].strip().split()[0])
        except (ValueError, IndexError):
            continue
        if start <= t <= end:
            watts.append(w)
    return round(statistics.fmean(watts) * (end - start).total_seconds() / 3.6e6, 3) if watts else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('run')
    ap.add_argument('--sample', default='dataset/split/sample.json')
    ap.add_argument('--out')
    a = ap.parse_args()
    keys = sorted(json.load(open(a.sample, encoding='utf-8'))['sample'])
    parts = {}
    for line in open(os.path.join(a.run, 'summary.jsonl'), encoding='utf-8'):
        r = json.loads(line)
        if r.get('part') in ('slm', 'baseline'):
            parts.setdefault((r['tag'], r['part']), []).append(r)  # a resumed part has one record per session
    report = {'sample_n': len(keys), 'systems': {}}
    tags = sorted(d for d in os.listdir(a.run) if os.path.isdir(os.path.join(a.run, d, 'slm')) or
                  os.path.isdir(os.path.join(a.run, d, 'baseline')))
    for tag in tags:
        for system, reader in (('slm', slm_repo), ('baseline', baseline_repo)):
            base = os.path.join(a.run, tag, system)
            if not os.path.isdir(base):
                continue
            folder = os.path.join(base, 'out') if system == 'slm' else base
            all_keys = sorted(k for k in os.listdir(folder) if os.path.isdir(os.path.join(folder, k)))  # keys may hold dots
            rows = {k: reader(base, k) for k in set(all_keys) | set(keys)}
            s = [rows[k] for k in keys]
            tok = lambda rs: sum((r['prompt_tokens'] or 0) + (r['completion_tokens'] or 0) for r in rs)
            rec = {'ran': sum(r['ran'] for r in s), 'failed': sum(r['ran'] and r['failed'] for r in s),
                   'not_run': sum(not r['ran'] for r in s),
                   'prompt_tokens': stats([r['prompt_tokens'] for r in s if r['ran']]),
                   'completion_tokens': stats([r['completion_tokens'] for r in s if r['ran']])}
            if system == 'baseline':
                rec['attempts_used'] = stats([r['attempts_used'] for r in s if r.get('attempts_used')])
            recs = parts.get((tag, system), [])
            if recs:
                wall = sum(r['wall_s'] for r in recs)
                windows = [(dt.datetime.fromisoformat(r['start']).replace(tzinfo=None),
                            dt.datetime.fromisoformat(r['end']).replace(tzinfo=None)) for r in recs]
                kwh = [energy_kwh(os.path.join(a.run, f'{tag}.gpu.csv'), s0, e0) for s0, e0 in windows]  # each session
                ran = [r for r in rows.values() if r['ran']]
                share = tok(s) / tok(ran) if tok(ran) else None
                rec['part'] = {'gpu_hours': round(wall / 3600, 2), 'repositories_run': len(ran),
                               'energy_kwh': round(sum(kwh), 3) if all(k is not None for k in kwh) else None,
                               'sample_token_share': round(share, 4) if share is not None else None,
                               'sample_gpu_hours_estimate': round(wall / 3600 * share, 2) if share is not None else None}
            report['systems'][f'{tag}/{system}'] = rec
    out = a.out or os.path.join(a.run, 'telemetry.json')
    json.dump(report, open(out, 'w'), indent=1)
    print(f'| model / system | ran | failed | tokens per repo (mean in / out) | part GPU-h | sample GPU-h (est.) | kWh |')
    print('|---|---|---|---|---|---|---|')
    for name, r in report['systems'].items():
        p = r.get('part', {})
        print(f"| {name} | {r['ran']} | {r['failed']} | {r['prompt_tokens'].get('mean', '-')} / "
              f"{r['completion_tokens'].get('mean', '-')} | {p.get('gpu_hours', '-')} | "
              f"{p.get('sample_gpu_hours_estimate', '-')} | {p.get('energy_kwh', '-')} |")
    print(f'written to {out}')


if __name__ == '__main__':
    main()
