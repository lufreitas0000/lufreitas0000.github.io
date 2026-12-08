"""Renderer for evergreen Seminars & Courses physics tracks, unified sequence flows, glossary drawers, and redirects."""

from __future__ import annotations

import html
import re
from collections.abc import Iterable

from ..domain.models import GlossaryEntry, SeminarModule, SeminarTrack
from .math_markdown import format_escaped_tex, format_inline_tex_and_amp

_H2_ANCHOR_RE = re.compile(r"^##\s+(.+?)\s*\{#([A-Za-z0-9_-]+)\}\s*$", flags=re.MULTILINE)
_LEADING_NUM_RE = re.compile(r"^\d+\.\s+")
_REF_JOURNAL_ABBR: tuple[tuple[str, str], ...] = (
    ("Phys. Rev. Lett.", "PRL"),
    ("Phys. Rev. Research", "PRR"),
    ("Phys. Rev. X", "PRX"),
    ("Phys. Rev. B", "PRB"),
    ("Phys. Rev. A", "PRA"),
    ("Rev. Mod. Phys.", "RMP"),
    ("Nat. Commun.", "Nat. Commun."),
    ("Nat. Phys.", "Nat. Phys."),
    ("npj Quantum Materials", "npj QM"),
    ("Ann. Phys.", "Ann. Phys."),
    ("Nucl. Phys. B", "Nucl. Phys. B"),
    ("Phys. Lett.", "Phys. Lett."),
    ("J. Stat. Phys.", "J. Stat. Phys."),
    ("J. Phys. Soc. Jpn.", "JPSJ"),
    ("PhD Thesis, USP", "PhD Thesis"),
)

_EVIDENCE_LABELS: dict[str, str] = {
    "verified-note": "Verified note",
    "expository-synthesis": "Expository synthesis",
    "exploratory-draft": "Exploratory draft",
    "obstructed-or-refuted": "Obstructed / refuted",
}

_SEQUENCE_GROUP_SUMMARIES: dict[str, str] = {
    "parton-representation-foundations": (
        "Two self-contained monographs grounding the whole program: constructive Clifford–Majorana spin representations "
        "for $S = 1/2, 3/2$ followed by projective symmetry groups, Gutzwiller projection, and $2\\mathrm{PI}$ effective actions."
    ),
    "integrable-kitaev-layer": (
        "Recommended four-part path through the exact honeycomb Kitaev spin liquid: single-particle walk geometry, "
        "certified static spin benchmarks, exact real-time Pfaffian quenches, and dynamical spin structure factors."
    ),
    "majorana-scmft-foundations": (
        "Four-part theoretical course on zero-temperature Majorana self-consistent mean-field theory—"
        "from $\\mathrm{SO}(4)$ fractionalization and Grassmannian $2\\mathrm{PI}$ structure to KKT constraints and solver certificates."
    ),
    "kitaev-phase-dynamics-and-visons": (
        "Five-part continuation into non-integrable Kitaev layers: fixed-point relaxation basins, projected bulk phases, "
        "real-space and mobile visons, and exact many-body sum rules."
    ),
    "qsl-sc-guided-mini-course": (
        "Five-part sequential seminar course taking correlated electrons all the way from Hubbard–Kanamori superexchange "
        "to spin-$1/2$ and spin-$3/2$ QSL–SC bilayers, continuum vortex coupling, and host-parity selection rules."
    ),
    "quadrupolar-spin32-bilayers": (
        "Dedicated sequential course on quadrupolar spin-$3/2$ Kitaev spin liquids proximity-coupled to superconductors: "
        "from $\\mathrm{Cl}(6)$ isometric projection, bipartite selection rules, odd-frequency pairing, and local "
        "$\\mathrm{SU}(2)$ symmetry to infinite-volume $T$-matrices and gauge-Higgs vortex topology."
    ),
    "qsl-sc-research-deep-dives": (
        "Five focused research modules examining heterostructure geometries, chiral edge unification, lateral junctions, "
        "bilayer bulk phases, and spin-bundle vortex probes."
    ),
    "microscopic-spin-models": (
        "Four-part microscopic sequence deriving effective spin-$1/2$ ($t_{2g}^5$) and spin-$3/2$ ($t_{2g}^1$) interactions, "
        "dressed charge density, perturbative validity bounds, and interlayer QSL–SC Kondo exchange."
    ),
}

