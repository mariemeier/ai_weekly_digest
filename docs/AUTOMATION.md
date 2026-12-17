# Cursor Automation (weekly)

**Step-by-step setup:** [AUTOMATION-SETUP.md](AUTOMATION-SETUP.md)  
**Prompt to paste:** [automation-prompt.txt](automation-prompt.txt)

## Schedule

- **Cron:** `0 7 * * 1` (Monday 07:00 UTC ≈ 08:00 Paris winter)

## Repo

- `mariemeier/ai_weekly_digest` on branch `main`

## Local scripts

| Script | Use |
|--------|-----|
| `.agent-scripts/weekly-pipeline-test.ps1` | Smoke-test validate + build |
| `.agent-scripts/weekly-build.ps1` | Build current ISO week if JSON exists |
| `.agent-scripts/zip-edition.ps1` | Offline ZIP after generation |

## Semi-manual fallback

Calendar reminder + chat: *Run weekly-ai-digest for current ISO week, validate, build, commit, push.*