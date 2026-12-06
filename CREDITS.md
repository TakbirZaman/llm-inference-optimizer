# Credits and provenance — llm-inference-optimizer

## Author

Created by **Takbir Zaman Bhuiyan** ([@TakbirZaman](https://github.com/TakbirZaman)), 2026.

## Licence

Original text, references and scripts in this repository: **MIT** (see [`LICENSE`](LICENSE)).

## What is original to this repository

Everything: `SKILL.md`, the three files in `references/`, `scripts/hardware_audit.py`, `scripts/benchmark.py`, `install.py`, this README and `CREDITS.md`.

No third-party code, benchmark data or documentation text is copied into this repo, so there is no upstream licence file to carry alongside it.

## What is deliberately not included

- **No benchmark numbers.** A result measured on someone else's GPU is not evidence about yours. The repo ships the protocol, you produce the numbers.
- **No model weights.** Model licensing is the model publisher's; weights are downloaded by you, under their own terms.
- **No vendored libraries.** `torch`, `transformers`, `accelerate`, `bitsandbytes`, `flash-attn` and any evaluation tooling are installed by you from their official distributions. None of their code or licence text is redistributed here.

## Methods and sources referenced (nothing copied)

| Source | What it informed | Licence / terms |
|---|---|---|
| [PyTorch SDPA documentation](https://pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html) and [`torch.nn.attention.sdpa_kernel`](https://pytorch.org/docs/stable/backends.html) | Backend enumeration and the requirement to verify the *runtime* backend rather than a config flag | BSD-style (PyTorch) — documentation read, not bundled |
| [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) | Flash Attention 2/3 hardware requirements (Ampere+, fp16/bf16; FA3 Hopper-only) | BSD-3-Clause — studied, not bundled |
| [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) documentation | NF4 / INT8 loading being **weight-only**, with compute in fp16/bf16 | MIT — documentation read, not bundled |
| [Hugging Face Transformers](https://github.com/huggingface/transformers) docs on assisted generation and streaming | Speculative decoding implementations and token-level timestamp capture | Apache-2.0 — documentation read, not bundled |
| Papers: *FlashAttention* (Dao et al.), *LLM.int8()* (Dettmers et al.), *QLoRA* (Dettmers et al.), *Fast Inference from Transformers via Speculative Decoding* (Leviathan et al.) | The metric definitions (TTFT, ITL, throughput, acceptance rate) and the one-variable-at-a-time discipline in `SKILL.md` | Read as literature; no text copied |

## Naming

This skill is unrelated to, and shares no code with, the author's separate `infer-bench` repository. "Inference optimizer" here describes the skill's purpose, not a product or service mark.

## Third-party names

PyTorch, CUDA, NVIDIA, Transformers, bitsandbytes, Flash Attention, Kaggle and Google Colab are trademarks or project names of their respective owners, used descriptively only. This project is not affiliated with or endorsed by any of them.