"""RQ3: the resources ViewSmith spends per model on the 100 repositories, and the tokens of ArchView on SLMs.

  ViewSmith   totals and medians of prompt and completion tokens per repository, GPU hours and energy of the sample
              (data/telemetry/telemetry_slm.json, written by evaluation/telemetry.py from the run records); the share
              of tokens spent in View Design (the Component and Connection Proposers, from each view's timing.json; the
              rest is the Fact Extractor); median View Design tokens per view; median seconds of the deterministic
              components per view
  ArchView    median prompt and completion tokens per finished run (summary and drawing attempts, step0_meta.json);
              GPU hours and energy of its runs (data/telemetry/telemetry_all.json, all on the sample), and the GPU hours
              of its two interrupted sessions, whose work was redone (telemetry_interrupted.json)

Usage: python -m evaluation.efficiency DATA_DIR OUT_JSON
"""
import json
import os
import statistics
import sys

TAGS = {'slm_k2': 'k2-horizon-7b-bf16-nothink', 'slm_qwen9b': 'qwen3-5-9b-bf16-nothink',
        'slm_qwen4b': 'qwen3-5-4b-bf16-nothink', 'slm_ling': 'ling-3-0-tiny-bf16-nothink'}
DETERMINISTIC = ['A', 'B', 'D', 'E_links', 'F', 'G']  # steps of timing.json that call no model


def main(data, out_p):
    tel = json.load(open(os.path.join(data, 'telemetry', 'telemetry_slm.json'), encoding='utf-8'))['systems']
    out = {'viewsmith': {}, 'archview_slm': {}}
    for s, tag in TAGS.items():
        T = tel[f'{tag}/slm']
        vp, vc, det = [], [], []
        d = os.path.join(data, 'views', s)
        for k in sorted(os.listdir(d)):
            p = os.path.join(d, k, 'timing.json')
            if not os.path.exists(p):
                continue
            x = json.load(open(p, encoding='utf-8'))
            vp.append(x.get('total_view_prompt_tokens', 0))
            vc.append(x.get('total_view_completion_tokens', 0))
            det.append(sum(x['seconds'].get(k2, 0) for k2 in DETERMINISTIC))
        part = T['part']
        out['viewsmith'][s] = {
            'prompt_tokens_total': T['prompt_tokens']['total'], 'completion_tokens_total': T['completion_tokens']['total'],
            'prompt_tokens_median': T['prompt_tokens']['median'], 'completion_tokens_median': T['completion_tokens']['median'],
            'gpu_hours': part['sample_gpu_hours_estimate'],
            'energy_kwh': round(part['energy_kwh'] * part['sample_token_share'], 4),
            'view_design_prompt_share': round(sum(vp) / T['prompt_tokens']['total'], 4),
            'view_design_completion_share': round(sum(vc) / T['completion_tokens']['total'], 4),
            'view_design_prompt_median': statistics.median(vp), 'view_design_completion_median': statistics.median(vc),
            'deterministic_seconds_median': round(statistics.median(det), 3)}
    tel_all = json.load(open(os.path.join(data, 'telemetry', 'telemetry_all.json'), encoding='utf-8'))['systems']
    lost = json.load(open(os.path.join(data, 'telemetry', 'telemetry_interrupted.json'), encoding='utf-8'))['sessions']
    for s in ['base_k2', 'base_qwen9b', 'base_qwen4b', 'base_ling']:
        P, C = [], []
        d = os.path.join(data, 'views', s)
        for k in sorted(os.listdir(d)):
            p = os.path.join(d, k, 'step0_meta.json')
            if not os.path.exists(p):
                continue
            m = json.load(open(p, encoding='utf-8'))
            P.append(m.get('summary_prompt_tokens', 0) + m.get('codegen_prompt_tokens', 0))
            C.append(m.get('summary_completion_tokens', 0) + m.get('codegen_completion_tokens', 0))
        out['archview_slm'][s] = {'runs': len(P), 'prompt_tokens_total': sum(P), 'completion_tokens_total': sum(C),
                                  'prompt_tokens_median': statistics.median(P),
                                  'completion_tokens_median': statistics.median(C),
                                  'gpu_hours': tel_all[f'{TAGS["slm_" + s[5:]]}/baseline']['part']['gpu_hours'],
                                  'energy_kwh': tel_all[f'{TAGS["slm_" + s[5:]]}/baseline']['part']['energy_kwh'],
                                  'interrupted_gpu_hours': round(sum(x['gpu_hours'] for x in lost
                                                                     if x['tag'] == TAGS['slm_' + s[5:]]), 2)}
    json.dump(out, open(out_p, 'w', encoding='utf-8'), indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:3])