_CANVAS_MARKERS: tuple[str, ...] = (
    'id="kmf-relaxation"',
    'id="kmf-vortex-explorer"',
    'id="kwg-orthocenter"',
    'id="kslsc-lateral-explorer"',
    'id="kd-sw-explorer"',
)

_EPISTEMIC_MARKERS: tuple[str, ...] = ("[Theorem]", "[Choice]", "[Projected", "[MF / Conjecture]")


def _module_href(module: SeminarModule, prefix: str = "") -> str:
    if module.external_url:
        return module.external_url
    return f"{prefix}seminars/{module.track_id}/{module.module_id}.html"


def _has_interactive_canvas(module: SeminarModule) -> bool:
    return any(marker in module.body_markdown for marker in _CANVAS_MARKERS)


def _shorten_ref_label(label: str) -> str:
    """Shorten verbose journal citations (both 'Author (Year), Journal' and 'Author, Journal (Year)') to 'Author(s) Year (Abbr.)'."""
    text = label.strip()
    m = re.match(r"^(.+?)\s*\((\d{4})\)\s*,?\s*(.*)$", text)
    if not m:
        return text
    before_year, year, after_year = m.group(1).strip(), m.group(2), m.group(3).strip()

    journal_short = ""
    authors_raw = before_year
    if after_year:
        # Format A: "Kitaev (2006), Ann. Phys. 321, 2"
        for full_j, abbr in _REF_JOURNAL_ABBR:
            if full_j.lower() in after_year.lower():
                journal_short = abbr
                break
        if not journal_short:
            journal_short = re.sub(r"\s+\d+.*$", "", after_year).strip(" ,.")
    else:
        # Format B: "Jackeli & Khaliullin, Phys. Rev. Lett. 102, 017205 (2009)"
        lower_before = before_year.lower()
        for full_j, abbr in _REF_JOURNAL_ABBR:
            idx = lower_before.find(full_j.lower())
            if idx != -1:
                journal_short = abbr
                authors_raw = before_year[:idx].strip(" ,")
                break

    if "et al" in authors_raw:
        first_author = re.sub(r"\bet\s+al\.?", "", authors_raw.split(",", 1)[0]).strip()
        authors_short = f"{first_author} et al."
    elif "," in authors_raw:
        first_author = authors_raw.split(",", 1)[0].strip()
        authors_short = f"{first_author} et al."
    else:
        authors_short = authors_raw

    if journal_short:
        return f"{authors_short} {year} ({journal_short})"
    return f"{authors_short} {year}"


def _resolve_module_glossary(
    module: SeminarModule,
    glossary: tuple[GlossaryEntry, ...],
) -> list[GlossaryEntry]:
    if not glossary:
        return []
    by_id = {g.term_id: g for g in glossary}
    picked: list[GlossaryEntry] = []
    seen: set[str] = set()
    for tid in module.glossary_terms:
        entry = by_id.get(tid)
        if entry and entry.term_id not in seen:
            picked.append(entry)
            seen.add(entry.term_id)
    if picked:
        return picked

    haystack = " ".join(
        [
            module.track_id,
            module.module_id,
            *module.tags,
            *module.keywords,
            module.conventions,
        ]
    ).lower()
    for entry in glossary:
        if entry.term_id in seen:
            continue
        if any(tok.lower() in haystack for tok in entry.match_tags):
            picked.append(entry)
            seen.add(entry.term_id)
        if len(picked) >= 6:
            break
    return picked


def _render_module_badges(module: SeminarModule) -> str:
    pills: list[str] = []
    if module.topic_code:
        pills.append(f'<span class="seminar-badge badge-code">{html.escape(module.topic_code)}</span>')
    if module.module_mode == "sequence":
        label = f"Part {module.sequence_index} of {module.sequence_total}"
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
        pills.append('<span class="seminar-badge badge-media">Interactive deck</span>')
    if module.from_private_vault:
        pills.append('<span class="seminar-badge badge-draft">Embargoed vault preview</span>')
    if not module.visible:
        pills.append('<span class="seminar-badge badge-draft">Staged draft</span>')
    return '<div class="seminar-badge-row">' + " ".join(pills) + "</div>"


