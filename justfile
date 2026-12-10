# tiny random model, random lens maps, CPU: runtime errors only
smoke:
    CUDA_VISIBLE_DEVICES='' uv run --no-sync python scripts/02_lens_readout.py --smoke --why "smoke: runtime errors only" --out outputs/smoke

# which open tokenizer reproduces the pasted token split
tokenizers:
    uv run --no-sync python scripts/01_tokenizer_match.py

# lens readout of the Gaberil sentence (GPU; queue it with pueue)
readout model="Qwen/Qwen3.5-9B" why="":
    uv run --no-sync python scripts/02_lens_readout.py --model {{model}} --why "{{why}}"

# directories with more than 8 files
layout:
    python3 ~/.agents/skills/repo-setup/scripts/check_layout.py .
