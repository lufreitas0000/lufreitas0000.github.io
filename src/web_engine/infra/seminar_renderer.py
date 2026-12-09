"""Renderer for evergreen Notes physics tracks, unified sequence flows, glossary drawers, and redirects."""

from __future__ import annotations

import html
import json
import re
from collections.abc import Iterable

from ..domain.models import GlossaryEntry, SeminarModule, SeminarSequence, SeminarTrack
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

_SEQUENCE_GROUP_TITLES: dict[str, str] = {
    "spin-majorana-representations": "Representation Theory of Spins & Majoranas",
    "parton-gauge-and-field-foundations": "Parton Gauge Theory & Effective Actions",
    "integrable-kitaev-layer": "Spin-1/2 Kitaev Honeycomb Layer",
    "majorana-scmft-foundations": "Majorana Mean-Field Foundations",
    "kitaev-phase-dynamics-and-visons": "Phases, Visons & Exact Bounds",
    "qsl-sc-guided-mini-course": "Spin Liquid–Superconductor Mini-Course",
    "qsl-sc-research-deep-dives": "Bilayer Probes & Solvable Quartet Models",
    "quadrupolar-spin32-bilayers": "Quadrupolar Spin-3/2 Bilayers",
    "microscopic-spin-models": "From Correlated Electrons to Spins",
}

_SEQUENCE_GROUP_SUMMARIES: dict[str, str] = {
    "spin-majorana-representations": (
        "Local multipole algebras ($S = 1/2, 3/2$), $\\mathrm{Cl}(4,0)$ and $\\mathrm{Cl}(6,0)$ "
        "Majorana embeddings, and integrable quadrupolar spin liquids."
    ),
    "parton-gauge-and-field-foundations": (
        "Parton flavor counting, projective symmetry groups, physical Gutzwiller projection, "
        "$2\\mathrm{PI}$ effective actions, and finite-torus rigor."
    ),
    "integrable-kitaev-layer": (
        "Single-particle walk geometry and spectra, certified static spin benchmarks, "
        "exact real-time Pfaffian quenches, and dynamical spin structure factors."
    ),
    "majorana-scmft-foundations": (
        "Zero-temperature Majorana self-consistent mean-field theory: $\\mathrm{SO}(4)$ fractionalization, "
        "Grassmannian $2\\mathrm{PI}$ structure, KKT constraint geometry, and convergence certificates."
    ),
    "kitaev-phase-dynamics-and-visons": (
        "Fixed-point relaxation basins, projected bulk phases, real-space and mobile visons, "
        "and non-perturbative many-body sum rules."
    ),
    "qsl-sc-guided-mini-course": (
        "Detecting neutral Ising visons electrically: heterostructure geometries, bare CdGM vortex controls, "
        "chiral edge CFT and line defects, and unequal-velocity lateral junctions."
    ),
    "qsl-sc-research-deep-dives": (
        "Stacked $AA$-bilayer bulk phases and Gutzwiller–Jastrow projection, excised-spacetime "
        "vortex–vison probes, solvable spin-$3/2$ quartet bilayers, and cylindrical EFT host-parity selection."
    ),
    "quadrupolar-spin32-bilayers": (
        "Quadrupolar spin-$3/2$ Kitaev spin liquids proximity-coupled to superconductors: "
        "$\\mathrm{Cl}(6)$ isometric projection, bipartite selection rules, odd-frequency pairing, local "
        "$\\mathrm{SU}(2)$ symmetry, infinite-volume $T$-matrices, and gauge-Higgs vortex topology."
    ),
    "microscopic-spin-models": (
        "Schrieffer–Wolff derivations of effective spin-$1/2$ ($t_{2g}^5$) and spin-$3/2$ ($t_{2g}^1$) models, "
        "dressed charge density, ring exchange, and interlayer Kondo coupling."
    ),
}

_EPISTEMIC_MARKERS: tuple[str, ...] = ("[Theorem]", "[Choice]", "[Projected", "[MF / Conjecture]")


def _module_href(module: SeminarModule, prefix: str = "") -> str:
    if module.external_url:
        return module.external_url
    return f"{prefix}seminars/{module.track_id}/{module.module_id}.html"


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


