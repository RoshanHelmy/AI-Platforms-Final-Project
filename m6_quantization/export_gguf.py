"""Export the selected LoRA adapter to a Q4_K_M GGUF with Unsloth.

Run this in a CUDA/Colab environment with Unsloth installed and access to the
base model. Keep the generated GGUF outside the GitHub repository.
"""

from pathlib import Path

from unsloth import FastLanguageModel
from unsloth.chat_templates import get_chat_template


BASE_MODEL = "unsloth/Llama-3.2-3B-Instruct"
ADAPTER_DIR = Path("/content/A_r16_lr2e-4_ep3_adapter")
OUTPUT_DIR = Path("/content/talk-like-elon-q4km")
MAX_SEQ_LENGTH = 1024

if not (ADAPTER_DIR / "adapter_config.json").is_file():
    raise FileNotFoundError(
        f"Adapter not found at {ADAPTER_DIR}. Upload/copy the adapter folder there first."
    )

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=str(ADAPTER_DIR),
    max_seq_length=MAX_SEQ_LENGTH,
    load_in_4bit=True,
)
tokenizer = get_chat_template(tokenizer, chat_template="llama-3.1")

model.save_pretrained_gguf(
    str(OUTPUT_DIR),
    tokenizer,
    quantization_method="q4_k_m",
)

gguf_files = sorted(OUTPUT_DIR.glob("*.gguf"))
if not gguf_files:
    raise RuntimeError(f"Unsloth completed without producing a GGUF in {OUTPUT_DIR}")
for path in gguf_files:
    print(f"GGUF: {path} ({path.stat().st_size:,} bytes)")
