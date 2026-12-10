"""Download the Qwen3.5 checkpoints for the serving sweep into $HF_HOME (the isolated cache; see download_models.sh)."""
import sys

from huggingface_hub import snapshot_download

REPOS = sys.argv[1:] or ['Qwen/Qwen3.5-4B', 'RedHatAI/Qwen3.5-4B-FP8-dynamic', 'Qwen/Qwen3.5-9B',
                        'RedHatAI/Qwen3.5-9B-FP8-dynamic']
for repo in REPOS:
    print('==', repo, flush=True)
    try:
        print(snapshot_download(repo, max_workers=8), flush=True)
    except Exception as e:
        print('FAILED', repo, type(e).__name__, str(e)[:300], flush=True)
print('ALL_DONE', flush=True)
