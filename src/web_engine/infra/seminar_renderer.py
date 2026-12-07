"""Renderer for evergreen Seminars & Courses physics tracks, modular lectures, videos, and redirects."""

from __future__ import annotations

import html
import re
from collections.abc import Iterable

from ..domain.models import SeminarModule, SeminarTrack
from .math_markdown import format_escaped_tex, format_inline_tex_and_amp

_H2_ANCHOR_RE = re.compile(r"^##\s+(.+?)\s*\{#([A-Za-z0-9_-]+)\}\s*$", flags=re.MULTILINE)
_LEADING_NUM_RE = re.compile(r"^\d+\.\s+")

_EVIDENCE_LABELS: dict[str, str] = {
    "verified-note": "Verified note",
    "expository-synthesis": "Expository synthesis",
    "exploratory-draft": "Exploratory draft",
    "obstructed-or-refuted": "Obstructed / refuted",
}


def _module_href(module: SeminarModule, prefix: str = "") -> str:
    if module.external_url:
        return module.external_url
    return f"{prefix}seminars/{module.track_id}/{module.module_id}.html"


_SEQUENCE_GROUP_SUMMARIES: dict[str, str] = {
    "majorana-scmft-foundations": (
        "A unified four-part theoretical course on zero-temperature Majorana self-consistent mean-field theory—"
        "progressing from $\\mathrm{SO}(4)$ spin fractionalization and projective symmetry groups through "
        "Grassmannian kinematics and 2PI Luttinger–Ward diagrams to KKT constraints, lift selection, "
        "and certified solver architecture."
    ),
}

_CANVAS_MARKERS: tuple[str, ...] = (
    'id="kmf-relaxation"',
    'id="kmf-vortex-explorer"',
    'id="kwg-orthocenter"',
    'id="kslsc-lateral-explorer"',
    'id="kd-sw-explorer"',
)


def _has_interactive_canvas(module: SeminarModule) -> bool:
    return any(marker in module.body_markdown for marker in _CANVAS_MARKERS)


def _render_module_badges(module: SeminarModule) -> str:
    pills: list[str] = []
    if module.module_mode == "sequence":
        label = f"Sequence {module.sequence_index} of {module.sequence_total}"
        if module.sequence_title:
            label = f"{label} · {module.sequence_title}"
        pills.append(f'<span class="seminar-badge badge-sequence">{html.escape(label)}</span>')
    else:
        pills.append('<span class="seminar-badge badge-standalone">Self-contained module</span>')

    if module.videos:
        v_txt = f"{len(module.videos)} video" if len(module.videos) == 1 else f"{len(module.videos)} videos"
        pills.append(f'<span class="seminar-badge badge-media">{html.escape(v_txt)}</span>')
    if _has_interactive_canvas(module):
        pills.append('<span class="seminar-badge badge-media">Interactive canvas</span>')
    if module.external_url:
        pills.append('<span class="seminar-badge badge-media">External sub-site</span>')
    if not module.visible:
        pills.append('<span class="seminar-badge badge-draft">Staged draft</span>')
    return '<div class="seminar-badge-row">' + " ".join(pills) + "</div>"


def _render_sequence_collection_card(
    group_id: str,
    peers: list[SeminarModule],
    root_rel_prefix: str,
) -> str:
    first = peers[0]
    first_href = _module_href(first, prefix=root_rel_prefix)
    collection_title = first.sequence_title or first.title
    total_parts = first.sequence_total or len(peers)
    pills = [f'<span class="seminar-badge badge-sequence">Course sequence · {total_parts} parts</span>']
    total_videos = sum(len(p.videos) for p in peers)
    if total_videos:
        v_txt = "1 video" if total_videos == 1 else f"{total_videos} videos"
        pills.append(f'<span class="seminar-badge badge-media">{html.escape(v_txt)}</span>')
    if any(_has_interactive_canvas(p) for p in peers):
        pills.append('<span class="seminar-badge badge-media">Interactive canvas</span>')
    if any(not p.visible for p in peers):
        pills.append('<span class="seminar-badge badge-draft">Staged draft</span>')
    badge_row = '<div class="seminar-badge-row">' + " ".join(pills) + "</div>"

    summary_raw = _SEQUENCE_GROUP_SUMMARIES.get(group_id, first.summary)
    part_items: list[str] = []
    for peer in peers:
        p_href = _module_href(peer, prefix=root_rel_prefix)
        ext_attr = ' rel="noopener noreferrer"' if peer.external_url else ""
        short_name = peer.title.split(": ", 1)[-1]
        canvas_note = ' <span class="seminar-part-tag">Interactive canvas</span>' if _has_interactive_canvas(peer) else ""
        part_items.append(
            f'        <li><a class="seminar-part-link" href="{html.escape(p_href)}"{ext_attr}>'
            f'<span class="seminar-part-num">Part {peer.sequence_index}</span>'
            f'<span class="seminar-part-name">{format_escaped_tex(short_name)}{canvas_note}</span>'
            f'<span class="seminar-open-arrow" aria-hidden="true">→</span></a></li>'
        )
    parts_html = '<ol class="seminar-sequence-parts">\n' + "\n".join(part_items) + "\n      </ol>"

    return f"""    <article class="seminar-module-card mode-sequence-collection" id="course-{html.escape(group_id)}">
      {badge_row}
      <h3 class="seminar-card-title"><a href="{html.escape(first_href)}">{format_escaped_tex(collection_title)}</a></h3>
      <p class="seminar-card-summary">{format_inline_tex_and_amp(html.escape(summary_raw))}</p>
      {parts_html}
      <div class="seminar-card-cta-row">
        <a class="seminar-card-cta" href="{html.escape(first_href)}">Start Part 1 <span aria-hidden="true">→</span></a>
      </div>
    </article>"""