def _sequence_meta(
    group_id: str,
    seq_map: dict[str, SeminarSequence],
    fallback_title: str = "",
    fallback_summary: str = "",
) -> tuple[str, str]:
    seq = seq_map.get(group_id)
    title = (
        (seq.title if seq and seq.title else "")
        or fallback_title
        or _SEQUENCE_GROUP_TITLES.get(group_id, "")
    )
    summary = (
        (seq.summary if seq and seq.summary else "")
        or _SEQUENCE_GROUP_SUMMARIES.get(group_id, "")
        or fallback_summary
    )
    return title, summary


def _render_module_eyebrow(
    module: SeminarModule,
    seq_map: dict[str, SeminarSequence] | None = None,
) -> str:
    bits: list[str] = []
    if module.topic_code:
        bits.append(f'<span class="seminar-topic-code">{html.escape(module.topic_code)}</span>')
    if module.module_mode == "sequence":
        seq_name, _ = _sequence_meta(
            module.sequence_group,
            seq_map or {},
            fallback_title=module.sequence_title,
        )
        label = f"Part {module.sequence_index} of {module.sequence_total}"
        if seq_name:
            label = f"{label} · {seq_name}"
        bits.append(f'<span class="seminar-seq-pos">{html.escape(label)}</span>')
    if module.from_private_vault:
        bits.append('<span class="seminar-draft-note">Embargoed vault preview</span>')
    if not module.visible:
        bits.append('<span class="seminar-draft-note">Staged draft</span>')
    if not bits:
        return ""
    return '<div class="seminar-eyebrow">' + " · ".join(bits) + "</div>"


def clean_part_title(peer: SeminarModule) -> str:
    title = peer.title
    if ": " in title and any(
        tok in title.split(": ", 1)[0]
        for tok in ("Part ", "Mini-Course", "Mean-Field Theory", "Quadrupolar Bilayers")
    ):
        return title.split(": ", 1)[1]
    return title


_clean_part_title = clean_part_title


def _format_prerequisites_html(
    prereq_text: str,
    visible_modules: tuple[SeminarModule, ...],
    live_feed_slugs: frozenset[str],
    root_rel_prefix: str,
) -> str:
    """Resolve raw module/feed slugs inside prerequisites into clickable links."""
    rendered = format_inline_tex_and_amp(html.escape(prereq_text))
    by_id = {m.module_id: m for m in visible_modules}
    for mod_id in sorted(by_id, key=len, reverse=True):
        if mod_id not in rendered:
            continue
        target = by_id[mod_id]
        href = _module_href(target, prefix=root_rel_prefix)
        label = (
            f"{target.topic_code}: {clean_part_title(target)}"
            if target.topic_code
            else clean_part_title(target)
        )
        link = f'<a href="{html.escape(href)}">{format_escaped_tex(label)}</a>'
        rendered = re.sub(
            rf"(?<![A-Za-z0-9_/-]){re.escape(mod_id)}(?![A-Za-z0-9_/-])",
            lambda _m, rep=link: rep,
            rendered,
        )
    for slug in sorted(live_feed_slugs, key=len, reverse=True):
        if slug not in rendered:
            continue
        href = f"{root_rel_prefix}notes/feed/{slug}.html"
        link = f'<a href="{html.escape(href)}">{html.escape(slug.replace("-", " "))}</a>'
        rendered = re.sub(
            rf"(?<![A-Za-z0-9_/-]){re.escape(slug)}(?![A-Za-z0-9_/-])",
            lambda _m, rep=link: rep,
            rendered,
        )
    return rendered