def _clean_part_title(peer: SeminarModule) -> str:
    title = peer.title
    if ": " in title and any(tok in title.split(": ", 1)[0] for tok in ("Part ", "Mini-Course", "Mean-Field Theory")):
        return title.split(": ", 1)[1]
    return title


def _render_sequence_collection_card(
    group_id: str,
    peers: list[SeminarModule],
    root_rel_prefix: str,
    extra_deck: SeminarModule | None = None,
) -> str:
    first = peers[0]
    first_href = _module_href(first, prefix=root_rel_prefix)
    collection_title = first.sequence_title or first.title
    total_parts = max(first.sequence_total or 0, len(peers))
    code_range = ""
    codes = [p.topic_code for p in peers if p.topic_code]
    if len(codes) >= 2:
        code_range = f"{codes[0]}–{codes[-1].split('-')[-1]}"
    elif len(codes) == 1:
        code_range = codes[0]

    pills: list[str] = []
    if code_range:
        pills.append(f'<span class="seminar-badge badge-code">{html.escape(code_range)}</span>')
    pills.append(f'<span class="seminar-badge badge-sequence">Recommended sequence · {total_parts} parts</span>')
    total_videos = sum(len(p.videos) for p in peers)
    if total_videos:
        v_txt = "1 video" if total_videos == 1 else f"{total_videos} videos"
        pills.append(f'<span class="seminar-badge badge-media">{html.escape(v_txt)}</span>')
    if any(_has_interactive_canvas(p) for p in peers):
        pills.append('<span class="seminar-badge badge-media">Interactive canvas</span>')
    if any(p.pdf_url for p in peers):
        pills.append('<span class="seminar-badge badge-media">Companion PDFs</span>')
    if any(p.from_private_vault for p in peers):
        pills.append('<span class="seminar-badge badge-draft">Embargoed vault preview</span>')
    if any(not p.visible for p in peers):
        pills.append('<span class="seminar-badge badge-draft">Staged draft</span>')
    badge_row = '<div class="seminar-badge-row">' + " ".join(pills) + "</div>"

    summary_raw = _SEQUENCE_GROUP_SUMMARIES.get(group_id, first.summary)
    part_items: list[str] = []
    for peer in peers:
        p_href = _module_href(peer, prefix=root_rel_prefix)
        ext_attr = ' rel="noopener noreferrer"' if peer.external_url else ""
        short_name = _clean_part_title(peer)
        code_html = (
            f'<span class="seminar-part-code">{html.escape(peer.topic_code)}</span>'
            if peer.topic_code
            else f'<span class="seminar-part-num">Part {peer.sequence_index}</span>'
        )
        tags_html = ""
        if _has_interactive_canvas(peer):
            tags_html += ' <span class="seminar-part-tag">Interactive</span>'
        if peer.videos:
            tags_html += ' <span class="seminar-part-tag">Video</span>'
        if peer.pdf_url:
            tags_html += ' <span class="seminar-part-tag">PDF</span>'
        if peer.from_private_vault:
            tags_html += ' <span class="seminar-part-tag">Vault</span>'
        part_items.append(
            f'        <li><a class="seminar-part-link" href="{html.escape(p_href)}"{ext_attr}>'
            f"{code_html}"
            f'<span class="seminar-part-name">{format_escaped_tex(short_name)}{tags_html}</span>'
            f'<span class="seminar-open-arrow" aria-hidden="true">→</span></a></li>'
        )
    parts_html = '<ol class="seminar-sequence-parts">\n' + "\n".join(part_items) + "\n      </ol>"

    extra_cta = ""
    if extra_deck is not None:
        deck_href = _module_href(extra_deck, prefix=root_rel_prefix)
        deck_code = f"{extra_deck.topic_code} · " if extra_deck.topic_code else ""
        extra_cta = (
            f'        <a class="seminar-card-cta seminar-card-cta-secondary" href="{html.escape(deck_href)}" rel="noopener noreferrer">'
            f"{html.escape(deck_code)}21-Slide Projector Deck <span aria-hidden=\"true\">→</span></a>"
        )

    start_label = f"Start {first.topic_code}" if first.topic_code else "Start Part 1"
    return f"""    <article class="seminar-module-card mode-sequence-collection" id="course-{html.escape(group_id)}">
      {badge_row}
      <h3 class="seminar-card-title"><a href="{html.escape(first_href)}">{format_escaped_tex(collection_title)}</a></h3>
      <p class="seminar-card-summary">{format_inline_tex_and_amp(html.escape(summary_raw))}</p>
      {parts_html}
      <div class="seminar-card-cta-row">
        <a class="seminar-card-cta" href="{html.escape(first_href)}">{html.escape(start_label)} <span aria-hidden="true">→</span></a>
{extra_cta}
      </div>
    </article>"""