def render_seminars_index_html(
    tracks: Iterable[SeminarTrack],
    modules: Iterable[SeminarModule],
    root_rel_prefix: str = "../",
) -> str:
    """Render the physics-first Seminars & Courses index grouped by visible SeminarTrack."""
    ordered_tracks = sorted(tracks, key=lambda t: (t.order, t.track_id))
    by_track: dict[str, list[SeminarModule]] = {}
    for mod in sorted(modules, key=lambda m: (m.order, m.module_id)):
        by_track.setdefault(mod.track_id, []).append(mod)

    intro = (
        '<p class="seminar-index-intro">'
        "Evergreen, continuously updated lecture notes and interactive seminars organized by "
        "underlying physical system—distinct from the chronological <em>Feed</em>. "
        "Each module is self-contained by default, while multi-part derivations are grouped into unified course sequences."
        "</p>"
    )

    sections: list[str] = [intro]
    for track in ordered_tracks:
        t_mods = by_track.get(track.track_id, [])
        if not t_mods and not track.visible:
            continue

        accent_cls = f"accent-{html.escape(track.accent)}"
        draft_note = (
            ' <span class="seminar-badge badge-draft">Planned track (local preview)</span>'
            if not track.visible
            else ""
        )
        scope_html = (
            f'<p class="seminar-track-scope">{format_inline_tex_and_amp(html.escape(track.scope_note))}</p>'
            if track.scope_note
            else ""
        )

        # Preserve explicit ordering: standalone modules and unified sequence collections in declared `order`
        cards: list[str] = []
        seen_groups: set[str] = set()
        for mod in t_mods:
            if mod.module_mode == "sequence" and mod.sequence_group:
                if mod.sequence_group in seen_groups:
                    continue
                seen_groups.add(mod.sequence_group)
                peers = sorted(
                    (
                        m
                        for m in t_mods
                        if m.module_mode == "sequence" and m.sequence_group == mod.sequence_group
                    ),
                    key=lambda m: (m.sequence_index, m.order, m.module_id),
                )
                cards.append(_render_sequence_collection_card(mod.sequence_group, peers, root_rel_prefix))
                continue

            href = _module_href(mod, prefix=root_rel_prefix)
            ext_attr = ' rel="noopener noreferrer"' if mod.external_url else ""
            cta_label = "Open external sub-site" if mod.external_url else "Open module"
            cards.append(
                f"""    <article class="seminar-module-card mode-{html.escape(mod.module_mode)}">
      {_render_module_badges(mod)}
      <h3 class="seminar-card-title"><a href="{html.escape(href)}"{ext_attr}>{format_escaped_tex(mod.title)}</a></h3>
      <p class="seminar-card-summary">{format_inline_tex_and_amp(html.escape(mod.summary))}</p>
      <div class="seminar-card-cta-row">
        <a class="seminar-card-cta" href="{html.escape(href)}"{ext_attr}>{cta_label} <span aria-hidden="true">→</span></a>
      </div>
    </article>"""
            )

        cards_block = (
            '<div class="seminar-module-list">\n' + "\n".join(cards) + "\n  </div>"
            if cards
            else '<p class="seminar-empty-track">No modules published in this track yet.</p>'
        )

        sections.append(
            f"""<section class="seminar-track-section {accent_cls}" id="track-{html.escape(track.track_id)}">
  <div class="seminar-track-header">
    <h2>{format_escaped_tex(track.title)}{draft_note}</h2>
    <p class="seminar-track-summary">{format_inline_tex_and_amp(html.escape(track.summary))}</p>
    {scope_html}
  </div>
  {cards_block}
</section>"""
        )

    return "\n\n".join(sections)


