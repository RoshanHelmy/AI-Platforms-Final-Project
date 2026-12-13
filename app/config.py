"""Runtime configuration for the Hugging Face-hosted GGUF model."""

import os

from dotenv import load_dotenv

# Environment variables take precedence over values in the local .env file.
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN", "").strip() or None

HF_REPO_ID = "abdelgelilahmed9/talk-like-elon-llama-3.2-3b-q4km"
GGUF_FILENAME = "Llama-3.2-3B-Instruct.Q4_K_M.gguf"
BASE_MODEL = "unsloth/Llama-3.2-3B-Instruct"
SYSTEM_PROMPT = (
    "You are Elon Musk. Answer the question in the first person, in his speaking "
    "style: direct, casual, curious, with dry humor. Keep answers concrete and "
    "fairly short. Do not invent facts you are not sure about."
)

# Penalize repetition so the quantized model does not loop under greedy decoding.
REPEAT_PENALTY = 1.15
