# AI Weekly Digest

A personal **weekly AI magazine** in static HTML: curated stories with in-depth editorial summaries, split into **General AI** and **Health & Research**.

## Read locally

- **Latest:** open [`site/index.html`](site/index.html)
- **This week’s magazine:** [`editions/2026-W51/index.html`](editions/2026-W51/index.html) (see [`LATEST.txt`](LATEST.txt))

Optional local server:

```powershell
Set-Location site
python -m http.server 8080
```

## Generate a new week

1. In Cursor, run the **`weekly-ai-digest`** skill (user Agent Store).
2. Or maintain JSON yourself, then build:

```powershell
python build/validate_edition.py 2026-W52
python build/build_edition.py 2026-W52
```

## Architecture (v2)

| Layer | Path |
|-------|------|
| Content | `editions/YYYY-Www/data/edition.json` |
| Templates | `templates/` |
| Build | `build/validate_edition.py`, `build/build_edition.py` |
| Assets | `site/assets/style.css`, `site.js` |

Each edition includes:

- **Home** — featured story, highlights, category previews  
- **General AI** / **Health & Research** — full lists by topic  
- **Article pages** — six editorial sections + sources  

Config: [`config/editorial-brief.md`](config/editorial-brief.md), [`config/editorial-rubric.md`](config/editorial-rubric.md).

## ZIP (email attachment)

```powershell
.\.agent-scripts\zip-edition.ps1 -EditionId 2026-W51
```

## Automate every Monday

1. Git remote is configured (`origin` → GitHub).
2. Follow [`docs/AUTOMATION-SETUP.md`](docs/AUTOMATION-SETUP.md) to create a **Cursor Scheduled Automation**.
3. Test build: `.\.agent-scripts\weekly-pipeline-test.ps1`

## More

- Publishing: [`docs/PUBLISHING.md`](docs/PUBLISHING.md)  
- Automation: [`docs/AUTOMATION.md`](docs/AUTOMATION.md)  
- Notifications: [`docs/NOTIFY.md`](docs/NOTIFY.md)