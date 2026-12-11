"""FastAPI service for the project's CPU-hosted GGUF model."""

from contextlib import asynccontextmanager
from threading import Lock
from time import perf_counter
from typing import Annotated

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field

from app.config import (
    BASE_MODEL,
    GGUF_FILENAME,
    HF_REPO_ID,
    REPEAT_PENALTY,
    SYSTEM_PROMPT,
)


class ChatRequest(BaseModel):
    """A single independent question for the model."""

    model_config = ConfigDict(str_strip_whitespace=True)

    question: Annotated[str, Field(min_length=1, max_length=2000)]
    max_new_tokens: Annotated[int, Field(ge=1, le=512)] = 256
    temperature: Annotated[float, Field(ge=0, le=1.5)] = 0.7
    seed: int | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Download and load the quantized model once when the service starts."""
    from huggingface_hub import hf_hub_download
    from llama_cpp import Llama

    model_path = hf_hub_download(repo_id=HF_REPO_ID, filename=GGUF_FILENAME)
    app.state.model = Llama(
        model_path=model_path,
        n_ctx=2048,
        n_gpu_layers=0,
        n_threads=-1,
        n_threads_batch=-1,
        verbose=False,
    )
    app.state.model_lock = Lock()
    yield
    del app.state.model


app = FastAPI(
    title="Talk Like Elon API",
    description="CPU inference for the project's quantized GGUF model.",
    version="1.0.0",
    lifespan=lifespan,
)

# The browser UI may be hosted separately (for example, by Codespaces or GitHub Pages).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "model": HF_REPO_ID,
        "base_model": BASE_MODEL,
        "quantization": "Q4_K_M",
    }


@app.post("/chat")
def chat(payload: ChatRequest, request: Request) -> dict[str, str | int]:
    """Generate an answer using only this request's question."""
    model = getattr(request.app.state, "model", None)
    if model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")

    started = perf_counter()
    sampling: dict[str, int] = {}
    if payload.seed is not None:
        sampling["seed"] = payload.seed

    with request.app.state.model_lock:
        result = model.create_chat_completion(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": payload.question},
            ],
            max_tokens=payload.max_new_tokens,
            temperature=payload.temperature,
            repeat_penalty=REPEAT_PENALTY,
            **sampling,
        )
    latency_ms = round((perf_counter() - started) * 1000)
    answer = result["choices"][0]["message"].get("content") or ""
    return {"answer": answer, "latency_ms": latency_ms}
