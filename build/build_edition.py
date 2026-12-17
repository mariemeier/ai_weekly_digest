#!/usr/bin/env python3
"""Build static HTML for an edition from data/edition.json."""
from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path

from validate_edition import load, validate

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"


def read_template(name: str) -> str:
    return (TEMPLATES / name).read_text(encoding="utf-8")


def fill(template: str, **kwargs: str) -> str:
    out = template
    for k, v in kwargs.items():
        out = out.replace("{{" + k + "}}", v)
    return out


def fmt_date(iso: str) -> str:
    try:
        y, m, d = iso.split("-")
        months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
        return f"{int(d)} {months[int(m) - 1]} {y}"
    except (ValueError, IndexError):
        return iso


def image_block(img: dict | None, extra_class: str = "") -> str:
    """Images disabled — editorial text-only layout."""
    return ""


def card_html(art: dict, link_prefix: str, card_class: str = "") -> str:
    slug = art["slug"]
    tier = art.get("tier", "standard")
    cat = art["category"]
    cat_cls = f"badge-cat badge-cat--{cat}"
    href = f"{link_prefix}{slug}.html"
    return (
        f'<article class="article-card article-card--{cat} card--{tier} {card_class}">'
        f'<p class="meta-line"><span class="{cat_cls}">{escape(category_label(cat))}</span> · '
        f'<span class="meta-topic">{escape(art["topic"])}</span> · '
        f'{fmt_date(art["published_date"])}</p>'
        f'<h3><a href="{href}">{escape(art["title"])}</a></h3>'
        f'<p class="deck">{escape(art["deck"])}</p>'
        f'<a class="read-more" href="{href}">Read in full →</a></article>'
    )


def sources_list(art: dict) -> str:
    items = []
    for s in art.get("sources", []):
        items.append(
            f'<li><a href="{escape(s["url"])}">{escape(s.get("name") or s["url"])}</a>'
            f' <span class="source-type">({escape(s.get("type", "source"))})</span></li>'
        )
    return "<ul class=\"source-list\">" + "".join(items) + "</ul>"


def article_sections(art: dict) -> str:
    body = art.get("body", {})
    labels = [
        ("essentials", "The essentials"),
        ("context", "Context"),
        ("technical", "Technical explanation"),
        ("why_it_matters", "What to remember"),
        ("critical_perspective", "Critical perspective"),
    ]
    parts = []
    for key, label in labels:
        parts.append(
            f'<section class="article-section">'
            f"<h2>{label}</h2>"
            f'<div class="article-section-body">{body.get(key, "")}</div></section>'
        )
    if art.get("verification_notes"):
        parts.append(
            '<aside class="verification-notes"><strong>Note:</strong> '
            f'{escape(art["verification_notes"])}</aside>'
        )
    if art.get("diagram") and art["diagram"].get("svg"):
        parts.append(
            f'<figure class="figure--diagram"><div class="diagram-wrap">'
            f'{art["diagram"]["svg"]}</div>'
            f'<figcaption>{escape(art["diagram"].get("caption", ""))}</figcaption></figure>'
        )
    parts.append(
        '<section class="article-section article-section--sources">'
        "<h2>Sources</h2>"
        f"{sources_list(art)}"
        '<p class="read-original">Read the original publication for primary quotes, data, and figures.</p>'
        "</section>"
    )
    return "\n".join(parts)


def category_label(cat: str) -> str:
    return "General AI" if cat == "general" else "Health & Research"


def sort_articles(articles: list) -> list:
    tier_order = {"featured": 0, "major": 1, "standard": 2}

    def key(a: dict) -> tuple:
        d = int(a["published_date"].replace("-", ""))
        return (tier_order.get(a.get("tier"), 9), -d)

    return sorted(articles, key=key)


def sidebar_research_html(data: dict, link_prefix: str) -> str:
    """Sidebar like v1: latest health / research articles (papers and science stories)."""
    pool = [a for a in data["articles"] if a.get("category") == "health"]

    def paper_priority(a: dict) -> tuple:
        has_paper = any(s.get("type") == "paper" for s in a.get("sources", []))
        d = int(a["published_date"].replace("-", ""))
        return (0 if has_paper else 1, -d)

    pool.sort(key=paper_priority)
    items = []
    for a in pool[:8]:
        href = f"{link_prefix}{a['slug']}.html"
        src_name = a["sources"][0].get("name", "") if a.get("sources") else ""
        deck = escape(a.get("deck", ""))
        items.append(
            '<div class="paper-item">'
            f'<strong><a href="{href}">{escape(a["title"])}</a></strong>'
            f'<span class="authors">{escape(src_name)}</span>'
            f"<p>{deck}</p></div>"
        )
    if not items:
        items.append('<p class="muted">No research highlights this week.</p>')
    return '<div class="sidebar-box sidebar-box--research"><h3>Research this week</h3>' + "".join(items) + "</div>"


