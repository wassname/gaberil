"""Run one of this project's scripts on a Modal GPU and copy its output directory back.

    modal run --detach scripts/modal/run.py::main --script scripts/02_lens_readout.py --args "--model Qwen/Qwen3.6-27B --why '...'"

The script must take `--out <dir>`. Output is copied to outputs/<run id>/ locally. Models and lenses are cached on a Volume.
For a model larger than one GPU, fetch the weights on a CPU container first, then ask for several GPUs:

    modal run --detach scripts/modal/run.py::download --repo Qwen/Qwen3.5-122B-A10B
    GABERIL_GPU=H100:4 modal run --detach scripts/modal/run.py::main --script ... --args "--model Qwen/Qwen3.5-122B-A10B ..."
"""

import os
import secrets
import shlex
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import modal

ROOT = Path(__file__).parents[2]
RESULTS = "gaberil-results"
hf_cache = modal.Volume.from_name("gaberil-hf-cache", create_if_missing=True)
results = modal.Volume.from_name(RESULTS, create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.13")
         .apt_install("git")
         .uv_sync(str(ROOT), frozen=True, uv_version="0.11.3")
         .env({"HF_HOME": "/hf", "PYTHONUNBUFFERED": "1", "PYTHONPATH": "/app/src"})
         .add_local_dir(ROOT, "/app", ignore=["outputs", ".venv", ".git", ".pi", "slop", "docs", "**/__pycache__", ".local"]))
app = modal.App("gaberil", image=image)


@app.function(cpu=4, memory=8192, volumes={"/hf": hf_cache}, timeout=3 * 3600, retries=0, max_containers=1)
def fetch(repo: str):
    from huggingface_hub import snapshot_download

    try:
        print(snapshot_download(repo, max_workers=16), flush=True)
    finally:
        hf_cache.commit()


@app.local_entrypoint()
def download(repo: str):
    fetch.remote(repo)


@app.function(gpu=os.environ.get("GABERIL_GPU", "H100"), cpu=8, memory=65536, volumes={"/hf": hf_cache, "/results": results},
              timeout=3600, retries=0, max_containers=1)
def run(script: str, args: list[str], run_id: str):
    try:
        subprocess.run(["/.uv/.venv/bin/python", script, "--out", f"/results/{run_id}", *args], cwd="/app", check=True)
    finally:
        results.commit()
        hf_cache.commit()


@app.local_entrypoint()
def main(script: str, args: str = ""):
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ_") + Path(script).stem + "_" + secrets.token_hex(3)
    print(f"run_id {run_id}", flush=True)
    try:
        run.remote(script, shlex.split(args), run_id)
    finally:
        (ROOT / "outputs").mkdir(exist_ok=True)
        subprocess.run([sys.executable, "-m", "modal", "volume", "get", "--force", RESULTS, run_id, str(ROOT / "outputs")],
                       check=True, timeout=300)
        print(f"outputs/{run_id}/", flush=True)
