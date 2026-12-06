# llm-inference-optimizer

**Stop guessing why your model is slow or out of memory. Measure it, then fix it.**

An agent skill that audits your hardware, plans one-variable-at-a-time experiments, and proves with numbers what each optimization actually bought you — TTFT, inter-token latency, throughput, peak VRAM and quality drift against a baseline. It covers three pillars: attention kernels (SDPA, Flash Attention 2/3), quantization (INT8, NF4 4-bit via bitsandbytes) and speculative decoding (draft models, assisted generation).

```
/llm-inference-optimizer "this 7B model OOMs on my 16 GB GPU — make it fit without wrecking quality"
```

> **Status: v1.0 of this edition.** The workflow, the reference files and both scripts come from Kyle Durepos's `inference-optimizer` skill (see [Credits](CREDITS.md)); this edition renames, documents, packages and fixes it, and was checked statically (frontmatter, compile, argument handling). The protocol is designed to be re-run by you on your own hardware: **no benchmark numbers ship with this repo**, because numbers from someone else's GPU are not evidence about yours. Run it and you get your own.

## Why measure instead of copy a tutorial

A quantization or attention change is a hypothesis, not an upgrade. It can lower VRAM and raise latency, or be silently ignored because the kernel you asked for isn't supported on your compute capability. This skill refuses to report a technique as active unless it was **verified at runtime**, and refuses to report a speedup it didn't measure.

| Claim | What this skill does instead |
|---|---|
| "Flash Attention is on because I set the flag" | Verifies the runtime SDPA backend; reports `NOT VERIFIED` if it can't |
| "4-bit is 4× faster" | Measures it — notes that bitsandbytes NF4 is **weight-only**, compute still runs fp16/bf16, and is often not faster |
| "Quality is unchanged" | Runs a deterministic quality comparison and reports the drift |
| "About 2× on a T4" | Reports nothing until it ran on *your* T4, and labels CPU runs as pipeline checks, not performance |

Every capability is classified as **SUPPORTED**, **UNSUPPORTED**, **NOT INSTALLED** or **NOT VERIFIED**. Optimizations whose requirements are unmet are reported as unsupported and the baseline is kept.

## What it does

| # | Stage | Output |
|---|---|---|
| 1 | Hardware audit (mandatory, before loading anything) | OS, Python, PyTorch, CUDA + runtime, GPU name, compute capability, total/free VRAM, supported dtypes (fp16/bf16/fp8), installed kernel and quantization libraries |
| 2 | Plan | Memory estimate against free VRAM, one variable at a time, baseline first, ask before expensive runs or large downloads |
| 3 | Run | Warm-up, memory reset, measured generations, `torch.cuda.synchronize()` before GPU timings, raw results saved |
| 4 | Report | Environment, baseline, change, metrics, % delta, verification status, recommendation, limitations |

Metrics recorded: **TTFT** (separately from full generation), **ITL** from token-level timestamps, **throughput**, **total latency**, **peak VRAM**, **draft acceptance rate**, **quality drift**. Every experiment is appended to `results/ablation.csv` and `results/ablation.json` with model revision, hardware, config, software versions and verification status — the baseline is never overwritten.

## Install

Python 3.8+ for `install.py` (the benchmark scripts themselves need PyTorch and Transformers, installed only when you actually run a benchmark). In the folder that holds this README:

```bash
python install.py
```

Windows: `py -3 install.py`. It validates the skill (frontmatter, description length, scripts compile), then copies it to `~/.claude/skills/llm-inference-optimizer` and stops, copying nothing, if a check fails. Other agents: `python install.py --target agents` (`~/.agents/skills`) or `--dest <folder>`. `python install.py --check` validates without copying. Restart your agent afterwards.

Manual install: copy this whole folder to `<your skills folder>/llm-inference-optimizer`. The folder name must match the `name` in `SKILL.md`.

## Run a benchmark yourself

```bash
# 1. What can this machine actually do?
python scripts/hardware_audit.py

# 2. A controlled comparison (see --help for the full flag set)
python scripts/benchmark.py --help
```

`hardware_audit.py` prints a JSON capability report and never loads a model. `benchmark.py` implements the protocol — environment capture, baseline, one changed variable, measured runs, quality comparison, and appended results files — so a comparison uses identical prompts, token lengths, generation length, batch size, sampling config and hardware.

Works on a laptop CPU (verifies your pipeline, clearly labelled as not a GPU performance result), a local NVIDIA GPU, or a Kaggle/Colab notebook. It does **not** assume Windows has CUDA, and does **not** assume a notebook has the GPU you expect: Kaggle commonly hands out a T4 (compute 7.5) or P100 (6.0), which changes what is supported.

## What's in the box

```
SKILL.md                 # the workflow, metrics definitions, decision policy
references/
  attention.md           # SDPA / Flash Attention, backend verification, GPU architecture limits
  quantization.md        # INT8 / 4-bit / bitsandbytes / QLoRA, memory estimation
  speculative-decoding.md# assisted generation, draft models, compatibility checks
scripts/
  hardware_audit.py      # JSON capability report, no model loading
  benchmark.py           # the measurement protocol + results writer
```

## Safety defaults

- No credentials are read or logged. Downloaded scripts are never executed.
- Your files and previous benchmark results are never deleted; the baseline is never silently changed.
- No unnecessary dependency installs — it asks before upgrades, large model downloads, or paid cloud runs.

## Requirements

- `hardware_audit.py`: Python 3.8+. PyTorch optional but recommended (without it, GPU facts come back as `NOT VERIFIED`).
- `benchmark.py`: Python 3.8+, `torch`, `transformers`, `accelerate`; `bitsandbytes` only for the quantization pillar; `flash-attn` only for the Flash Attention pillar.
- No API keys. No hosted service is called.

## Licence and credits

MIT. **Original author: Kyle Durepos ([@mojomast](https://github.com/mojomast))**, from the `inference-optimizer` skill in [open-higgsfield-skills](https://github.com/mojomast/open-higgsfield-skills) — that is where the workflow, references and benchmark protocol come from. Repackaged and documented by [@TakbirZaman](https://github.com/TakbirZaman), 2026.

See [`CREDITS.md`](CREDITS.md) for the full provenance and the list of changes in this edition, and [`LICENSE`](LICENSE) for both copyright notices. No third-party code or benchmark data is bundled; the models you audit are licensed by their own publishers.