def nav_bar(home_href: str, archives_href: str, active: str) -> str:
    def cls(name: str) -> str:
        return ' class="nav-active"' if active == name else ""

    base = home_href.split("#")[0]
    return (
        f'<nav class="nav-bar" data-nav-bar>'
        f'<a href="{home_href}"{cls("home")}>Home</a>'
        f'<a href="{base}#general"{cls("general")}>General AI</a>'
        f'<a href="{base}#health"{cls("health")}>Health &amp; Research</a>'
        f'<span class="nav-extra">'
        f'<a href="{archives_href}"{cls("archives")}>Archives</a>'
        f"</span>"
        f'<button type="button" class="menu-toggle" data-nav-toggle aria-label="Toggle navigation">Menu</button>'
        f"</nav>"
    )


def page_shell(
    title: str,
    css_href: str,
    js_href: str,
    home_href: str,
    masthead_tag: str,
    nav: str,
    main_content: str,
) -> str:
    base = read_template("base.html")
    return fill(
        base,
        TITLE=escape(title),
        CSS_HREF=css_href,
        JS_HREF=js_href,
        HOME_HREF=home_href,
        MASTHEAD_TAG=masthead_tag,
        NAV=nav,
        MAIN=main_content,
    )


def build_edition_home(data: dict, out_dir: Path) -> None:
    articles = data["articles"]
    by_slug = {a["slug"]: a for a in articles}
    feat = by_slug[data["featured_article_id"]]

    general = sort_articles([a for a in articles if a["category"] == "general"])
    health = sort_articles([a for a in articles if a["category"] == "health"])
    general_cards = "".join(card_html(a, "articles/") for a in general)
    health_cards = "".join(card_html(a, "articles/") for a in health)

    intro_gen = data.get("category_intros", {}).get("general", "")
    intro_health = data.get("category_intros", {}).get("health", "")

    feat_cat = feat.get("category", "general")
    main = fill(
        read_template("home.html"),
        WEEK_LABEL=escape(data["week_label"]),
        WINDOW=f'{fmt_date(data["window_start"])} – {fmt_date(data["window_end"])}',
        EDITORIAL_INTRO=data["editorial_intro"],
        FEATURED_TOPIC=escape(feat["topic"]),
        FEATURED_DATE=fmt_date(feat["published_date"]),
        FEATURED_TITLE=escape(feat["title"]),
        FEATURED_DECK=escape(feat["deck"]),
        FEATURED_LINK=f'articles/{feat["slug"]}.html',
        FEATURED_CAT_CLASS=f"featured-story--{feat_cat}",
        GENERAL_INTRO=intro_gen,
        HEALTH_INTRO=intro_health,
        GENERAL_CARDS=general_cards,
        HEALTH_CARDS=health_cards,
        SIDEBAR=sidebar_research_html(data, "articles/"),
    )

    html = page_shell(
        f"AI Weekly Digest — {data['week_label']}",
        "../../site/assets/style.css",
        "../../site/assets/site.js",
        "index.html",
        escape(data["week_label"]),
        nav_bar("index.html", "../../../site/index.html#archives", "home"),
        main,
    )
    (out_dir / "index.html").write_text(html, encoding="utf-8")


def remove_legacy_category_pages(out_dir: Path) -> None:
    for name in ("general-ai", "health-research"):
        path = out_dir / name
        if path.is_dir():
            shutil.rmtree(path)


