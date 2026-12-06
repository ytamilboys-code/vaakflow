# VaakFlow — voice-led field ledger

A working local prototype for the shortlisted Build with Gemini idea **“VaakFlow — a vernacular voice-driven multi-step agentic workflow automation platform on Gemini Enterprise”**, aligned to **PS02 Voice-Driven Agentic Workflow Automation**.

## Run locally

Open `index.html` in a modern browser, or serve this folder with:

```sh
python -m http.server 8000
```

Then open `http://localhost:8000`. The seeded examples work by typing/tapping. Microphone input depends on browser Web Speech API support, permission, network policy and Tamil (`ta-IN`) availability. Saved entries use this browser's `localStorage` only.

## What works

- Tamil and English UI and example intents.
- Browser speech recognition where available; editable transcript.
- Deterministic parser for sale amount and field-visit phrases.
- Parsed intent preview and explicit confirmation before saving.
- Local ledger view and clear-demo-data action.

## Honest scope

This prototype does **not** connect to Gemini, Gemini Enterprise, Google Cloud, a real ledger or an external workflow. Intent extraction is a small local rule-based parser; speech-to-text is supplied by the browser when supported. It does not claim agentic orchestration or production readiness. Gemini Enterprise / Vertex AI integration, authentication, authorization, audit trail, robust Tamil speech understanding, durable backend and real business-system writes remain future work pending verified access and architecture.

## Files

- `index.html`, `style.css`, `app.js`: prototype.
- `SUBMISSION.md`: concise brief and build journey.
- `DEMO_SCRIPT.md`: 90-second demo script (manual capture required).
- `artifacts/vaakflow-deck.pdf`: short project deck.

## Gemini-connected live prototype

A live Gemini API-connected variant is available at https://ytamilboys-code.github.io/vaakflow/gemini/ . It uses a reviewer-supplied Gemini API key held only in browser sessionStorage. Source: `gemini/index.html`, `gemini/app.js`, `gemini/styles.css`.

## Demo video

https://raw.githubusercontent.com/ytamilboys-code/vaakflow/master/demo.mp4

90-second narrated VaakFlow walkthrough. Local copy: `/storage/emulated/0/Download/Hack2skill_Demo.mp4`. Prototype deck: `/storage/emulated/0/Download/Hack2skill_Prototype_Deck.pdf`.
