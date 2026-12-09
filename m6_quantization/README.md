---
base_model: unsloth/Llama-3.2-3B-Instruct
library_name: llama.cpp
pipeline_tag: text-generation
license: llama3.2
tags:
- gguf
- q4_k_m
- lora
- fine-tuned
---

# Talk Like Elon (Q4_K_M GGUF)

An experimental Llama 3.2 3B Instruct model fine-tuned with LoRA on a small collection of question-and-answer pairs derived from public Elon Musk interview transcripts, then exported to GGUF Q4_K_M. This is an AI-generated style imitation; it is not Elon Musk and is not endorsed by him or his companies.

## Base model and fine-tuning

- Base: [`unsloth/Llama-3.2-3B-Instruct`](https://huggingface.co/unsloth/Llama-3.2-3B-Instruct), based on Meta Llama 3.2 3B Instruct.
- Adapter: `A_r16_lr2e-4_ep3` (LoRA rank 16, alpha 16; selected by validation loss).
- Training data: project dataset [`data/elon_qa.json`](https://github.com/RoshanHelmy/AI-Platforms-Final-Project/blob/main/data/elon_qa.json), containing 253 training and 37 held-out test pairs from interview transcript sources. Training used 223 train and 30 validation examples after a grouped validation split.
- Chat template: Llama 3.1 / Unsloth.
- Quantization: GGUF `Q4_K_M`.

## Intended use

Educational demonstration of LoRA fine-tuning and GGUF quantization for an AI Platforms course. Use for experimentation with local inference and studying model behavior. Clearly disclose that outputs are generated imitation and not authentic statements.

## Limitations

This is a small model trained on a small dataset. It can fabricate facts, repeat itself, produce inaccurate or outdated statements, and imitate a real person's style in ways that may mislead readers. It is not suitable for news, financial, legal, medical, safety-critical, identity verification, or attribution decisions. Quantization may further affect output quality. Do not present generated answers as quotations or statements by Elon Musk.

## Data source and rights

The training examples are derived from public interview transcript sources identified in the project dataset. The dataset's provenance does not by itself establish permission to redistribute every transcript-derived example. Users should review source terms and applicable copyright/privacy requirements before reuse. This model card does not grant rights to the underlying interview content or a person's likeness.

## License terms

The base Llama 3.2 model is governed by the [Llama 3.2 Community License](https://dev.meta.ai/llama/llama3_2/license) and [Acceptable Use Policy](https://dev.meta.ai/llama/llama3_2/use-policy), not a standard OSI open-source license. Use and redistribution of this derivative must comply with those terms, including applicable attribution and notice requirements. The interview-derived dataset may carry separate rights and restrictions; those are not superseded by the base model license. Review the linked terms before redistributing this model.

The distribution must include the accompanying `NOTICE.txt` with the model artifact. This notice does not replace the full license or the acceptable use policy.

## Evaluation

Before/after quantization results are pending. The planned prompt set is the complete held-out test split, with the same system prompt and greedy generation settings on both models. See `benchmark_protocol.md` in the project repository for the protocol. Do not treat validation loss as a quality score.

## Inference

Use a GGUF-compatible runtime. Apply the same system prompt and Llama 3.1 chat template recorded in the project adapter metadata. The team should add the final repository ID, exact GGUF filename, and runtime-specific load instructions after publishing and validating the artifact.