def _render_sequence_collection_card(
    group_id: str,
    peers: list[SeminarModule],
    root_rel_prefix: str,
    extra_deck: SeminarModule | None = None,
    seq_map: dict[str, SeminarSequence] | None = None,
) -> str:
    first = peers[0]
    first_href = _module_href(first, prefix=root_rel_prefix)
    collection_title, summary_raw = _sequence_meta(
        group_id,
        seq_map or {},
        fallback_title=first.sequence_title or first.title,
        fallback_summary=first.summary,
    )

    eyebrow_bits: list[str] = []
    if any(p.from_private_vault for p in peers):
        eyebrow_bits.append('<span class="seminar-draft-note">Embargoed vault preview</span>')
    if any(not p.visible for p in peers):
        eyebrow_bits.append('<span class="seminar-draft-note">Staged draft</span>')
    eyebrow_html = (
        '<div class="seminar-card-eyebrow">' + " · ".join(eyebrow_bits) + "</div>"
        if eyebrow_bits
        else ""
    )

    part_items: list[str] = []
    for idx, peer in enumerate(peers, start=1):
        p_href = _module_href(peer, prefix=root_rel_prefix)
        ext_attr = ' rel="noopener noreferrer"' if peer.external_url else ""
        short_name = _clean_part_title(peer)
        code_html = (
            f'<span class="seminar-part-code">{html.escape(peer.topic_code)}</span>'
            if peer.topic_code
            else ""
        )
        vault_note = ' <span class="seminar-draft-note">(Vault)</span>' if peer.from_private_vault else ""
        part_items.append(
            f'        <li><a class="seminar-part-link" href="{html.escape(p_href)}"{ext_attr}>'
            f'<span class="seminar-part-num">{idx}.</span>'
            f"{code_html}"
            f'<span class="seminar-part-name">{format_escaped_tex(short_name)}{vault_note}</span>'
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
      {eyebrow_html}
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
    sequences: tuple[SeminarSequence, ...] = (),
) -> str:
    """Render the synthesized Notes roadmap with track jump bar and unified sequence flows."""
    seq_map = {s.sequence_id: s for s in sequences}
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
        "Structured lecture notes and interactive derivations organized by physical system. "
        "Each track follows a recommended reading order with quiet topic codes, "
        "while every note remains readable on its own."
        "</p>\n"
        '<nav class="seminar-track-nav" aria-label="Jump to note track">\n  '
        + "\n  ".join(jump_links)
        + "\n</nav>"
    )

    sections: list[str] = [intro]
    for track in ordered_tracks:
        t_mods = by_track.get(track.track_id, [])
        if not t_mods and not track.visible:
            continue

        accent_cls = f"accent-{html.escape(track.accent)}"
        code_prefix = (
            f'<span class="seminar-topic-code">{html.escape(track.code_prefix)}</span> '
            if track.code_prefix
            else ""
        )
        draft_note = (
            ' <span class="seminar-draft-note">Planned track (local preview)</span>'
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
                        seq_map=seq_map,
                    )
                )
                continue

            href = _module_href(mod, prefix=root_rel_prefix)
            ext_attr = ' rel="noopener noreferrer"' if mod.external_url else ""
            cta_label = "Open interactive deck" if mod.external_url else "Open module"
            cards.append(
                f"""    <article class="seminar-module-card mode-{html.escape(mod.module_mode)}">
      {_render_module_eyebrow(mod, seq_map=seq_map)}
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
    <h2>{code_prefix}{format_escaped_tex(track.title)}{draft_note}</h2>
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
    visible_modules: tuple[SeminarModule, ...] = (),
    live_feed_slugs: frozenset[str] = frozenset(),
    sequences: tuple[SeminarSequence, ...] = (),
) -> str:
    """Render concise module header, hidden Glossary/Conventions/Metadata drawer, TOC, and videos."""
    seq_map = {s.sequence_id: s for s in sequences}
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
  {_render_module_eyebrow(module, seq_map=seq_map)}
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
            "<strong>[Exact on \\(\\mathcal{H}_{\\mathrm{ext}}\\)]</strong> identity on the extended Fock space · "
            "<strong>[Projected \\(D=+1\\)]</strong> holds after physical parity projection · "
            "<strong>[MF / Conjecture]</strong> unprojected mean-field approximation.</p>"
        )
    if module.prerequisites:
        prereq_html = _format_prerequisites_html(
            module.prerequisites,
            visible_modules=visible_modules,
            live_feed_slugs=live_feed_slugs,
            root_rel_prefix=root_rel_prefix,
        )
        drawer_items.append(f"<p><strong>Background:</strong> {prereq_html}</p>")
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
            resolved_slug = entry.wiki_slug or (
                entry.planned_wiki_slug if entry.planned_wiki_slug in live_feed_slugs else ""
            )
            if resolved_slug:
                wiki_href = f"{root_rel_prefix}notes/feed/{resolved_slug}.html"
                link_html = (
                    f' <a class="glossary-wiki-link" data-glossary-term="{html.escape(entry.term_id)}" '
                    f'href="{html.escape(wiki_href)}">Wiki →</a>'
                )
            else:
                planned_attr = (
                    f' data-wiki-slug="{html.escape(entry.planned_wiki_slug)}"'
                    if entry.planned_wiki_slug
                    else ""
                )
                link_html = (
                    f' <span class="glossary-wiki-planned" data-glossary-term="{html.escape(entry.term_id)}"'
                    f'{planned_attr}>Wiki planned</span>'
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
        vid_prefix = module.topic_code or module.module_id.upper()
        for idx, vid in enumerate(module.videos, 1):
            v_code = vid.video_id or f"{vid_prefix}-V{idx:02d}"
            v_anchor = f"fig-{v_code.lower()}"
            badge = f'<a class="figure-id-badge" href="#{html.escape(v_anchor)}">{html.escape(v_code)}</a>'
            cap_inner = (
                f"{badge} — {format_inline_tex_and_amp(vid.caption)}"
                if vid.caption
                else badge
            )
            cap = f'\n  <figcaption class="seminar-video-caption">{cap_inner}</figcaption>'
            vid_blocks.append(
                f"""<figure class="seminar-video-figure" id="{html.escape(v_anchor)}" data-figure-id="{html.escape(v_code)}">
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
    sequences: tuple[SeminarSequence, ...] = (),
) -> str:
    """Render directional prev/next pager across the track flow, sequence index, related links, and back link."""
    seq_map = {s.sequence_id: s for s in sequences}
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
            seq_label, _ = _sequence_meta(
                module.sequence_group,
                seq_map,
                fallback_title=module.sequence_title or "Sequence navigation",
            )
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
        f'<p class="seminar-back-link"><a href="{html.escape(back_href)}">← All Notes</a></p>'
    )
    return "\n\n".join(blocks)


