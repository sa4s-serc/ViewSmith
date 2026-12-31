# Data

All files are UTF-8 (images aside). `SHA256SUMS` holds their checksums; `reproduce.py` checks them before it runs
(`cd data && shasum -a 256 -c SHA256SUMS`). Every file was copied from the experiment's logged outputs. Nothing was
aggregated or edited, with two exceptions that change no measured value: the GPU server's run folder was removed from
the `filename=` argument in the drawing code of ViewSmith's views, and a local path was removed from one error message
in `structural_key/key.json`; in the run folders of ArchView on SLMs, the GPU server's run folder is replaced by
`<run-root>` in `step0_meta.json` and the drawing code.

## The systems

| id | system |
|---|---|
| `slm_k2` | ViewSmith with K2 Horizon 7B |
| `slm_qwen9b` | ViewSmith with Qwen3.5 9B |
| `slm_qwen4b` | ViewSmith with Qwen3.5 4B |
| `slm_ling` | ViewSmith with Ling 3.0 Tiny |
| `archview_claude35` | ArchView with Claude 3.5 Sonnet (views released by ArchView) |
| `archview_gpt4o` | ArchView with GPT-4o (views released by ArchView) |
| `archview_deepseek` | ArchView with DeepSeek V2.5 (views released by ArchView) |
| `base_k2`, `base_qwen9b`, `base_qwen4b`, `base_ling` | ArchView run with the same four SLMs (`baselines/archview_step0.py`) |
| `claude_code` | Claude Code with Claude 3.5 Sonnet, the general-purpose agent of ArchView's study (views released with that study) |
| `claude_code_haiku` | Claude Code with Claude Haiku 4.5: the same agent and prompt, run on the 100 repositories with only the model changed (baseline iii of the paper) |

## sample.csv, sample_design.json, specs/

`sample.csv` has one row per sampled repository (100). `key` names the repository everywhere in the package.

