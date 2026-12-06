"""Unified Feed Renderer: builds multi-option left filter, right search box, and search-index.json."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from typing import Iterable

from ..domain.models import FeedNode
from .math_markdown import format_inline_tex_and_amp

KIND_LABELS: dict[str, tuple[str, str, str]] = {
    "note": ("Research note", "pink", "Research Notes"),
    "expository-note": ("Expository note", "blue", "Expository Notes"),
    "thesis-chapter": ("Expository note", "blue", "Expository Notes"),
    "reading": ("Reading", "blue", "Readings"),
    "series": ("Reading", "blue", "Readings"),
    "project": ("Project", "blue", "Projects"),
    "video": ("Video", "pink", "Videos"),
    "daily-log": ("Research log", "pink", "Research Log"),
}

DOMAIN_LABELS: dict[str, str] = {
    "qsl": "QSL",
    "qmb": "QMB",
    "qft": "QFT",
    "abstract-gov": "Abstract Gov",
    "general": "Research",
}


def render_feed_search_index(feed_nodes: Iterable[FeedNode]) -> str:
    """Emits a compact JSON index (metadata + keywords + tags + summary) without full body bloat."""
    items = []
    for n in feed_nodes:
        href = n.target_href or f"feed/{n.node_id}.html"
        items.append(
            {
                "id": n.node_id,
                "title": n.title,
                "subtitle": n.subtitle,
                "date": n.date,
                "event_date": n.event_date,
                "publish_after": n.publish_after,
                "domain": n.domain,
                "thread_id": n.thread_id,
                "kind": n.kind,
                "tags": list(n.tags),
                "keywords": list(n.keywords),
                "summary": n.summary,
                "href": href,
            }
        )
    return json.dumps(items, ensure_ascii=False, indent=2)


def render_feed_controls_and_cards(
    feed_nodes: Iterable[FeedNode],
    template_path: Path,
    root_rel_prefix: str = "../",
) -> str:
    nodes = tuple(feed_nodes)
    present_kinds: list[str] = []
    for n in nodes:
        if n.kind not in present_kinds:
            present_kinds.append(n.kind)

    filter_btns = [
        '<button type="button" class="feed-filter-btn active" data-filter="all" aria-pressed="true" onclick="setFeedCategory(\'all\')">All posts</button>'
    ]
    for k in present_kinds:
        _, _, plural_label = KIND_LABELS.get(k, (k.title(), "blue", k.title() + "s"))
        filter_btns.append(
            f'<button type="button" class="feed-filter-btn" data-filter="{html.escape(k)}" aria-pressed="false" onclick="setFeedCategory(\'{html.escape(k)}\')">{html.escape(plural_label)}</button>'
        )

    if not nodes:
        return '<p class="feed-empty-notice">No notes published yet.</p>'

    cards: list[str] = []
    for n in nodes:
        kind_label, _, _ = KIND_LABELS.get(n.kind, (n.kind.title(), "blue", n.kind.title() + "s"))
        href = n.target_href or f"feed/{n.node_id}.html"
        raw_corpus = f"{n.title} {n.subtitle} {n.summary} {' '.join(n.tags)} {' '.join(n.keywords)} {n.kind} {n.domain} {n.thread_id}"
        search_corpus = re.sub(r"\s+", " ", raw_corpus).strip().lower()
        meta_parts = [html.escape(kind_label)]
        if n.domain:
            meta_parts.append(html.escape(DOMAIN_LABELS.get(n.domain, n.domain.upper())))
        if n.event_date and n.embargo_days > 0 and n.publish_after:
            meta_parts.append(f"Written {html.escape(n.event_date)} · Released {html.escape(n.publish_after)}")
        else:
            meta_parts.append(html.escape(n.event_date or n.date))
        if n.from_private_vault:
            meta_parts.append(
                f'<span class="vault-embargo-badge" style="color:#9a5800;font-weight:600;">[EMBARGOED UNTIL {html.escape(n.publish_after or "TBD")} — PRIVATE VAULT]</span>'
            )
        # Daily logs read as short posts in the feed; the title opens the full entry.
        summary_html = (
            f'<p class="daily-log-summary">{format_inline_tex_and_amp(html.escape(n.summary))}</p>'
            if n.kind == "daily-log" and n.summary.strip()
            else ""
        )
        cards.append(
            f"""<article class="feed-card" data-kind="{html.escape(n.kind)}" data-domain="{html.escape(n.domain)}" data-search="{html.escape(search_corpus)}">
  <h2 class="feed-card-title"><a href="{html.escape(href)}">{format_inline_tex_and_amp(html.escape(n.title))}</a></h2>
  <div class="feed-card-meta">{" · ".join(meta_parts)}</div>
  {summary_html}
</article>"""
        )

    tmpl = template_path.read_text(encoding="utf-8")
    return (
        tmpl.replace("{{FILTER_BUTTONS}}", "\n      ".join(filter_btns))
        .replace("{{TOTAL_COUNT}}", str(len(nodes)))
        .replace("{{SEARCH_INDEX_URL}}", "search-index.json")
        .replace("{{FEED_CARDS}}", "\n".join(cards))
        .replace("{{FEED_JS_URL}}", f"{root_rel_prefix}assets/js/feed_filter.js")
    )
