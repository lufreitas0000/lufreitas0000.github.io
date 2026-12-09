"""Unified Feed Renderer: builds multi-option left filter, right search box, and search-index.json."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from typing import Iterable

from ..domain.models import FeedNode
from .math_markdown import format_escaped_tex, format_inline_tex_and_amp

_H2_ANCHOR_RE = re.compile(r"^##\s+(.+?)\s*\{#([A-Za-z0-9_-]+)\}\s*$", flags=re.MULTILINE)
_LEADING_NUM_RE = re.compile(r"^\d+\.\s+")

_EVIDENCE_LABELS: dict[str, str] = {
    "verified-note": "Verified note",
    "expository-synthesis": "Expository synthesis",
    "exploratory-draft": "Exploratory draft",
    "obstructed-or-refuted": "Obstructed / refuted",
}

KIND_LABELS: dict[str, tuple[str, str, str]] = {
    "note": ("Research note", "pink", "Research Notes"),
    "expository-note": ("Expository note", "blue", "Expository Notes"),
    "concept": ("Concept", "blue", "Concepts"),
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


def resolve_feed_accent(node: FeedNode) -> str:
    """Map Feed posts onto the unified 4-hue many-to-one site palette by scientific topic."""
    hay = " ".join(
        [
            node.node_id,
            node.domain,
            node.thread_id,
            node.series,
            *node.tags,
            *node.keywords,
        ]
    ).lower()
    if any(tok in hay for tok in ("ksl-sc", "quadrupolar", "superconduct", "bilayer", "lateral-junction", "hybrid")):
        return "ochre"
    if any(tok in hay for tok in ("microscopic", "superexchange", "kanamori", "kondo", "impurit", "abstract-gov", "governance", "epistemolog")):
        return "rose"
    if node.domain in {"qmb", "qft"} or node.kind == "concept" or any(
        tok in hay for tok in ("foundation", "representation", "parton", "gaussian", "lean", "bosoniz", "luttinger-ward")
    ):
        return "sage"
    if any(tok in hay for tok in ("pure-kitaev", "walk-geometry", "kitaev-numerics", "2dcs", "coherent-spectroscopy")):
        return "sky"
    if node.domain == "qsl" or any(tok in hay for tok in ("kitaev", "scmft", "majorana", "vison")):
        return "indigo"
    if node.kind == "daily-log":
        return "ochre"
    return "indigo"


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
                f'<span class="vault-embargo-badge">[EMBARGOED UNTIL {html.escape(n.publish_after or "TBD")} — PRIVATE VAULT]</span>'
            )
        # Daily logs read as short posts in the feed; the title opens the full entry.
        summary_html = (
            f'<p class="daily-log-summary">{format_inline_tex_and_amp(html.escape(n.summary))}</p>'
            if n.kind == "daily-log" and n.summary.strip()
            else ""
        )
        accent_tok = resolve_feed_accent(n)
        cards.append(
            f"""<article class="feed-card accent-{html.escape(accent_tok)}" data-kind="{html.escape(n.kind)}" data-domain="{html.escape(n.domain)}" data-accent="{html.escape(accent_tok)}" data-search="{html.escape(search_corpus)}">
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


def render_feed_post_lead_html(node: FeedNode) -> str:
    """Render harmonized lead strip, conventions drawer, and anchored TOC for a Feed post."""
    kind_label, _, _ = KIND_LABELS.get(node.kind, (node.kind.title(), "blue", node.kind.title() + "s"))
    accent_cls = f"accent-{resolve_feed_accent(node)}"
    if node.from_private_vault:
        accent_cls = "accent-rose"

    eyebrow_bits: list[str] = [html.escape(kind_label)]
    if node.domain:
        d_label = DOMAIN_LABELS.get(node.domain, node.domain.upper())
        eyebrow_bits.append(html.escape(d_label))
    if node.evidence_status:
        ev_label = _EVIDENCE_LABELS.get(node.evidence_status, node.evidence_status)
        eyebrow_bits.append(html.escape(ev_label))
    if node.series:
        eyebrow_bits.append(html.escape(node.series))
    if not node.visible:
        eyebrow_bits.append('<span class="seminar-draft-note">Staged draft</span>')

    subtitle_html = (
        f'<p class="feed-subtitle">{format_inline_tex_and_amp(html.escape(node.subtitle))}</p>'
        if node.subtitle
        else ""
    )

    meta_bits: list[str] = []
    if node.event_date and node.embargo_days > 0 and node.publish_after:
        meta_bits.append(
            f"<strong>Written:</strong> {html.escape(node.event_date)} · "
            f"<strong>Released:</strong> {html.escape(node.publish_after)} "
            f"(after {node.embargo_days}-day research embargo)"
        )
    elif node.event_date or node.date:
        meta_bits.append(f"<strong>Published:</strong> {html.escape(node.event_date or node.date)}")
    if node.revised_at and node.revised_at != (node.event_date or node.date):
        meta_bits.append(f"<strong>Revised:</strong> {html.escape(node.revised_at)}")

    action_links = [
        f'<a class="seminar-action-link" href="{html.escape(url)}">{html.escape(label)}</a>'
        for label, url in node.source_links
    ]
    actions_html = (
        '<div class="seminar-action-row">' + " · ".join(action_links) + "</div>"
        if action_links
        else ""
    )

    blocks: list[str] = [
        f"""<div class="feed-lead-strip {accent_cls}">
  <div class="feed-eyebrow">{" · ".join(eyebrow_bits)}</div>
  {subtitle_html}
  <div class="feed-meta-line">{" · ".join(meta_bits)}</div>
  {actions_html}
</div>"""
    ]

    if node.prerequisites or node.conventions:
        drawer_items: list[str] = []
        if node.prerequisites:
            drawer_items.append(
                f"<p><strong>Prerequisites:</strong> {format_inline_tex_and_amp(html.escape(node.prerequisites))}</p>"
            )
        if node.conventions:
            drawer_items.append(
                f"<p><strong>Conventions &amp; notation:</strong> {format_inline_tex_and_amp(html.escape(node.conventions))}</p>"
            )
        blocks.append(
            '<details class="seminar-conventions-drawer">\n'
            "  <summary>Prerequisites &amp; notation conventions</summary>\n"
            f'  <div class="seminar-conventions-body">{"".join(drawer_items)}</div>\n'
            "</details>"
        )

    headings = _H2_ANCHOR_RE.findall(node.body_markdown)
    if len(headings) >= 3:
        toc_items: list[str] = []
        for h_title, anchor in headings:
            clean_title = _LEADING_NUM_RE.sub("", h_title.strip())
            toc_items.append(
                f'<li><a href="#{html.escape(anchor)}">{format_escaped_tex(clean_title)}</a></li>'
            )
        blocks.append(
            '<nav class="seminar-toc" aria-label="On this page">\n'
            '  <div class="seminar-toc-label">On this page</div>\n'
            f'  <ol>{"".join(toc_items)}</ol>\n'
            "</nav>"
        )

    return "\n\n".join(blocks)