| column | meaning |
|---|---|
| `repository`, `clone_url` | the GitHub repository |
| `commit` | the pinned commit: the last commit on or before `collected_on`, the date ArchView collected the repository |
| `reference_image_url` | where the reference view is in the repository (from Migliorini et al.'s annotations); never given to ViewSmith |
| `concern`, `qas`, `granularity`, `notation`, `size_bytes` | the stratification labels |

`sample_design.json` records how the sample was drawn: iterative stratification over 2,200 draws, seed, population
(329), and the largest and mean deviation of a label's share from the population (0.0057 and 0.0024).

`specs/<key>.json` is the view specification given to ViewSmith: the 17 annotated attributes of the reference view.
The dataset's four other fields (Technologies, Design Overlays, Notes, Image URL) describe the reference image itself
and are withheld from every system.

To regenerate views, each repository is exported at `commit` without `.git`, and all images, diagram sources
(`.puml`, `.drawio`, `.dot`, `.mmd`, ...) and image links and diagram blocks in documentation are removed, so no system
can copy the reference view; the rules are in `viewsmith/sanitize.py`.

## views/

`views/<system>/<key>/` holds what each system drew.

| file | systems | meaning |
|---|---|---|
| `view.png` | all | the generated view as an image |
| `view.py` / `view.puml` | all | its drawing code: the `diagrams` library (Python) or PlantUML |
| `view.json` | ViewSmith | the view model: elements, relations, groups, steps |
| `view.render.json` | ViewSmith | the renderer's record: layout variants tried and their lint penalties, icons chosen |
| `check.json` | ViewSmith | the View Checker's repairs |
| `timing.json` | ViewSmith | seconds and tokens per step |

For ArchView on SLMs, `views/base_*/<key>/` is the whole run folder: `summary.json` (the repository summary),
`attempt_1.py` to `attempt_3.py` (the drawing code of each attempt), `step0_meta.json` (per attempt: finish reason,
tokens, seconds and the error it raised) and `view.png` when an attempt drew one. All 100 runs per SLM finished. One
view was drawn as a PDF (`base_k2/ShiftLeftSecurity_traceleft/view.pdf`); its `view.png` is the first page converted
with macOS `sips`, as the judges saw it.

Missing views: `slm_k2` drew none for `IceFireDB_IceFireDB`; ArchView released none with DeepSeek V2.5 for
`IceFireDB_IceFireDB` and `anjuchamantha_EMonitor`. A missing view scores 0 on every measure.

## judge/, judge_key/

The blind judging batch. `judge/cases/caseNNNN/judgement.json` is one judge's verdict on one generated view against
its reference view: for each of Clarity, Completeness and Consistency a `rating` (Meets / Partially Meets / Does Not
Meet Expectations) and a `justification`. `judge/slices.json` lists the slices of 15 cases that each judge agent
rated, and `judge/RUBRIC.txt` the rubric they were given (also in `prompts/`).

`judge_key/key.json` reveals each case: `system`, `repo`, and `repeat_of` for the 56 cases that repeat an earlier case
under another number (to measure the consistency of the judges; only first copies are scored). `judge_key/missing.json`
lists the three views that do not exist and were therefore not judged. The judges never saw this key.

## judge_archview_slm/, judge_archview_slm_key/

The same rubric and judges, in a separate blind batch of the 17 views drawn by ArchView on SLMs (16 K2 Horizon, 1 Ling
3.0 Tiny) plus one repeat. Same layout as `judge/` and `judge_key/`; `missing.json` lists the 383 runs that drew no
view.

## judge_claude_code/, judge_claude_code_key/, structural_claude_code/, structural_claude_code_key/, ssim/ssim_claude_code.json

Claude Code, added after the main experiment. `views/claude_code/<key>/` holds its 99 views: `view.png` is the image
released with ArchView's study, and `view.puml` its PlantUML source, read from the `plantuml` text chunk that PlantUML
writes into every PNG (the study kept no `.puml` files); only the first `@startuml ... @enduml` block is kept, without
PlantUML's version footer. `oracle-quickstart_oci-confluent` has no view and scores 0 on every measure.

- `judge_claude_code/`: a third blind batch with the same rubric, judges and slices of 15: the 99 views, 10 repeats,
  and 30 anchors, views of the main batch judged again (one per repository, drawn at random; `judge_claude_code_key/
  anchors.json` names the main case of each). The anchors measure the drift between the batches.
- `structural_claude_code/`: blind alignment cases and answers, same brief; the graphs of the views are in
  `structural_claude_code_key/graphs/`, the reference graphs are those of `structural_key/graphs/`.
- `ssim/ssim_claude_code.json`: SSIM against the reference images, as for every system.

`evaluation/claude_code.py` scores all three (`results/claude_code.json`).

## structural/, structural_key/

Structural fidelity (R2ABench's L1 metrics).

- `structural_key/graphs/reference__<key>.json`: the graph of each reference view, read from the reference image by
  one model and checked by a second one (`prompts/reference_graph_*`).
- `structural_key/graphs/<system>__<key>.json`: the graph of what each system drew, read deterministically from its
  drawing code (`evaluation/graph_metrics/drawn.py`).
- `structural/cases/caseNNNN.json`: a blind alignment case: the components of a reference and a generated view as
  anonymous ids with their view context; `structural/answers/caseNNNN.json`: the aligner's answer (one-to-one, split
  and merge matches); `structural/ALIGN_PROMPT.md`: the aligner's instructions.
- `structural_key/key.json`: the system, repository and id mapping of every case, and the four views that could not
  be scored (`failed`, with the reason).

Each graph lists `nodes`, `entity_nodes`, `grouping_nodes` (containers), directed `edges`, `undirected_edges` and
display `labels`.

## ssim/

`ssim.json`: SSIM of every view against its reference image, `<system>|<key>` to a value or null (no view), computed
as ArchView does (`evaluation/graph_metrics/ssim.py`, `evaluation/compute_ssim.py`). The reference images are not
redistributed, so this file is shipped and `reproduce.py` starts from it; download the images from
`sample.csv` to recompute it. One reference (`alexprut_earth-defender`) cannot be decoded by PIL as downloaded; its
values were computed from a lossless PNG re-encoding of the same image (same size).

## telemetry/

`telemetry_slm.json`: tokens and GPU time of the four ViewSmith runs over the sample. `telemetry_all.json`: the same
for all eight local runs (ViewSmith and ArchView on the four SLMs). `telemetry_interrupted.json`: the ArchView sessions
that did not finish (stopped for fixes to the baseline, or interrupted), whose work was partly reused and partly redone;
their GPU time is on top of `telemetry_all.json`. `runs.jsonl`: start, end and wall time of each run on the DGX Spark.

## human_eval/

Blinded human evaluation of 19 repositories of the sample by two raters on a static website.
Per repository, the views of ViewSmith (K2 Horizon 7B), ArchView (Claude 3.5 Sonnet), Claude Code (Claude Haiku 4.5)
and ArchView (K2 Horizon 7B) were shown as views A-D in a random order, next to the reference view and the judge's
3Cs ratings; a system without a view was shown as "no view". `ratings_<rater>.json`: each rater's answers (agreement
with each judge rating, with a justification when disagreeing; Accuracy and Level of Detail with justifications).
`key.json`: which system is behind each label. `study.json`: what the raters saw, without the images.
`evaluation/human_eval.py` computes the results (`results/human_eval.json`).
