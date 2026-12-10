# `serving/`: the model server and the experiment's run

The paper's views were generated on one NVIDIA DGX Spark (GB10, 128 GB unified memory) with vLLM 0.33 in the NGC
container `nvcr.io/nvidia/vllm:26.11-py3`, one model at a time, BF16, thinking off. The full configuration is in
[`docs/IMPLEMENTATION.md`](../docs/IMPLEMENTATION.md#serving-and-sampling). Any OpenAI-compatible server that supports
JSON-schema output also works for generating views (for example llama.cpp's `llama-server`); outputs then differ
from ours.

| script | what it does |
|---|---|
| `serve_vllm.sh` | starts vLLM in Docker for one model (`MODEL=...`), bound to 127.0.0.1; `serve_vllm.sh stop` stops it |
| `run_experiment.sh` | the experiment: for each model, the environment check, then ViewSmith (`viewsmith.batch`) and the ArchView baseline (`baselines.archview_step0`) over the repositories, with GPU and server telemetry and a call log of every request and answer |
| `download_models.py`, `download_models.sh` | download model weights from Hugging Face into an isolated cache |
| `smoke_test.py`, `json_probe.py`, `thinking_probe.py` | check a running server: a few calls, JSON-schema output, the thinking switch |
| `sweep.sh`, `bench_concurrency.py`, `summarize_sweep.py`, `time_models.sh` | the concurrency sweep that chose `--max-num-seqs` per model |
| `time_think_vs_nothink.sh` | the pilot that compared thinking on and off |
| `parity_check.py` | compares two runs of the pipeline step by step |

The paper's sample of 100 repositories: `SAMPLE=data/sample_design.json serving/run_experiment.sh` (its `sample` list). The scripts expect the cleaned repositories in `data/repos_clean/<key>/` and the specifications in
`data/specs/` (see [`data/README.md`](../data/README.md)).

```bash
MODEL=Qwen/Qwen3.5-4B serving/serve_vllm.sh
python -m viewsmith.doctor --server http://127.0.0.1:8000
MODELS="Qwen/Qwen3.5-4B" PARTS=slm serving/run_experiment.sh
```

The four models: `Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-9B`, `IFM/K2-Horizon-7B`, `inclusionAI/Ling-3.0-tiny`.