def render_seminars_index_html(
    tracks: Iterable[SeminarTrack],
    modules: Iterable[SeminarModule],
    root_rel_prefix: str = "../",
) -> str:
    """Render the synthesized Seminars & Courses roadmap with track jump bar and unified sequence flows."""
    ordered_tracks = sorted(tracks, key=lambda t: (t.order, t.track_id))
    by_track: dict[str, list[SeminarModule]] = {}
    for mod in sorted(modules, key=lambda m: (m.order, m.module_id)):
        by_track.setdefault(mod.track_id, []).append(mod)

    jump_links: list[str] = []
    for track in ordered_tracks:
        if not by_track.get(track.track_id) and not track.visible:
            continue
        code_span = f'<span class="track-jump-code">{html.escape(track.code_prefix)}</span> ' if track.code_prefix else ""
        jump_links.append(
            f'<a class="seminar-track-jump accent-{html.escape(track.accent)}" href="#track-{html.escape(track.track_id)}">'
            f"{code_span}{format_escaped_tex(track.title)}</a>"
        )

    intro = (
        '<p class="seminar-index-intro">'
        "Evergreen lecture sequences and interactive seminars organized by physical system. "
        "Each category follows a single recommended reading order with standardized topic codes, "
        "while every module remains readable on its own."
        "</p>\n"
        '<nav class="seminar-track-nav" aria-label="Jump to course track">\n  '
        + "\n  ".join(jump_links)
        + "\n</nav>"
    )

    sections: list[str] = [intro]
    for track in ordered_tracks:
        t_mods = by_track.get(track.track_id, [])
        if not t_mods and not track.visible:
            continue

        accent_cls = f"accent-{html.escape(track.accent)}"
        code_pill = (
            f'<span class="seminar-badge badge-code">{html.escape(track.code_prefix)}</span> '
            if track.code_prefix
            else ""
        )
        draft_note = (
            ' <span class="seminar-badge badge-draft">Planned track (local preview)</span>'
            if not track.visible
            else ""
        )

        # Attach standalone external projector deck cleanly onto the track's guided course card when present
        deck_mod = next((m for m in t_mods if m.module_id == "qsl-sc-projector-deck"), None)

        cards: list[str] = []
        seen_groups: set[str] = set()
        for mod in t_mods:
            if deck_mod is not None and mod.module_id == deck_mod.module_id and any(
                m.sequence_group == "qsl-sc-guided-mini-course" for m in t_mods
            ):
                continue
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
                attach_deck = deck_mod if mod.sequence_group == "qsl-sc-guided-mini-course" else None
                cards.append(
                    _render_sequence_collection_card(
                        mod.sequence_group,
                        peers,
                        root_rel_prefix,
                        extra_deck=attach_deck,
                    )
                )
                continue

            href = _module_href(mod, prefix=root_rel_prefix)
            ext_attr = ' rel="noopener noreferrer"' if mod.external_url else ""
            cta_label = "Open interactive deck" if mod.external_url else "Open module"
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
    <h2>{code_pill}{format_escaped_tex(track.title)}{draft_note}</h2>
    <p class="seminar-track-summary">{format_inline_tex_and_amp(html.escape(track.summary))}</p>
  </div>
  {cards_block}
