---
license: llama3.2
language:
- en
base_model:
- unsloth/Llama-3.2-3B-Instruct
pipeline_tag: text-generation
library_name: llama.cpp
tags:
- gguf
- q4_k_m
- lora
- fine-tuned
- llama-cpp
---
# Talk Like Elon (Q4_K_M GGUF)

An experimental Llama 3.2 3B Instruct model fine-tuned with LoRA on a small collection of question-and-answer pairs derived from public Elon Musk interview transcripts, then exported to GGUF `Q4_K_M`. This is an AI-generated style imitation; it is not Elon Musk and is not endorsed by him or his companies.

## Base Model and Fine-Tuning
- **Base model:** `unsloth/Llama-3.2-3B-Instruct` (based on Meta Llama 3.2 3B Instruct)
- **Adapter:** `A_r16_lr2e-4_ep3` (LoRA rank 16, alpha 16; selected by validation loss)
- **Training data:** Project dataset `data/elon_qa.json`, containing 253 training and 37 held-out test pairs from public interview transcript sources (split internally into 223 training and 30 validation examples; held-out test pairs come from Joe Rogan Experience episodes 1169 parts I–V, separate from training/validation interviews)
- **Chat template:** Llama 3.1 / Unsloth
- **Quantization:** GGUF `Q4_K_M` (`Llama-3.2-3B-Instruct.Q4_K_M.gguf`, 1.88 GB on disk in benchmark)

## Intended Use
Educational demonstration of LoRA fine-tuning and GGUF quantization for an AI Platforms course. Use for experimentation with local inference and studying model behavior. Clearly disclose that outputs are generated imitation and not authentic statements.

## Limitations
This is a small model trained on a small dataset. It can fabricate facts, repeat itself, produce inaccurate or outdated statements, and imitate a real person's style in ways that may mislead readers. It is not suitable for news, financial, legal, medical, safety-critical, identity verification, or attribution decisions. Quantization may further affect output quality. Do not present generated answers as quotations or statements by Elon Musk.

## Data Source and Rights
The training examples are derived from public interview transcript sources identified in the project dataset. The dataset's provenance does not by itself establish permission to redistribute every transcript-derived example. Users should review source terms and applicable copyright/privacy requirements before reuse. This model card does not grant rights to the underlying interview content or a person's likeness.

## License Terms
The base Llama 3.2 model is governed by the **Llama 3.2 Community License Agreement** and **Acceptable Use Policy**, not a standard OSI open-source license. Use and redistribution of this derivative must comply with those terms, including applicable attribution and notice requirements. The interview-derived dataset may carry separate rights and restrictions; those are not superseded by the base model license. Review the linked terms before redistributing this model.

The distribution includes the accompanying `NOTICE.txt` with the model artifact. This notice does not replace the full license or the acceptable use policy.

## Evaluation
Evaluated across all **37 held-out test questions** (`split == "test"`) from `elon_qa.json` using the shared system prompt, greedy decoding (`temperature=0.0`), `max_new_tokens=128`, and no repetition penalty (`repeat_penalty=1.0`). Do not treat validation loss or perplexity as a quality score.

| Metric | Pre-GGUF Fine-Tuned (Unsloth 4-bit LoRA, M5 Eval) | Quantized `Q4_K_M` GGUF (M6 Matched Eval) |
| :--- | :--- | :--- |
| **Model / Artifact Format** | Unsloth + bitsandbytes 4-bit LoRA (`A_r16_lr2e-4_ep3`) | GGUF `Q4_K_M` (`Llama-3.2-3B-Instruct.Q4_K_M.gguf`) |
| **Artifact Size** | *Not reported in M5's evaluation* | **1.88 GB** |
| **Test Set Coverage** | 37 held-out pairs (`max_new_tokens=128`) | 37 held-out questions (`max_new_tokens=128`, `repeat_penalty=1.0`, 4,188 total tokens) |
| **Average Latency** | *Not reported in M5's evaluation* | **45,782.3 ms** (~45.8 s / prompt) |
| **Average Throughput** | *Not reported in M5's evaluation* | **2.44 tokens/sec** |
| **Perplexity on 37 Real Answers** | **14.33** (avg loss 2.663 vs. 28.06 / loss 3.334 for 4-bit base) | *N/A (generation benchmark)* |
| **Looping Rate (no penalty, `T=0`)** | **75.7%** (0% with `rep_pen=1.15`) | **81.1%** |
| **Hit 128-Token Cap** | **75.7%** (64.9% with `rep_pen=1.15`) | **75.7%** |
| **Average Answer Words** | **91.5** (93.5 with `rep_pen=1.15`) | **91.2** |
| **ROUGE-L vs. Reference** | **0.098** (0.112 with `rep_pen=1.15`) | **0.106** |

