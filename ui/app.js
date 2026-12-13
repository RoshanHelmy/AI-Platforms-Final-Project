"use strict";

/*
 * Run from the repository root: python -m http.server 4173 --directory ui
 * Start the FastAPI API on public port 8000. This is a no-build static UI.
 zoz*/

const API_URL_KEY = "talk-like-elon-api-base-url";
const DEFAULT_API_BASE_URL = detectDefaultApiBaseUrl();

const form = document.querySelector("#chat-form");
const questionInput = document.querySelector("#question");
const maxTokensInput = document.querySelector("#max-new-tokens");
const temperatureInput = document.querySelector("#temperature");
const tokenValue = document.querySelector("#token-value");
const temperatureValue = document.querySelector("#temperature-value");
const charCount = document.querySelector("#char-count");
const apiInput = document.querySelector("#api-url");
const apiSummary = document.querySelector("#api-summary");
const saveApiButton = document.querySelector("#save-api-url");
const submitButton = document.querySelector("#submit-button");
const buttonCopy = submitButton.querySelector(".button-copy");
const formStatus = document.querySelector("#form-status");
const connectionLabel = document.querySelector("#connection-label");
const statusPill = document.querySelector(".status-pill");
const workspace = document.querySelector(".workspace");
const answerPanel = document.querySelector("#answer-panel");
const answerText = document.querySelector("#answer-text");
const latencyValue = document.querySelector("#latency-value");
const latencyDisplay = document.querySelector(".latency");
const responseBadge = document.querySelector("#response-badge");
const responseNote = document.querySelector("#response-note");

function detectDefaultApiBaseUrl() {
  const host = window.location.hostname;
  const codespacesHost = host.match(/^(.*)-\d+\.app\.github\.dev$/);
  if (codespacesHost) return `https://${codespacesHost[1]}-8000.app.github.dev`;
  return "http://localhost:8000";
}

function cleanBaseUrl(value) {
  return value.trim().replace(/\/+$/, "");
}

function getApiBaseUrl() {
  const savedUrl = window.localStorage.getItem(API_URL_KEY);
  return cleanBaseUrl(savedUrl || DEFAULT_API_BASE_URL);
}

function updateApiSummary() {
  const url = getApiBaseUrl();
  apiInput.value = url;
  apiSummary.textContent = url.replace(/^https?:\/\//, "");
}

function setBusy(isBusy) {
  submitButton.disabled = isBusy;
  buttonCopy.textContent = isBusy ? "Thinking through it…" : "Generate answer";
  connectionLabel.textContent = isBusy ? "GENERATING" : "READY";
  statusPill.classList.toggle("is-busy", isBusy);
  form.setAttribute("aria-busy", String(isBusy));
}

function showError(message) {
  formStatus.textContent = message;
  answerPanel.hidden = true;
  workspace.classList.remove("has-answer");
}

function explainApiError(response, body) {
  if (response.status === 422) {
    const detail = Array.isArray(body?.detail) ? body.detail : [];
    const fields = detail
      .map((item) => Array.isArray(item.loc) ? item.loc[item.loc.length - 1] : null)
      .filter(Boolean);
    const names = [...new Set(fields)].join(", ");
    return names
      ? `The API rejected ${names}. Check the question and generation settings, then try again.`
      : "The API rejected this request (422). Check the question and generation settings, then try again.";
  }
  if (response.status >= 500) {
    return `The model service returned an error (${response.status}). It may still be starting; try again shortly.`;
  }
  return `The API returned an unexpected response (${response.status}). Check the API URL and try again.`;
}

function renderAnswer(answer, latencyMs) {
  answerText.textContent = answer;
  const hasLatency = latencyMs !== null && latencyMs !== undefined && Number.isFinite(Number(latencyMs));
  latencyValue.textContent = hasLatency ? String(Math.round(Number(latencyMs))) : "—";
  latencyDisplay.hidden = !hasLatency;
  answerPanel.hidden = false;
  workspace.classList.add("has-answer");
}

questionInput.addEventListener("input", () => {
  charCount.textContent = `${questionInput.value.length} / 2000`;
});

maxTokensInput.addEventListener("input", () => {
  tokenValue.value = maxTokensInput.value;
});

temperatureInput.addEventListener("input", () => {
  temperatureValue.value = Number(temperatureInput.value).toFixed(1);
});

saveApiButton.addEventListener("click", () => {
  const value = cleanBaseUrl(apiInput.value);
  try {
    const parsed = new URL(value);
    if (!new Set(["http:", "https:"]).has(parsed.protocol)) throw new Error("Unsupported protocol");
    window.localStorage.setItem(API_URL_KEY, value);
    updateApiSummary();
    formStatus.textContent = "API URL saved in this browser.";
  } catch {
    formStatus.textContent = "Enter a valid API base URL beginning with http:// or https://.";
    apiInput.focus();
  }
});

document.querySelectorAll(".idea-card").forEach((button) => {
  button.addEventListener("click", () => {
    questionInput.value = button.dataset.question;
    questionInput.dispatchEvent(new Event("input"));
    questionInput.focus();
  });
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  formStatus.textContent = "";
  answerPanel.hidden = true;

  const question = questionInput.value.trim();
  if (!question) {
    showError("Add a question before generating an answer.");
    questionInput.focus();
    return;
  }
  if (question.length > 2000) {
    showError("Keep the question to 2,000 characters or fewer.");
    questionInput.focus();
    return;
  }

  const apiBaseUrl = getApiBaseUrl();
  if (!apiBaseUrl) {
    showError("Set the API base URL in API connection settings.");
    return;
  }

  setBusy(true);
  try {
    const response = await fetch(`${apiBaseUrl}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        question,
        max_new_tokens: Number(maxTokensInput.value),
        temperature: Number(temperatureInput.value),
      }),
    });

    let body;
    try {
      body = await response.json();
    } catch {
      body = null;
    }

    if (!response.ok) {
      showError(explainApiError(response, body));
      return;
    }
    if (typeof body?.answer !== "string" || !body.answer.trim()) {
      showError("The API responded without an answer. Try again in a moment.");
      return;
    }

    renderAnswer(body.answer.trim(), body.latency_ms);
  } catch (error) {
    if (error instanceof TypeError) {
      showError("Could not reach the API. Check that port 8000 is running, public, and entered correctly in API connection settings.");
    } else {
      showError("Something interrupted the request. Check the API connection and try again.");
    }
  } finally {
    setBusy(false);
  }
});

updateApiSummary();

// `?preview=1` renders a clearly labeled layout sample without claiming a model ran.
if (new URLSearchParams(window.location.search).get("preview") === "1") {
  const previewQuestion = "What is the biggest bottleneck to getting humans to Mars?";
  questionInput.value = previewQuestion;
  charCount.textContent = `${previewQuestion.length} / 2000`;
  renderAnswer(
    "The challenge is making the whole journey reliable: launch, life support, landing, and then getting people safely home. Reusable rockets can lower the cost of the trip, but a sustainable Mars mission also needs dependable power and a lot of careful engineering. This is a sample response for the interface preview, not a statement by Elon Musk.",
    null,
  );
  connectionLabel.textContent = "PREVIEW";
  statusPill.classList.add("is-preview");
  responseBadge.lastChild.textContent = " SAMPLE PREVIEW · NOT MODEL OUTPUT";
  responseNote.textContent = "Example answer for layout review only.";
  formStatus.textContent = "Preview mode: this sample answer was not generated by the model.";
}
