# edition.json schema (v2)

```json
{
  "edition_id": "2026-W51",
  "week_label": "Week 51, 2026",
  "window_start": "2026-12-10",
  "window_end": "2026-12-17",
  "published_at": "2026-12-17",
  "title": "Edition headline for manifest",
  "teaser": "One line for manifest and email",
  "featured_article_id": "slug-without-path",
  "editorial_intro": "<p>HTML paragraphs</p>",
  "category_intros": {
    "general": "<p>HTML</p>",
    "health": "<p>HTML</p>"
  },
  "articles": [
    {
      "id": "unique-id",
      "slug": "url-slug",
      "title": "",
      "deck": "",
      "category": "general",
      "topic": "Model releases",
      "tier": "featured",
      "published_date": "2026-12-11",
      "image": {
        "url": "https://...",
        "alt": "",
        "credit": "",
        "is_illustrative": false
      },
      "sources": [
        { "name": "", "url": "https://...", "type": "journalism" }
      ],
      "body": {
        "essentials": "",
        "context": "",
        "technical": "",
        "why_it_matters": "",
        "critical_perspective": ""
      },
      "diagram": null,
      "verification_notes": null
    }
  ]
}
```

`type` on sources: `announcement` | `paper` | `journalism` | `analysis`