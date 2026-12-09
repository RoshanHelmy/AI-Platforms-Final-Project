# User interface

This is a plain HTML, CSS, and JavaScript interface for the Talk Like Elon FastAPI service. It makes direct browser requests to `POST /chat` and displays the response latency.

## Run locally

From the repository root, start the API in one terminal:

```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

In a second terminal, serve the UI:

```powershell
python -m http.server 4173 --directory ui
```

Open `http://localhost:4173`. The UI defaults to `http://localhost:8000`. Use **API connection** in the page to set and save a different API base URL. In Codespaces, make port 8000 public; when the UI is opened from another public Codespaces port, the UI detects the matching `-8000.app.github.dev` API address automatically. The API URL remains editable if the detected address needs to be changed.

## Interface behavior

- Sends one question per request, with `max_new_tokens` and `temperature` controls.
- Shows a loading state while the model generates and displays `latency_ms` with the answer.
- Gives separate guidance for unreachable APIs, validation responses (422), and server errors.
- Shows a persistent AI imitation notice so generated text is not mistaken for a real quotation.

The screenshot in `screenshots/` is a UI preview with an explicitly labeled sample answer. Replace it with a screenshot from the live Codespaces API after port 8000 is running publicly.
