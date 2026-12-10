"""SSIM of every generated view against its reference image, as ArchView computes it (graph_metrics/ssim.py).

The reference images are not redistributed (data/sample.csv gives their URLs): download them into one folder as
<key>.<ext> to recompute data/ssim/ssim.json (written to results/ssim.json; compare the two). A view that a system did not draw is recorded as null.

Usage: python -m evaluation.compute_ssim REFERENCE_IMAGE_DIR [--out results/ssim.json]
"""
import argparse
import json
import os
import sys

from evaluation.graph_metrics.ssim import ssim

SYSTEMS = ['slm_qwen4b', 'slm_qwen9b', 'slm_k2', 'slm_ling', 'archview_gpt4o', 'archview_claude35',
           'archview_deepseek', 'base_qwen4b', 'base_qwen9b', 'base_k2', 'base_ling']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('refs')
    ap.add_argument('--out', default='results/ssim.json')
    a = ap.parse_args()
    keys = sorted(json.load(open('data/sample_design.json', encoding='utf-8'))['sample'])
    refs = {os.path.splitext(f)[0]: os.path.join(a.refs, f) for f in os.listdir(a.refs)}
    out = {}
    for s in SYSTEMS:
        for k in keys:
            img = os.path.join('data', 'views', s, k, 'view.png')
            v = None
            if os.path.exists(img):
                try:
                    v = ssim(refs[k], img)
                except Exception as e:  # noqa: BLE001
                    print('error', s, k, e, file=sys.stderr)
            out[f'{s}|{k}'] = v
    json.dump(out, open(a.out, 'w', encoding='utf-8'), indent=1)


if __name__ == '__main__':
    main()