def build_articles(data: dict, out_dir: Path) -> None:
    art_dir = out_dir / "articles"
    art_dir.mkdir(parents=True, exist_ok=True)
    for art in data["articles"]:
        cat = art["category"]
        cat_label = category_label(cat)
        section = "general" if cat == "general" else "health"
        breadcrumb = (
            f'<p class="breadcrumb"><a href="../index.html">Home</a> › '
            f'<a href="../index.html#{section}">{cat_label}</a> › '
            f'<span>{escape(art["title"])}</span></p>'
        )
        main = fill(
            read_template("article.html"),
            BREADCRUMB=breadcrumb,
            TITLE=escape(art["title"]),
            DECK=escape(art["deck"]),
            CATEGORY=cat,
            CATEGORY_LABEL=escape(cat_label),
            META=f'{escape(art["topic"])} · {fmt_date(art["published_date"])}',
            SECTIONS=article_sections(art),
        )
        html = page_shell(
            art["title"],
            "../../../site/assets/style.css",
            "../../../site/assets/site.js",
            "../index.html",
            escape(data["week_label"]),
            nav_bar("../index.html", "../../../../site/index.html#archives", "article"),
            main,
        )
        (art_dir / f'{art["slug"]}.html').write_text(html, encoding="utf-8")


def list_archives(current_id: str) -> str:
    editions_dir = ROOT / "editions"
    rows = []
    for p in sorted(editions_dir.iterdir(), reverse=True):
        if not p.is_dir() or p.name == current_id:
            continue
        manifest = p / "manifest.json"
        if manifest.is_file():
            m = json.loads(manifest.read_text(encoding="utf-8"))
            label = m.get("edition_id", p.name)
            teaser = escape(m.get("teaser", ""))
            rows.append(
                f'<li><strong><a href="../editions/{p.name}/index.html">{label}</a></strong>'
                f" — {teaser}</li>"
            )
    if not rows:
        return "<p class=\"muted\">No prior editions yet.</p>"
    return '<ul class="archive-list">' + "".join(rows) + "</ul>"


def build_site_index(data: dict, edition_id: str) -> None:
    """Landing page with link into full edition layout."""
    by_slug = {a["slug"]: a for a in data["articles"]}
    feat = by_slug[data["featured_article_id"]]

    main = fill(
        read_template("site_home.html"),
        WEEK_LABEL=escape(data["week_label"]),
        EDITION_LINK=f"../editions/{edition_id}/index.html",
        WINDOW=f'{fmt_date(data["window_start"])} – {fmt_date(data["window_end"])}',
        EDITORIAL_INTRO=data["editorial_intro"],
        FEATURED_TITLE=escape(feat["title"]),
        FEATURED_DECK=escape(feat["deck"]),
        FEATURED_LINK=f"../editions/{edition_id}/articles/{feat['slug']}.html",
        ARCHIVES=list_archives(edition_id),
    )

    html = page_shell(
        "AI Weekly Digest",
        "assets/style.css",
        "assets/site.js",
        f"../editions/{edition_id}/index.html",
        "Your weekly AI magazine",
        nav_bar(f"../editions/{edition_id}/index.html", "index.html#archives", "home"),
        main,
    )
    (ROOT / "site" / "index.html").write_text(html, encoding="utf-8")


def update_manifest(data: dict, edition_id: str) -> None:
    path = edition_dir_path(edition_id) / "manifest.json"
    manifest = {}
    if path.is_file():
        manifest = json.loads(path.read_text(encoding="utf-8-sig"))
    manifest.update({
        "edition_id": edition_id,
        "title": data.get("title", data["week_label"]),
        "teaser": data.get("teaser", ""),
        "window_start": data["window_start"],
        "window_end": data["window_end"],
        "local_path": f"editions/{edition_id}/index.html",
        "story_count": len(data.get("articles", [])),
        "build_at": datetime.now(timezone.utc).isoformat(),
        "language": "en",
    })
    if "public_url" not in manifest:
        manifest["public_url"] = None
    if "zip_path" not in manifest:
        manifest["zip_path"] = None
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def edition_dir_path(edition_id: str) -> Path:
    return ROOT / "editions" / edition_id


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: build_edition.py YYYY-Www", file=sys.stderr)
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

    out_dir = edition_dir_path(edition_id)
    (out_dir / "data").mkdir(parents=True, exist_ok=True)
    build_edition_home(data, out_dir)
    build_articles(data, out_dir)
    remove_legacy_category_pages(out_dir)
    build_site_index(data, edition_id)
    update_manifest(data, edition_id)

    latest = ROOT / "LATEST.txt"
    latest.write_text(f"editions/{edition_id}/index.html\n", encoding="utf-8")
    print(f"Built {edition_id} → {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())