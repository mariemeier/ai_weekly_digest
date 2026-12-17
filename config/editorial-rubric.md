# Editorial rubric

## Selection (8–15 stories per edition)

Prioritize:

- Scientific or technical novelty
- Ecosystem impact
- Relevance to research practice
- Credible primary sources (labs, journals, official blogs)

Deprioritize: minor point releases, pure marketing, duplicate angles already covered.

Merge multiple reports of the same event into **one** story with several `sources`.

Never fabricate dates, metrics, paper results, or quotes. Use `verification_notes` when uncertain.

## Article body (required keys)

Each article `body` object must include all keys (use a short honest paragraph if thin news):

| Section | Purpose |
|---------|---------|
| `essentials` | What happened, who, when, core development |
| `context` | Prior state, problem addressed, why now |
| `technical` | Methods, architecture, model behavior, or paper setup |
| `why_it_matters` | Implications, beneficiaries, applications |
| `critical_perspective` | Limits, hype vs evidence, open questions |

Content may use simple HTML: `<p>`, `<ul>`, `<li>`, `<strong>`, `<em>`, `<h3>`.

## Tiers

- `featured` — exactly one per edition (week’s lead)
- `major` — top grid on home (typically 2–4)
- `standard` — category pages and previews

## Images

- **Disabled in site layout** (text-only). Leave `image` null in JSON unless you re-enable visuals later.

## Tone

English, informed reader (technical background). No filler intros (“In the rapidly evolving world of AI…”).
Distinguish **demonstrated results**, **vendor claims**, and **speculation**.