def render_seminar_module_lead_html(
    module: SeminarModule,
    track: SeminarTrack,
    root_rel_prefix: str = "../../",
) -> str:
    """Render module header strip (badges, provenance/conventions drawer, in-page TOC, and video players)."""
    blocks: list[str] = []

    ev_label = _EVIDENCE_LABELS.get(module.evidence_status, module.evidence_status)
    meta_bits = [
        f"<strong>Track:</strong> {format_escaped_tex(track.title)}",
        f"<strong>Status:</strong> {html.escape(ev_label)}",
    ]
    if module.revised_at:
        meta_bits.append(f"<strong>Updated:</strong> {html.escape(module.revised_at)}")

    action_links: list[str] = []
    if module.pdf_url:
        action_links.append(
            f'<a class="seminar-action-link" href="{html.escape(module.pdf_url)}">Companion PDF</a>'
        )
    for label, url in module.source_links:
        action_links.append(
            f'<a class="seminar-action-link" href="{html.escape(url)}">{html.escape(label)}</a>'
        )
    actions_html = (
        '<div class="seminar-action-row">' + " · ".join(action_links) + "</div>"
        if action_links
        else ""
    )

    subtitle_html = (
        f'<p class="seminar-subtitle">{format_inline_tex_and_amp(html.escape(module.subtitle))}</p>'
        if module.subtitle
        else ""
    )

    blocks.append(
        f"""<div class="seminar-lead-strip accent-{html.escape(track.accent)}">
  {_render_module_badges(module)}
  {subtitle_html}
  <div class="seminar-meta-line">{" · ".join(meta_bits)}</div>
  {actions_html}
</div>"""
    )

    if module.prerequisites or module.conventions:
        drawer_items: list[str] = []
        if module.prerequisites:
            drawer_items.append(
                f"<p><strong>Background:</strong> {format_inline_tex_and_amp(html.escape(module.prerequisites))}</p>"
            )
        if module.conventions:
            drawer_items.append(
                f"<p><strong>Conventions &amp; notation:</strong> {format_inline_tex_and_amp(html.escape(module.conventions))}</p>"
            )
        drawer_summary = "Conventions &amp; notation" if not module.prerequisites else "Background &amp; notation conventions"
        blocks.append(
            '<details class="seminar-conventions-drawer">\n'
            f"  <summary>{drawer_summary}</summary>\n"
            f'  <div class="seminar-conventions-body">{"".join(drawer_items)}</div>\n'
            "</details>"
        )

    headings = _H2_ANCHOR_RE.findall(module.body_markdown)
    if len(headings) >= 2:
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

    if module.videos:
        vid_blocks: list[str] = []
        for idx, vid in enumerate(module.videos, 1):
            cap = (
                f'\n  <figcaption class="seminar-video-caption">{format_inline_tex_and_amp(vid.caption)}</figcaption>'
                if vid.caption
                else ""
            )
            vid_blocks.append(
                f"""<figure class="seminar-video-figure" id="video-{idx}">
  <video controls preload="metadata" playsinline width="{vid.width}" height="{vid.height}" poster="{html.escape(vid.poster)}" aria-label="{html.escape(vid.alt)}">
    <source src="{html.escape(vid.src)}" type="video/mp4">
    <p>{html.escape(vid.alt)}</p>
  </video>{cap}
</figure>"""
            )
        blocks.append('<div class="seminar-video-gallery">\n' + "\n".join(vid_blocks) + "\n</div>")

    return "\n\n".join(blocks)