</section>"""
        )

    return "\n\n".join(sections)


def render_seminar_module_lead_html(
    module: SeminarModule,
    track: SeminarTrack,
    root_rel_prefix: str = "../../",
    glossary: tuple[GlossaryEntry, ...] = (),
) -> str:
    """Render concise module header, hidden Glossary/Conventions/Metadata drawer, TOC, and videos."""
    blocks: list[str] = []

    ev_label = _EVIDENCE_LABELS.get(module.evidence_status, module.evidence_status)
    updated_txt = module.updated_display or module.revised_at

    utility_items: list[str] = []
    if updated_txt:
        utility_items.append(f'<span class="seminar-updated-stamp"><strong>Updated:</strong> {html.escape(updated_txt)}</span>')
    if module.pdf_url:
        utility_items.append(
            f'<a class="seminar-action-link seminar-pdf-btn" href="{html.escape(module.pdf_url)}">Companion PDF</a>'
        )
    utility_html = (
        '<div class="seminar-meta-line">' + " · ".join(utility_items) + "</div>"
        if utility_items
        else ""
    )

    short_refs_html = ""
    if module.source_links:
        ref_chips = [
            f'<a class="seminar-ref-chip" href="{html.escape(url)}" title="{html.escape(label)}">{html.escape(_shorten_ref_label(label))}</a>'
            for label, url in module.source_links
        ]
        short_refs_html = '<div class="seminar-action-row seminar-ref-row">' + " · ".join(ref_chips) + "</div>"

    subtitle_html = (
        f'<p class="seminar-subtitle">{format_inline_tex_and_amp(html.escape(module.subtitle))}</p>'
        if module.subtitle
        else ""
    )

    blocks.append(
        f"""<div class="seminar-lead-strip accent-{html.escape(track.accent)}">
  {_render_module_badges(module)}
  {subtitle_html}
  {utility_html}
  {short_refs_html}
