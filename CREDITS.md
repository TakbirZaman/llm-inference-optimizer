# Credits and provenance — llm-inference-optimizer

## Upstream and original author

This skill **starts from `inference-optimizer`**, part of
[`mojomast/open-higgsfield-skills`](https://github.com/mojomast/open-higgsfield-skills):

> **Copyright (c) 2026 Kyle Durepos (mojomast)** — https://github.com/mojomast — MIT

That skill is not published on its own; it ships inside the higgsfield pack. The pack's `NOTICE` names Kyle Durepos as the author of the original text and scripts.

**Credit for the workflow, the three reference files and both benchmark scripts belongs to Kyle Durepos.** The measurement protocol, the capability-classification scheme (SUPPORTED / UNSUPPORTED / NOT INSTALLED / NOT VERIFIED) and the "never fabricate a speedup" rules are his design. This repository is a repackaged and lightly adapted edition.

## Maintainer of this edition

Repackaged by **Takbir Zaman Bhuiyan** ([@TakbirZaman](https://github.com/TakbirZaman)), 2026: renamed, made installable standalone, documented, and fixed. See *Changes in this edition*.

## Licence

MIT, inherited from upstream. The upstream copyright notice is retained in [`LICENSE`](LICENSE) alongside this edition's, exactly as MIT requires. Any redistribution must keep both.

## Changes in this edition

| Change | Why |
|---|---|
| Renamed the skill `inference-optimizer` → `llm-inference-optimizer` | Standalone, searchable repo name; folder name must match `name` in `SKILL.md` |
| Removed the "Infer-Bench" naming from the description and `benchmark.py` | It collided with an unrelated public repo of the same name and implied an affiliation that does not exist |
| Added `install.py` (validate, then copy to `~/.claude/skills` / `~/.agents/skills`; `--check`, `--dest`) | Upstream installs the whole 46-skill pack; this skill is usable on its own |
| Added `README.md`, `CREDITS.md`, package `LICENSE` | Standalone repo needs install steps, provenance and a licence |
| `SKILL.md`: added the upstream credit comment | Attribution visible where the skill is read |

**The workflow, the four workflow stages, the pillars, the metrics table and the decision policy are unchanged upstream work.**

## What is deliberately not included

- **No benchmark numbers.** A result from someone else's GPU is not evidence about yours. The repo ships the protocol; you produce the numbers.
- **No model weights and no vendored libraries.** `torch`, `transformers`, `accelerate`, `bitsandbytes` and `flash-attn` are installed by you from their official distributions. None of their code or licence text is redistributed here.

## Methods and sources referenced (nothing copied)

| Source | What it informed | Licence / terms |
|---|---|---|
| [PyTorch SDPA docs](https://pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html) and [`torch.nn.attention.sdpa_kernel`](https://pytorch.org/docs/stable/backends.html) | Backend enumeration; verifying the *runtime* backend rather than a config flag | BSD-style (PyTorch) — read, not bundled |
| [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) | Flash Attention 2/3 hardware requirements (Ampere+, fp16/bf16; FA3 Hopper-only) | BSD-3-Clause — studied, not bundled |
| [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) docs | NF4/INT8 loading being **weight-only**, with compute in fp16/bf16 | MIT — read, not bundled |
| [Hugging Face Transformers](https://github.com/huggingface/transformers) docs on assisted generation and streaming | Speculative decoding implementations and token-level timestamp capture | Apache-2.0 — read, not bundled |
| *FlashAttention* (Dao et al.), *LLM.int8()* (Dettmers et al.), *QLoRA* (Dettmers et al.), *Fast Inference from Transformers via Speculative Decoding* (Leviathan et al.) | Metric definitions (TTFT, ITL, throughput, acceptance rate) and the one-variable-at-a-time discipline | Read as literature; no text copied |

## Third-party names

PyTorch, CUDA, NVIDIA, Transformers, bitsandbytes, Flash Attention, Kaggle and Google Colab are trademarks or project names of their respective owners, used descriptively only. Not affiliated with or endorsed by any of them.