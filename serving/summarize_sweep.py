"""Read a sweep CSV (serving/sweep.sh) and say which configuration and concurrency to run the dataset with.

Objective: the pipeline is an offline batch, so what matters is generated tokens per second over the whole run,
not per-request latency. For each configuration it reports the peak throughput, the knee (the smallest concurrency
that reaches 95% of the peak: more requests in flight than that buy nothing and only add queueing), and any sign
of trouble (preemptions = KV cache full, bad JSON = structured output broken, errors). A configuration with bad
JSON or errors is never recommended. MTP is judged at the concurrency the run will actually use, since speculative
decoding mostly helps when the batch is small.

Usage: python serving/summarize_sweep.py serving/results/sweep_*.csv
"""
import csv
import sys
from collections import defaultdict


def main(path):
    rows = defaultdict(list)
    for r in csv.DictReader(open(path)):
        rows[r['label']].append(r)
    best = None
    print(f'{"config":40} {"peak tok/s":>10} {"at C":>5} {"knee C":>6} {"tok/s@1":>8} {"preempt":>7} {"badJSON":>7} {"errors":>6} {"accept":>6}')
    for label, rs in rows.items():
        rs.sort(key=lambda r: int(r['concurrency']))
        tps = [float(r['gen_tok_s']) for r in rs]
        peak = max(tps)
        at = int(rs[tps.index(peak)]['concurrency'])
        knee = next(int(r['concurrency']) for r, t in zip(rs, tps) if t >= 0.95 * peak)
        one = next((float(r['gen_tok_s']) for r in rs if r['concurrency'] == '1'), float('nan'))
        bad = sum(int(r.get('bad_json') or 0) for r in rs)
        err = sum(int(r['errors']) for r in rs)
        pre = sum(int(r['preemptions']) for r in rs)
        acc = [float(r['spec_accept_rate']) for r in rs if r.get('spec_accept_rate')]
        print(f'{label:40} {peak:10.0f} {at:5d} {knee:6d} {one:8.1f} {pre:7d} {bad:7d} {err:6d} '
              f'{(sum(acc) / len(acc)) if acc else float("nan"):6.2f}')
        if not bad and not err and (best is None or peak > best[1]):
            best = (label, peak, knee)
    if best:
        label, peak, knee = best
        print(f'\nRecommended: {label}, {peak:.0f} generated tok/s. Serve with MAX_NUM_SEQS={max(knee, 64)} and run '
              f'viewsmith.batch with --max-inflight {max(knee, 64)} (repo-workers about inflight/4, '
              f'chunk-workers 16).')
        print('Compare model variants (BF16 vs FP8) for speed only here; whether FP8 changes the views is a separate '
              'check (serving/parity_check.py on the dev set).')


if __name__ == '__main__':
    main(sys.argv[1])
