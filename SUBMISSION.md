# Build with Gemini — submission copy

## Prototype brief

VaakFlow explores a Tamil/English voice workflow for micro-business field teams. A user speaks or types a sale or field visit, checks the interpreted action and confirms it before the browser saves a local ledger entry. The prototype demonstrates the voice-to-review-to-confirm interaction, a deterministic intent parser, and a small local record view. Speech recognition is browser-provided where supported; saved data remains in local browser storage. Gemini Enterprise, Gemini, Google Cloud, and external business systems are not connected in this build. This is a locally verifiable workflow prototype, not a production agent.

## Build journey

We kept the shortlisted VaakFlow idea and scoped PS02 around two concrete field actions: recording a sale and noting a visit. We built a bilingual interface, added browser speech input with editable transcription, and implemented a transparent local parser. Each result is shown as a draft; no record is saved until the user confirms. We verified the app locally and documented browser speech support as an environment-dependent capability. We could not verify Google Cloud free-credit access or Gemini Enterprise credentials in the available workspace, so no Gemini integration is claimed. Next steps are to obtain verified no-cost project access, replace the local parser with a Gemini Enterprise workflow under explicit data and confirmation controls, add an authenticated backend and audit history, and test with Tamil-speaking field users.

## Prototype scope / limitations

The demo's parser is deterministic and intentionally narrow. “Agentic” describes the shortlisted target idea, not a capability delivered by this prototype. Current records are local to one browser; date/contact extraction is minimal; no sync, account isolation, business-system integration or production security exists. Browser speech recognition availability and language quality vary by browser/device.
