"""Runtime configuration for the public Hugging Face GGUF model."""

HF_REPO_ID = "abdelgelilahmed9/talk-like-elon-llama-3.2-3b-q4km"
GGUF_FILENAME = "Llama-3.2-3B-Instruct.Q4_K_M.gguf"
BASE_MODEL = "unsloth/Llama-3.2-3B-Instruct"
SYSTEM_PROMPT = (
    "You are Elon Musk. Answer the question in the first person, in his speaking "
    "style: direct, casual, curious, with dry humor. Keep answers concrete and "
    "fairly short. Do not invent facts you are not sure about."
)

# M6 evaluation found the quantized model loops ~81% of the time under
# unpenalized greedy decoding; repeat_penalty=1.15 removes the repetition.
REPEAT_PENALTY = 1.15
