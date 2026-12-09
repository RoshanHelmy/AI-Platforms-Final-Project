# M6 quantization benchmark protocol

## Prompt set

`benchmark_prompts.json` contains the complete 37-row held-out `test` split from `data/elon_qa.json`, including reference answers and source identifiers. Do not use these rows for training or model selection.

## Frozen generation settings

Use these settings on both the pre-quantized fine-tuned model and the Q4_K_M GGUF:

- System prompt: the exact prompt saved in the selected adapter's `run_summary.json`.
- Chat template: Llama 3.1 / Unsloth, matching the adapter tokenizer's `chat_template.jinja`.
- `max_new_tokens=200`.
- Greedy decoding: `do_sample=False` (temperature and top-p are inactive).
- `repetition_penalty=1.0`.
- Same 37 question strings, in the same order, with no conversation history.

These reproduce the notebook's default `ask()` settings. M5 should confirm this is the agreed scoring setup and provide the rubric before scores are reported; the repository currently contains no M5 rubric or separate M5 notebook.

## Measurements to record

For each model, save the answer for every question and capture the runtime, model file size in bytes, hardware, software/runtime versions, and generation settings. Use the same machine for both speed measurements. Warm up each model consistently, then time the same prompts and report median latency and generated tokens/second. Score both output sets with M5's same rubric; report per-metric aggregate and note any token-limit hits.

The notebook's existing fine-tuned baseline is loaded with Unsloth/bitsandbytes 4-bit. State that explicitly as the pre-quantization comparator unless M5 chooses another checkpoint. Do not compare timings across different hardware.

## Current status

The local workspace does not have Unsloth, llama.cpp, or a CUDA device installed, and no M5 rubric is present. This file and the prompt manifest prepare the comparison; it does not contain measured results.