</div>"""
    )
    if module.from_private_vault:
        blocks.append(
            '<div class="vault-embargo-banner" role="note">'
            f'<strong>Private Vault Preview — Embargoed until {html.escape(module.publish_after or "owner release")}</strong> '
            f'(status: <code>{html.escape(module.embargo_status)}</code>; excluded from public builds).</div>'
        )

    # Enriched hidden drawer: Track, Status, Epistemic tags, Background, Conventions, Standardized Glossary (Wiki links)
    drawer_items: list[str] = []
    code_prefix = f"<code>{html.escape(module.topic_code)}</code> · " if module.topic_code else ""
    drawer_items.append(
        f"<p><strong>Module info:</strong> {code_prefix}"
        f"<strong>Track:</strong> {format_escaped_tex(track.title)} · "
        f"<strong>Status:</strong> {html.escape(ev_label)}</p>"
    )
    if any(tok in module.body_markdown for tok in _EPISTEMIC_MARKERS):
        drawer_items.append(
            "<p><strong>Epistemic tags:</strong> "
            "<strong>[Theorem]</strong> mathematical or physical theorem · "
            "<strong>[Choice]</strong> basis or convention choice · "
            "<strong>[Exact on $\\mathcal{H}_{\\mathrm{ext}}$]</strong> identity on the extended Fock space · "
            "<strong>[Projected $D=+1$]</strong> holds after physical parity projection · "
            "<strong>[MF / Conjecture]</strong> unprojected mean-field approximation.</p>"
        )
    if module.prerequisites:
        drawer_items.append(
            f"<p><strong>Background:</strong> {format_inline_tex_and_amp(html.escape(module.prerequisites))}</p>"
        )
    if module.conventions:
        drawer_items.append(
            f"<p><strong>Notation &amp; units:</strong> {format_inline_tex_and_amp(html.escape(module.conventions))}</p>"
        )

    matched_glossary = _resolve_module_glossary(module, glossary)
    if matched_glossary:
        gl_rows: list[str] = []
        for entry in matched_glossary:
            sym_html = (
                f' <span class="glossary-symbol">{format_inline_tex_and_amp(html.escape(entry.symbol))}</span>'
                if entry.symbol
                else ""
            )
            if entry.wiki_slug:
                wiki_href = f"{root_rel_prefix}notes/feed/{entry.wiki_slug}.html"
                link_html = (
                    f' <a class="glossary-wiki-link" data-glossary-term="{html.escape(entry.term_id)}" '
                    f'href="{html.escape(wiki_href)}">Wiki →</a>'
                )
            else:
                link_html = (
                    f' <span class="glossary-wiki-planned" data-glossary-term="{html.escape(entry.term_id)}">'
                    "Wiki planned</span>"
                )
            gl_rows.append(
                f"    <dt>{format_inline_tex_and_amp(html.escape(entry.term))}{sym_html}{link_html}</dt>\n"
                f"    <dd>{format_inline_tex_and_amp(html.escape(entry.definition))}</dd>"
            )
        drawer_items.append(
            '<div class="seminar-glossary-block">\n'
            '  <div class="seminar-glossary-heading">Glossary &amp; Wiki concepts</div>\n'
            '  <dl class="seminar-glossary-list">\n'
            + "\n".join(gl_rows)
            + "\n  </dl>\n</div>"
        )

    blocks.append(
        '<details class="seminar-conventions-drawer">\n'
        "  <summary>Glossary, conventions &amp; module info</summary>\n"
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
    """Render directional prev/next pager across the track flow, sequence index, related links, and back link."""
    by_id = {m.module_id: m for m in visible_modules}
    blocks: list[str] = []

    # Navigate smoothly through the entire track's single recommended sequence flow
    track_peers = sorted(
        (m for m in visible_modules if m.track_id == module.track_id and not m.external_url),
        key=lambda m: (m.order, m.module_id),
    )

    prev_mod: SeminarModule | None = None
    next_mod: SeminarModule | None = None
    for idx, peer in enumerate(track_peers):
        if peer.module_id == module.module_id:
            if idx > 0:
                prev_mod = track_peers[idx - 1]
            if idx + 1 < len(track_peers):
                next_mod = track_peers[idx + 1]
            break

    def _fmt_pager_title(m: SeminarModule) -> str:
        prefix = f"{m.topic_code}: " if m.topic_code else ""
        return f"{prefix}{_clean_part_title(m)}"

    if prev_mod is not None or next_mod is not None:
        prev_html = (
            f'<a class="directional-pager-link pager-prev" href="{html.escape(_module_href(prev_mod, prefix=root_rel_prefix))}">'
            f'<span class="pager-dir">← Previous</span>'
            f'<span class="pager-title">{format_escaped_tex(_fmt_pager_title(prev_mod))}</span></a>'
            if prev_mod is not None
            else '<span class="directional-pager-spacer" aria-hidden="true"></span>'
        )
        next_html = (
            f'<a class="directional-pager-link pager-next" href="{html.escape(_module_href(next_mod, prefix=root_rel_prefix))}">'
            f'<span class="pager-dir">Next →</span>'
            f'<span class="pager-title">{format_escaped_tex(_fmt_pager_title(next_mod))}</span></a>'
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
        seq_peers = sorted(
            (
                m
                for m in visible_modules
                if m.module_mode == "sequence" and m.sequence_group == module.sequence_group and (not m.external_url or m.module_id == module.module_id)
            ),
            key=lambda m: (m.sequence_index, m.order, m.module_id),
        )
        seq_links: list[str] = []
        for peer in seq_peers:
            code_lbl = peer.topic_code or f"Part {peer.sequence_index}"
            if peer.module_id == module.module_id:
                seq_links.append(f"<strong>{html.escape(code_lbl)} (this module)</strong>")
            else:
                href = _module_href(peer, prefix=root_rel_prefix)
                seq_links.append(
                    f'<a href="{html.escape(href)}">{html.escape(code_lbl)}: {format_escaped_tex(_clean_part_title(peer))}</a>'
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
        code_tag = f'<span class="seminar-rel-code">{html.escape(target.topic_code)}</span> ' if target.topic_code else ""
        rel_links.append(
            f'<li>{code_tag}<a href="{html.escape(href)}">{format_escaped_tex(_clean_part_title(target))}</a></li>'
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
