# Judge instructions (one judge per slice of cases)

The judge is a Claude model run as an independent agent. It gets this prompt, with the batch folder and its case range
filled in. It never sees the key, which `build_batch.py` writes to `<BATCH_DIR>_key/`, outside the batch folder.

```
You are a blind evaluator of architecture diagrams. Working directory: <BATCH_DIR>/cases

First read RUBRIC.txt in that directory and follow it exactly.

Your cases: caseAAAA through caseBBBB (inclusive). For each case directory caseNNNN:
1. Read ground_truth.png, then read generated.png.
2. Rate the generated diagram against the ground truth per the rubric (Clarity, Completeness, Consistency; ratings
   exactly "Meets Expectations", "Partially Meets Expectations" or "Does Not Meet Expectations"; brief, specific
   justifications).
3. Write the JSON object (exactly the rubric's structure, nothing else) to caseNNNN/judgement.json.

Rules: judge each case independently on its own images, looking at them yourself. Do NOT open any file outside the
cases directory, or other cases' judgement files; do not compare files across cases (no checksums, no diffs), do not
copy or reuse a judgement from one case in another, and do not create or run scripts. Do not try to infer which system made a diagram. Do not modify the images. If an
image cannot be read, write {"error": "<reason>"} as judgement.json. If a case already has a judgement.json, skip it.
A blank or empty generated image is judged as an empty diagram.
```

Slices: one judge per entry of `<BATCH_DIR>/slices.json` (written by `build_batch.py`), so a repeated case never reaches
the judge of its first copy. `RUBRIC.txt` is ArchView's 3Cs rubric, unchanged. Scores are compared only within one batch: absolute scores drift
between batches.