def render_seminar_module_footer_html(
    module: SeminarModule,
    visible_modules: tuple[SeminarModule, ...],
    root_rel_prefix: str = "../../",
) -> str:
    """Render directional prev/next pager, sequence index, related-module links, and back link."""
    by_id = {m.module_id: m for m in visible_modules}
    blocks: list[str] = []

    if module.module_mode == "sequence" and module.sequence_group:
        peers = sorted(
            (m for m in visible_modules if m.module_mode == "sequence" and m.sequence_group == module.sequence_group),
            key=lambda m: (m.sequence_index, m.order, m.module_id),
        )
    else:
        peers = sorted(
            (m for m in visible_modules if m.track_id == module.track_id and not m.external_url),
            key=lambda m: (m.order, m.module_id),
        )

    prev_mod: SeminarModule | None = None
    next_mod: SeminarModule | None = None
    for idx, peer in enumerate(peers):
        if peer.module_id == module.module_id:
            if idx > 0:
                prev_mod = peers[idx - 1]
            if idx + 1 < len(peers):
                next_mod = peers[idx + 1]
            break

    if prev_mod is not None or next_mod is not None:
        prev_html = (
            f'<a class="directional-pager-link pager-prev" href="{html.escape(_module_href(prev_mod, prefix=root_rel_prefix))}">'
            f'<span class="pager-dir">← Previous</span>'
            f'<span class="pager-title">{format_escaped_tex(prev_mod.title)}</span></a>'
            if prev_mod is not None
            else '<span class="directional-pager-spacer" aria-hidden="true"></span>'
        )
        next_html = (
            f'<a class="directional-pager-link pager-next" href="{html.escape(_module_href(next_mod, prefix=root_rel_prefix))}">'
            f'<span class="pager-dir">Next →</span>'
            f'<span class="pager-title">{format_escaped_tex(next_mod.title)}</span></a>'
            if next_mod is not None
            else '<span class="directional-pager-spacer" aria-hidden="true"></span>'
        )
        blocks.append(
            '<nav class="directional-pager" aria-label="Module navigation">\n'
            f"  {prev_html}\n"
            f"  {next_html}\n"
            "</nav>"
        )

    if module.module_mode == "sequence" and module.sequence_group:
        seq_peers = [p for p in peers if not p.external_url or p.module_id == module.module_id]
        seq_links: list[str] = []
        for peer in seq_peers:
            if peer.module_id == module.module_id:
                seq_links.append(f"<strong>Part {peer.sequence_index} (this module)</strong>")
            else:
                href = _module_href(peer, prefix=root_rel_prefix)
                seq_links.append(
                    f'<a href="{html.escape(href)}">Part {peer.sequence_index}: {format_escaped_tex(peer.title.split(": ", 1)[-1])}</a>'
                )
        if seq_links:
            seq_label = module.sequence_title or "Sequence navigation"
            blocks.append(
                '<nav class="seminar-sequence-nav" aria-label="Sequence navigation">\n'
                f'  <div class="seminar-nav-heading">{html.escape(seq_label)}</div>\n'
                f'  <p>{" · ".join(seq_links)}</p>\n'
                "</nav>"
            )

    rel_links: list[str] = []
    for rel_id in module.related_modules:
        target = by_id.get(rel_id)
        if target is None or target.module_id == module.module_id:
            continue
        href = _module_href(target, prefix=root_rel_prefix)
        rel_links.append(
            f'<li><a href="{html.escape(href)}">{format_escaped_tex(target.title)}</a> '
            f'<span class="seminar-rel-mode">({"Self-contained" if target.module_mode == "standalone" else f"Sequence {target.sequence_index}/{target.sequence_total}"})</span></li>'
        )
    if rel_links:
        blocks.append(
            '<nav class="seminar-related-nav" aria-label="Related modules">\n'
            '  <div class="seminar-nav-heading">Related modules</div>\n'
            f'  <ul>{"".join(rel_links)}</ul>\n'
            "</nav>"
        )

    back_href = f"{root_rel_prefix}seminars/index.html"
    blocks.append(
        f'<p class="seminar-back-link"><a href="{html.escape(back_href)}">← All Seminars &amp; Courses</a></p>'
    )
    return "\n\n".join(blocks)


def render_redirect_lead_html(target_rel_href: str, target_title: str) -> str:
    """Render an accessible, fragment-preserving client-side redirect notice for moved URLs."""
    safe_href = html.escape(target_rel_href, quote=True)
    js_href = target_rel_href.replace("\\", "\\\\").replace('"', '\\"')
    return (
        '<div class="seminar-callout callout-navy" role="status">\n'
        f'  <p>This module now lives canonically under <strong>Seminars &amp; Courses</strong>: '
        f'<a href="{safe_href}">{format_escaped_tex(target_title)}</a>.</p>\n'
        "</div>\n"
        "<script>\n"
        f'  (function () {{ window.location.replace("{js_href}" + (window.location.hash || "")); }})();\n'
        "</script>"
    )
