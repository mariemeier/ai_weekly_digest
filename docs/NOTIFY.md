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