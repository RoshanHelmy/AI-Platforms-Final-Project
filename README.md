# Talk Like Elon

Fine-tune, quantize and deploy a small LLM that answers questions in the style of Elon Musk.

**AI Platforms, Fall 2026 · Faculty of Computers and Data Science, Alexandria University**
Professor: Dr. Yasser Foad · TA: Ahmed Yousri · Team ID: `T__` *(fill in)*

> **Notice:** this model is an AI imitation of a public speaking style. It is **not** Elon Musk, it can be wrong, and it can invent things he never said.

## What this project does

1. **Data:** build a question and answer dataset from interview transcripts (`data/elon_qa.json`).
2. **Fine-tuning:** LoRA fine-tune `unsloth/Llama-3.2-3B-Instruct` with Unsloth on a free Colab/Kaggle GPU (`notebook.ipynb`).
3. **Evaluation:** compare base vs fine-tuned, and before vs after quantization, on held-out questions.
4. **Quantization:** export to GGUF `Q4_K_M` and publish it on a public Hugging Face repo.
5. **Serving:** a FastAPI service on CPU that downloads the model from Hugging Face, run in GitHub Codespaces.
6. **UI:** a simple web interface in `ui/` that calls the API.

## Repository structure (required by the course)

```
AI-Platforms-Final-Project/
├── notebook.ipynb          # all training work, submitted with outputs
├── report.pdf              # final report
├── requirements.txt        # packages needed to run the service
├── data/
│   └── elon_qa.json        # question/answer dataset with a train/test split
├── app/
│   ├── main.py             # FastAPI service
│   └── config.py           # HF_REPO_ID, GGUF_FILENAME, SYSTEM_PROMPT
├── ui/                     # web interface (run notes at the top of the code)
└── .devcontainer/
    └── devcontainer.json   # Codespaces setup
```

The model file, virtual environments and `__pycache__` must **never** be committed.

## Current status

| Part | Owner | Status |
|---|---|---|
| Data collection and dataset (`data/elon_qa.json`, 290 pairs: 253 train / 37 held-out test) | M2, M3 | Done, in repo |
| Fine-tuning (LoRA adapters trained in `notebook.ipynb`) | M4 | First adapters trained |
| Evaluation | M5 | In progress |
| GGUF export and Hugging Face upload | M6 | To do |
| API and Codespaces setup | M7 | To do |
| User interface | M8 | To do |
| Report and final check | M1 | To do |

*Update this table as work lands.*

## Team

| Role | Member | Main deliverable |
|---|---|---|
| M1 Lead and integration | *Roshan* | Repository, final check, submission |
| M2 Data collection | *Roshan* | Raw transcripts |
| M3 Dataset building | *Roshan* | `data/elon_qa.json` and the split |
| M4 Fine-tuning | *Habiba & Yomna* | `notebook.ipynb` and the LoRA adapter |
| M5 Evaluation | *Hossam* | Test questions, scoring, comparisons |
| M6 Quantization and Hugging Face | *name* | Public Q4_K_M GGUF model |
| M7 API and Codespaces | *name* | `app/`, `requirements.txt`, `devcontainer.json` |
| M8 User interface | *name* | `ui/` and screenshots |

## Run the service

Opening the repo in GitHub Codespaces installs everything through `.devcontainer/devcontainer.json`. Then, from the repository root:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Interactive docs are at `/docs`. Make port 8000 **public** when the UI calls the API.

### API contract

`GET /health` returns:

```json
{
  "status": "ok",
  "model": "<hf_username>/<repo_name>",
  "base_model": "unsloth/Llama-3.2-3B-Instruct",
  "quantization": "Q4_K_M"
}
```

`POST /chat` takes:

```json
{ "question": "What do you think about Mars?", "max_new_tokens": 128, "temperature": 0.0, "seed": 42 }
```

and returns `{ "answer": "...", "latency_ms": 4200 }`.

| Field | Required | Rule |
|---|---|---|
| `question` | yes | text, not empty, up to 2000 characters |
| `max_new_tokens` | no | integer 1 to 512, default 256 |
| `temperature` | no | number 0 to 1.5, default 0.7 |
| `seed` | no | integer |

Invalid requests return `422`. Every question is answered on its own, with no conversation history.

## Links

- Hugging Face model: *add link when M6 uploads it*
- Report: `report.pdf`

## Team rules

-
- Use **one** system prompt everywhere (training, evaluation, `app/config.py`). Do not change it without telling M4, M5 and M7.
- Never commit model files or access tokens.
- Keep the GitHub repo and the Hugging Face model **public** until grading ends.
- Only the last commit before the deadline is graded. **Deadline: Tuesday, December 15, 2026.** One member submits the Team ID and repo link.