### Key Behavioral Observations
- **Looping & length:** With greedy decoding (`T=0`) and no repetition penalty at `max_new_tokens=128`, looping remained high in both the 4-bit LoRA baseline (**75.7%**) and `Q4_K_M` GGUF (**81.1%**), with identical token-cap hit rates (**75.7%**) and nearly identical average answer lengths (**91.5** vs. **91.2** words), while ROUGE-L stayed low at **0.098** vs. **0.106**[cite: 2].
- **Hallucinations & drift (M5 observations):** On unanswerable probe questions, both 4-bit base and fine-tuned models answered rather than admitting uncertainty, and occasional off-topic drift or blunt generalizations occurred.

### Comparison Conclusion
Neither version strictly dominates across every metric; each is better suited to a different stage of the workflow:
- **Overall quality parity:** Quantizing to `Q4_K_M` preserves the fine-tuned model's generation behavior almost unchanged—matching the 128-token cap rate (**75.7%** vs. **75.7%**) and average length (**91.2** vs. **91.5** words), scoring slightly higher on ROUGE-L (**0.106** vs. **0.098**), and trading off a modest **+5.4 percentage point** increase in unpenalized greedy looping (**81.1%** vs. **75.7%**)[cite: 2].
- **When `Q4_K_M` GGUF is better (Deployment & Portability):** It is the better choice for local CPU/GPU deployment via `llama.cpp` because it packages the merged weights into a single **1.88 GB** self-contained file without requiring PyTorch, Unsloth, or `bitsandbytes` dependencies[cite: 2].
- **When the Pre-GGUF 4-bit LoRA is better (Training & GPU Evaluation):** It is preferable during training, adapter experimentation, and GPU-accelerated evaluation where `bitsandbytes` + Unsloth run directly and where a repetition penalty (`rep_pen=1.15`) was already verified to eliminate looping (**0%**)[cite: 2].

## Inference
- **Repository:** `abdelgelilahmed9/talk-like-elon-llama-3.2-3b-q4km`
- **GGUF Filename:** `Llama-3.2-3B-Instruct.Q4_K_M.gguf`

Use a GGUF-compatible runtime (`llama.cpp` or `llama-cpp-python`) with the Llama 3.1 chat template and the project's shared system prompt:

```python
from huggingface_hub import hf_hub_download
from llama_cpp import Llama
SYSTEM_PROMPT = (
    "You are Elon Musk. Answer the question in the first person, in his speaking style: "
    "direct, casual, curious, with dry humor. Keep answers concrete and fairly short. "
    "Do not invent facts you are not sure about."
)
model_path = hf_hub_download(
    repo_id="abdelgelilahmed9/talk-like-elon-llama-3.2-3b-q4km",
    filename="Llama-3.2-3B-Instruct.Q4_K_M.gguf",
)
llm = Llama(model_path=model_path, n_ctx=2048, n_gpu_layers=-1)
response = llm.create_chat_completion(
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "What is the biggest bottleneck to getting humans to Mars?"},
    ],
    max_tokens=128,
    temperature=0.0,
    repeat_penalty=1.0,
)
print(response["choices"][0]["message"]["content"])

### Running the API service

Install the service dependencies with `python -m pip install -r requirements.txt`, then start the API from the repository root:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The service runs the GGUF model locally with `llama-cpp-python`; it does not call an OpenAI or other model inference API and needs no inference API key. The configured Hugging Face model repository is public, so no credential is normally needed to download it. If the repository is private or gated, copy `.env.example` to `.env` and set a Hugging Face read token in `HF_TOKEN`. The `.env` file is ignored by Git. Never commit a real token.