def render_redirect_lead_html(target_rel_href: str, target_title: str) -> str:
    """Render an accessible, fragment-preserving client-side redirect notice for moved URLs."""
    safe_href = html.escape(target_rel_href, quote=True)
    js_href = target_rel_href.replace("\\", "\\\\").replace('"', '\\"')
    return (
        '<div class="seminar-callout callout-navy" role="status">\n'
        f'  <p>This note now lives canonically under <strong>Notes</strong>: '
        f'<a href="{safe_href}">{format_escaped_tex(target_title)}</a>.</p>\n'
        "</div>\n"
        "<script>\n"
        f'  (function () {{ window.location.replace("{js_href}" + (window.location.hash || "")); }})();\n'
        "</script>"
    )


def render_glossary_index_json(
    glossary: Iterable[GlossaryEntry],
    *,
    live_feed_slugs: frozenset[str] = frozenset(),
) -> str:
    """Emit compact glossary-index.json powering interactive Glossary hover-card previews."""
    terms: dict[str, dict[str, str]] = {}
    by_slug: dict[str, str] = {}
    for entry in glossary:
        resolved_slug = entry.wiki_slug or (
            entry.planned_wiki_slug if entry.planned_wiki_slug in live_feed_slugs else ""
        )
        wiki_path = f"notes/feed/{resolved_slug}.html" if resolved_slug else ""
        terms[entry.term_id] = {
            "id": entry.term_id,
            "term": entry.term,
            "term_html": format_inline_tex_and_amp(html.escape(entry.term)),
            "symbol": entry.symbol,
            "symbol_html": format_inline_tex_and_amp(html.escape(entry.symbol)) if entry.symbol else "",
            "definition": entry.definition,
            "definition_html": format_inline_tex_and_amp(html.escape(entry.definition)),
            "wiki_slug": resolved_slug,
            "wiki_path": wiki_path,
        }
        if resolved_slug:
            by_slug[resolved_slug] = entry.term_id
    payload = {
        "schema_version": 1,
        "terms": terms,
        "by_slug": by_slug,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
