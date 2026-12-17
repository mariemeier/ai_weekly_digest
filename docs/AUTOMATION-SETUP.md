# Cursor Automation — Weekly Digest (Monday)

Repo: **mariemeier/ai_weekly_digest** · branch **main**

## 1. Create the automation in Cursor

1. Open **Cursor → Automations** (Agents window recommended).
2. **New automation** → trigger type **Scheduled**.
3. **Cron:** `0 7 * * 1` (Monday 07:00 UTC ≈ 08:00 Paris in winter).  
   Summer (UTC+2): `0 6 * * 1` for 08:00 Paris.
4. **Repository:** `mariemeier/ai_weekly_digest`, branch `main`.
5. **Instructions:** paste the full text from [automation-prompt.txt](automation-prompt.txt).
6. **Tools / capabilities:** allow file edits, terminal (Python), web search.  
   Enable **Consensus** and **arXiv** MCP in your Cursor account (Settings → MCP) for health/research sources.
7. Save and enable the automation.

## 2. Draft summary

| Field | Value |
|--------|--------|
| Name | Weekly AI Digest |
| Schedule | Every Monday 08:00 Paris (cron above) |
| Repo | mariemeier/ai_weekly_digest @ main |
| Outcome | New `editions/YYYY-Www/`, updated `site/index.html`, git push |

## 3. Personal skill

The cloud agent should use the **weekly-ai-digest** skill from your Cursor user skills (same workflow as local chat). If the agent does not auto-load it, add to the prompt: *Follow the weekly-ai-digest skill in the user skill store.*

## 4. After each run

- Pull locally: `git pull`
- Open: `site/index.html` or path in `LATEST.txt`
- Optional ZIP: `.\.agent-scripts\zip-edition.ps1 -EditionId YYYY-Www`

## 5. Manual test (before first Monday)

Run the same instructions once in a chat on this repo, or execute:

```powershell
.\.agent-scripts\weekly-pipeline-test.ps1
```

(pipeline test only validates the **build** on existing JSON; it does not replace a full digest generation test.)

## 6. Without automation

Calendar reminder + in Cursor:

> Run weekly-ai-digest for the current ISO week, validate and build, then commit and push.