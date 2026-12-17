# Cursor Automation (weekly)

Run after the project is **git-tracked**.

## Schedule

- **Cron:** `0 7 * * 1` (Monday 07:00 UTC)
- **Prompt:**

```text
In ai-weekly-digest, run weekly-ai-digest for the current ISO week:
write editions/YYYY-Www/data/edition.json (8–15 stories, full editorial bodies),
then python build/validate_edition.py YYYY-Www and python build/build_edition.py YYYY-Www.
```

## Tools

Web search, Consensus MCP, arXiv MCP, file edits in the repo.

## Finish in editor

Git remote/branch, authenticated MCPs, optional Slack notify (see NOTIFY.md).