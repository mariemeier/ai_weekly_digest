#!/usr/bin/env python3
"""Validate editions/YYYY-Www/data/edition.json before HTML build."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
BODY_KEYS = (
    "essentials",
    "context",
    "technical",
    "why_it_matters",
    "critical_perspective",
)
REQUIRED_ARTICLE = (
    "id",
    "slug",
    "title",
    "deck",
    "category",
    "topic",
    "tier",
    "published_date",
    "sources",
    "body",
)


def edition_dir(edition_id: str) -> Path:
    return ROOT / "editions" / edition_id


def load(edition_id: str) -> dict:
    path = edition_dir(edition_id) / "data" / "edition.json"
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}")
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def validate(data: dict, edition_id: str) -> list[str]:
    errors: list[str] = []
    warnings: list[str] = []

    if data.get("edition_id") != edition_id:
        errors.append(f"edition_id must be {edition_id!r}")

    for key in ("week_label", "window_start", "window_end", "published_at", "editorial_intro", "featured_article_id"):
        if not data.get(key):
            errors.append(f"Missing edition field: {key}")

    articles = data.get("articles")
    if not isinstance(articles, list) or not articles:
        errors.append("articles must be a non-empty list")
        return errors + warnings

    n = len(articles)
    if n < 8 or n > 15:
        warnings.append(f"Article count {n} outside recommended 8–15")

    slugs: set[str] = set()
    featured = 0
    feat_id = data.get("featured_article_id")

    for i, art in enumerate(articles):
        prefix = f"articles[{i}]"
        for key in REQUIRED_ARTICLE:
            if key not in art:
                errors.append(f"{prefix}: missing {key}")

        slug = art.get("slug", "")
        if not SLUG_RE.match(slug):
            errors.append(f"{prefix}: invalid slug {slug!r}")
        if slug in slugs:
            errors.append(f"{prefix}: duplicate slug {slug}")
        slugs.add(slug)

        if art.get("category") not in ("general", "health"):
            errors.append(f"{prefix}: category must be general|health")

        if art.get("tier") not in ("featured", "major", "standard"):
            errors.append(f"{prefix}: invalid tier")

        if art.get("tier") == "featured":
            featured += 1

        pd = art.get("published_date", "")
        if not DATE_RE.match(pd):
            errors.append(f"{prefix}: published_date must be YYYY-MM-DD")

        sources = art.get("sources")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{prefix}: at least one source required")
        else:
            for j, src in enumerate(sources):
                if not src.get("url", "").startswith("http"):
                    errors.append(f"{prefix}.sources[{j}]: url required")

        body = art.get("body") or {}
        for bk in BODY_KEYS:
            if not str(body.get(bk, "")).strip():
                errors.append(f"{prefix}.body: missing or empty {bk}")

    if featured != 1:
        errors.append(f"Exactly one featured article required, found {featured}")

    if feat_id and feat_id not in slugs:
        errors.append(f"featured_article_id {feat_id!r} not found among slugs")

    feat_article = next((a for a in articles if a.get("slug") == feat_id), None)
    if feat_article and feat_article.get("tier") != "featured":
        errors.append("featured_article_id must point to tier=featured article")

    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_edition.py YYYY-Www", file=sys.stderr)
        return 2
    edition_id = sys.argv[1]
    try:
        data = load(edition_id)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        return 1
    errors = validate(data, edition_id)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"OK: {edition_id} ({len(data.get('articles', []))} articles)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())