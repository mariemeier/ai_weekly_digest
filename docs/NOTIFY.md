# Notifications (phase 2)

Generation stays the same; **notify** is an extra step after `manifest.json` exists.

## Why not `file://` in email?

Mail clients block local paths. Use either:

1. **`manifest.json` → `public_url`** after static hosting (see PUBLISHING.md), or  
2. **`zip_path`** from `.agent-scripts/zip-edition.ps1` as an attachment.

## Email (outline)

- Teaser: use `manifest.json` `teaser` + `title`.
- Link: `public_url` if set; else “Open the attached ZIP.”
- Implement with your org’s approved channel (Outlook rule, Microsoft Graph, SMTP with app password in OS credential store—**never commit secrets**).

## Slack

- Cursor Automation: add a Slack message action after generation when the repo runs in cloud.
- Message body: `title`, `teaser`, `public_url`.

## manifest.json fields for notifiers

| Field | Use |
|-------|-----|
| `title` | Subject line / Slack heading |
| `teaser` | Body preview |
| `public_url` | Clickable link (null until hosted) |
| `zip_path` | Relative path to edition ZIP |

Script `zip-edition.ps1` updates `zip_path` automatically.

## Default after weekly automation (no extra setup)

1. **Git pull** on your machine → open path in `LATEST.txt` or `site/index.html`.
2. **Automation chat reply** — include edition id and featured title in the prompt (see `automation-prompt.txt`).

## Optional: GitHub Pages

Push `site/` + `editions/` to `main`; enable Pages on the repo root. Set `public_url` in `manifest.json` after deploy — then email/Slack can link to `https://<user>.github.io/ai_weekly_digest/site/index.html`. See [PUBLISHING.md](PUBLISHING.md).

## Optional: Slack

Add a Slack message action to the Cursor Automation after the agent completes (teaser from `manifest.json` + link to repo or Pages).