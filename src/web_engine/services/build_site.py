"""Application orchestration service accepting Ports via Dependency Injection."""

from __future__ import annotations

import dataclasses
import datetime as dt
import hashlib
import html
import json
import posixpath
import re
from pathlib import Path
from typing import Any, Iterable

from ..domain.contracts import (
    ContractViolationError,
    EmbargoLeakError,
    require_seminar_embargo_cleared,
    require_unique_seminar_ids,
)
from ..infra.math_markdown import format_escaped_tex
from ..infra.seminar_renderer import clean_part_title, render_glossary_index_json
from ..infra.seo_and_feeds import (
    compute_main_content_sha256,
    render_pwa_manifest_json,
    render_updates_json,
)
from ..domain.models import (
    BuildConfig,
    BuildReceipt,
    ContentSection,
    FeedNode,
    MarginFigure,
    NotePost,
    SeminarModule,
    SeminarTrack,
    SiteGraph,
    SiteNode,
    StagedArtifact,
    VideoEmbed,
)
from ..ports.protocols import AtomicStorePort, ContentRepositoryPort, RendererPort
from .dag import build_and_verify_site_dag
from .pipeline import compose_page, count_hidden_sections, filter_and_sort_feed_nodes

_ASSET_REF_RE = re.compile(r"(?:(?:\.\./|\./|/)*assets/[A-Za-z0-9_./-]+)")


def _normalize_asset_relpath(raw_path: str) -> str | None:
    cleaned = raw_path.strip().split("#", 1)[0].split("?", 1)[0]
    if not cleaned or cleaned.startswith(("http://", "https://", "mailto:", "data:")):
        return None
    while cleaned.startswith(("./", "../")):
        cleaned = cleaned[2:] if cleaned.startswith("./") else cleaned[3:]
    cleaned = cleaned.lstrip("/")
    return cleaned if cleaned.startswith("assets/") else None


def _extract_asset_relpaths(
    figures: Iterable[MarginFigure],
    text: str,
    videos: Iterable[VideoEmbed] = (),
) -> set[str]:
    found: set[str] = set()
    for fig in figures:
        norm = _normalize_asset_relpath(fig.src)
        if norm:
            found.add(norm)
    for vid in videos:
        for raw_v in (vid.src, vid.poster):
            norm = _normalize_asset_relpath(raw_v)
            if norm:
                found.add(norm)
    for match in _ASSET_REF_RE.findall(text):
        norm = _normalize_asset_relpath(match)
        if norm:
            found.add(norm)
    return found


def compute_hidden_only_asset_relpaths(
    all_feed_nodes: tuple[FeedNode, ...],
    visible_feed_nodes: tuple[FeedNode, ...],
    all_section_groups: Iterable[tuple[ContentSection, ...]],
    staged_artifacts: Iterable[StagedArtifact],
    include_dev_fixtures: bool,
    all_seminar_modules: tuple[SeminarModule, ...] = (),
    visible_seminar_modules: tuple[SeminarModule, ...] = (),
) -> frozenset[str]:
    """Return site-relative asset paths referenced only by hidden content (excluded from public builds)."""
    if include_dev_fixtures:
        return frozenset()
    visible_feed_ids = {fn.node_id for fn in visible_feed_nodes}
    visible_sem_ids = {sm.module_id for sm in visible_seminar_modules}
    hidden_assets: set[str] = set()
    visible_assets: set[str] = set()
    for fn in all_feed_nodes:
        refs = _extract_asset_relpaths(fn.figures, fn.body_markdown)
        if fn.node_id in visible_feed_ids:
            visible_assets.update(refs)
        else:
            hidden_assets.update(refs)
    for sm in all_seminar_modules:
        refs = _extract_asset_relpaths(sm.figures, sm.body_markdown, sm.videos)
        if sm.module_id in visible_sem_ids:
            visible_assets.update(refs)
        else:
            hidden_assets.update(refs)
    for group in all_section_groups:
        for sec in group:
            refs = _extract_asset_relpaths(sec.figures, sec.body_markdown)
            if sec.visible:
                visible_assets.update(refs)
            else:
                hidden_assets.update(refs)
    for art in staged_artifacts:
        if art.rel_path.endswith((".html", ".json", ".xml", ".md")):
            text = art.content_bytes.decode("utf-8", errors="ignore")
            visible_assets.update(_extract_asset_relpaths((), text))
    return frozenset(hidden_assets - visible_assets)


def make_staged_artifact(rel_path: str, text_content: str) -> StagedArtifact:
    b = text_content.encode("utf-8")
    return StagedArtifact(rel_path=rel_path, content_bytes=b, sha256=hashlib.sha256(b).hexdigest())


def _render_feed_footer_html(node: FeedNode, visible_feed_nodes: tuple[FeedNode, ...]) -> str:
    """Render directional ← Previous / Next → pager above the Feed return link."""
    peers = [n for n in visible_feed_nodes if not n.target_href and n.kind == node.kind]
    prev_node: FeedNode | None = None
    next_node: FeedNode | None = None
    for idx, peer in enumerate(peers):
        if peer.node_id == node.node_id:
            if node.kind != "concept":
                # Chronological posts are sorted newest-first: previous is older (+1), next is newer (-1)
                if idx + 1 < len(peers):
                    prev_node = peers[idx + 1]
                if idx > 0:
                    next_node = peers[idx - 1]
            else:
                if idx > 0:
                    prev_node = peers[idx - 1]
                if idx + 1 < len(peers):
                    next_node = peers[idx + 1]
            break

    parts: list[str] = []
    if prev_node is not None or next_node is not None:
        prev_html = (
            f'<a class="directional-pager-link pager-prev" href="{html.escape(prev_node.node_id)}.html">'
            f'<span class="pager-dir">← Previous</span>'
            f'<span class="pager-title">{format_escaped_tex(prev_node.title)}</span></a>'
            if prev_node is not None
            else '<span class="directional-pager-spacer" aria-hidden="true"></span>'
        )
        next_html = (
            f'<a class="directional-pager-link pager-next" href="{html.escape(next_node.node_id)}.html">'
            f'<span class="pager-dir">Next →</span>'
            f'<span class="pager-title">{format_escaped_tex(next_node.title)}</span></a>'
            if next_node is not None
            else '<span class="directional-pager-spacer" aria-hidden="true"></span>'
        )
        parts.append(
            '<nav class="directional-pager" aria-label="Post navigation">\n'
            f"  {prev_html}\n"
            f"  {next_html}\n"
            "</nav>"
        )
    parts.append('<p class="seminar-back-link"><a href="../index.html">← All Feed posts</a></p>')
    return "\n\n".join(parts)


def assemble_site_graph(
    all_feed_nodes: tuple[FeedNode, ...],
    note_posts: tuple[NotePost, ...],
    include_dev_fixtures: bool,
    all_seminar_tracks: tuple[SeminarTrack, ...] = (),
    all_seminar_modules: tuple[SeminarModule, ...] = (),
) -> SiteGraph:
    visible_track_ids = {t.track_id for t in all_seminar_tracks if t.visible or include_dev_fixtures}
    dag_nodes: list[SiteNode] = [
        SiteNode(node_id="home", title="Home", rel_href="index.html", parent_id=None, visible=True, kind="root"),
        SiteNode(node_id="research", title="Published Research", rel_href="research.html", parent_id="home", visible=True, kind="page"),
        SiteNode(node_id="seminars", title="Notes", rel_href="seminars/index.html", parent_id="home", visible=True, kind="page"),
        SiteNode(node_id="about", title="About Me", rel_href="about.html", parent_id="home", visible=True, kind="page"),
        SiteNode(node_id="working-with-me", title="Working With Me", rel_href="about/working-with-me.html", parent_id="about", visible=True, kind="subpage"),
        SiteNode(node_id="notes", title="Feed", rel_href="notes/index.html", parent_id="home", visible=True, kind="page"),
    ]
    track_order_map = {t.track_id: (t.order, t.track_id) for t in all_seminar_tracks}
    ordered_seminars = sorted(
        all_seminar_modules,
        key=lambda sm: (
            track_order_map.get(sm.track_id, (999, sm.track_id)),
            sm.order,
            sm.module_id,
        ),
    )
    for sm in ordered_seminars:
        if sm.external_url:
            continue
        sm_visible = (sm.visible and sm.track_id in visible_track_ids) or include_dev_fixtures
        dag_nodes.append(
            SiteNode(
                node_id=f"seminar-{sm.module_id}",
                title=clean_part_title(sm),
                rel_href=f"seminars/{sm.track_id}/{sm.module_id}.html",
                parent_id="seminars",
                visible=sm_visible,
                kind=sm.module_mode,
                tags=sm.tags,
            )
        )
    aux_targets = {n.target_href for n in all_feed_nodes if n.target_href and (n.visible or include_dev_fixtures)}
    if "thesis-chapters.html" in aux_targets:
        dag_nodes.append(SiteNode(node_id="thesis-chapters", title="Expository Physics Notes", rel_href="notes/thesis-chapters.html", parent_id="notes", kind="expository-note"))
    if "series/papers-worth-understanding.html" in aux_targets:
        dag_nodes.append(SiteNode(node_id="series", title="Papers worth understanding", rel_href="notes/series/papers-worth-understanding.html", parent_id="notes", kind="series"))
    for fn in all_feed_nodes:
        if fn.target_href:
            continue
        dag_nodes.append(
            SiteNode(
                node_id=f"feed-{fn.node_id}",
                title=fn.title,
                rel_href=f"notes/feed/{fn.node_id}.html",
                parent_id="notes",
                visible=(fn.visible or include_dev_fixtures),
                kind=fn.kind,
                tags=fn.tags,
            )
        )
    for post in note_posts:
        dag_nodes.append(
            SiteNode(
                node_id=f"post-{post.slug}",
                title=post.title,
                rel_href=f"notes/posts/{post.slug}.html",
                parent_id="notes",
                visible=True,
                kind=post.article_type,
            )
        )
    return build_and_verify_site_dag(dag_nodes)


def build_site(
    repo: ContentRepositoryPort,
    renderer: RendererPort,
    store: AtomicStorePort,
    config: BuildConfig,
) -> BuildReceipt:
    """Orchestrates full site composition and atomic commit strictly through abstract Ports."""
    profile = repo.load_profile()
    pubs_map = repo.load_publications()
    pubs_raw = repo.load_raw_publications_yaml()
    base_url = config.base_url_override or str(profile.get("canonical_base_url", "https://lufreitas0000.github.io"))

    if config.include_embargoed_preview and config.out_dir.name == "_site":
        raise EmbargoLeakError(
            "Refusing to build embargoed private-vault preview into public production directory '_site'."
        )

    all_feed_nodes = repo.load_feed_nodes()
    if config.include_embargoed_preview and config.vault_dir and hasattr(repo, "load_vault_feed_nodes"):
        vault_nodes = repo.load_vault_feed_nodes(config.vault_dir)
        existing_ids = {n.node_id for n in all_feed_nodes}
        all_feed_nodes = all_feed_nodes + tuple(vn for vn in vault_nodes if vn.node_id not in existing_ids)

    visible_feed_nodes = filter_and_sort_feed_nodes(
        all_feed_nodes,
        include_hidden=config.include_dev_fixtures,
        as_of_iso=config.as_of_date,
        allow_embargoed_preview=config.include_embargoed_preview,
    )
    note_posts = repo.load_note_posts(include_dev_fixtures=config.include_dev_fixtures)
    raw_seminar_modules = repo.load_seminar_modules()
    if config.include_embargoed_preview and config.vault_dir and hasattr(repo, "load_vault_seminar_modules"):
        vault_sem_mods = repo.load_vault_seminar_modules(config.vault_dir)
        existing_sem_ids = {m.module_id for m in raw_seminar_modules}
        raw_seminar_modules = raw_seminar_modules + tuple(
            vm for vm in vault_sem_mods if vm.module_id not in existing_sem_ids
        )
    all_seminar_tracks, all_seminar_modules = require_unique_seminar_ids(
        repo.load_seminar_tracks(),
        raw_seminar_modules,
    )
    as_of_iso = config.as_of_date or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    all_seminar_modules = tuple(
        require_seminar_embargo_cleared(
            m,
            as_of_iso,
            allow_embargoed_preview=config.include_embargoed_preview,
        )
        for m in all_seminar_modules
    )
    track_map = {t.track_id: t for t in all_seminar_tracks}
    visible_seminar_tracks = tuple(
        t for t in all_seminar_tracks if t.visible or config.include_dev_fixtures
    )
    visible_track_ids = {t.track_id for t in visible_seminar_tracks}
    visible_raw = tuple(
        m
        for m in all_seminar_modules
        if (m.visible and m.track_id in visible_track_ids) or config.include_dev_fixtures
    )
    if config.include_embargoed_preview:
        seq_counts: dict[str, int] = {}
        for m in visible_raw:
            if m.module_mode == "sequence" and m.sequence_group:
                seq_counts[m.sequence_group] = seq_counts.get(m.sequence_group, 0) + 1
        visible_seminar_modules = tuple(
            dataclasses.replace(
                m,
                sequence_total=max(m.sequence_total, seq_counts.get(m.sequence_group, 0)),
            )
            if (m.module_mode == "sequence" and m.sequence_group)
            else m
            for m in visible_raw
        )
    else:
        visible_seminar_modules = visible_raw

    partials = renderer.build_partials(profile, pubs_raw, note_posts)
    site_graph = assemble_site_graph(
        all_feed_nodes,
        note_posts,
        config.include_dev_fixtures,
        all_seminar_tracks=all_seminar_tracks,
        all_seminar_modules=all_seminar_modules,
    )

    staged_artifacts: list[StagedArtifact] = []
    updates_items: list[dict[str, Any]] = []
    public_track_ids = {t.track_id for t in all_seminar_tracks if t.visible}
    static_files_to_copy: list[tuple[Path, str]] = [
        (repo.site_root / "references.bib", "references.bib"),
    ]
    live_feed_slugs = frozenset(fn.node_id for fn in visible_feed_nodes if not fn.target_href)

    def _render_page_compat(**kwargs: Any) -> str:
        try:
            return renderer.render_page_html(**kwargs, live_feed_slugs=live_feed_slugs)
        except TypeError:
            return renderer.render_page_html(**kwargs)

    for fn in visible_feed_nodes:
        if fn.target_href:
            continue
        meta_box = renderer.render_feed_metadata_box(fn)
        sec = ContentSection(
            section_id=fn.node_id,
            title="",
            order=10,
            visible=True,
            body_markdown=fn.body_markdown,
            source_path=fn.source_path,
            sha256=fn.sha256,
            figures=fn.figures,
            figure_code_prefix=fn.topic_code,
        )
        feed_page = compose_page(
            page_id="notes",
            node_id=f"feed-{fn.node_id}",
            slug=fn.node_id,
            output_rel_path=f"notes/feed/{fn.node_id}.html",
            title=fn.title,
            subtitle="",
            raw_sections=(sec,),
            publications=pubs_map,
            lang=fn.lang,
            lead_html=meta_box,
            footer_html=_render_feed_footer_html(fn, visible_feed_nodes),
        )
        f_html = _render_page_compat(
            page=feed_page,
            profile=profile,
            partials=partials,
            css_rel_path="../../styles/custom.css",
            root_rel_prefix="../../",
            site_graph=site_graph,
        )
        staged_artifacts.append(make_staged_artifact(f"notes/feed/{fn.node_id}.html", f_html))
        if (
            not config.include_embargoed_preview
            and fn.visible
            and not fn.from_private_vault
            and (fn.kind != "daily-log" or fn.embargo_status == "published")
        ):
            pub_date = fn.event_date or fn.date
            rev_date = fn.revised_at or pub_date
            updates_items.append(
                {
                    "id": f"feed-{fn.node_id}",
                    "section": "feed",
                    "track_id": fn.thread_id or fn.domain or fn.kind,
                    "kind": fn.kind,
                    "title": fn.title,
                    "url": f"notes/feed/{fn.node_id}.html",
                    "date": pub_date,
                    "revised_at": rev_date,
                    "content_sha256": compute_main_content_sha256(f_html),
                }
            )

    for post in note_posts:
        if post.notebook_path and post.notebook_path.exists():
            static_files_to_copy.append((post.notebook_path, f"notes/notebooks/{post.notebook_path.name}"))
        lead_html = renderer.render_note_post_lead_html(post)
        note_page = compose_page(
            page_id="notes",
            node_id=f"post-{post.slug}",
            slug=post.slug,
            output_rel_path=f"notes/posts/{post.slug}.html",
            title=post.title,
            subtitle="",
            raw_sections=(),
            publications=pubs_map,
            lang=post.lang,
            lead_html=lead_html,
        )
        full_html = renderer.render_page_html(
            page=note_page,
            profile=profile,
            partials=partials,
            css_rel_path="../../styles/custom.css",
            root_rel_prefix="../../",
            site_graph=site_graph,
        )
        staged_artifacts.append(make_staged_artifact(f"notes/posts/{post.slug}.html", full_html))

    glossary_loader = getattr(repo, "load_glossary", None)
    glossary_entries = glossary_loader() if callable(glossary_loader) else ()
    seq_loader = getattr(repo, "load_seminar_sequences", None)
    seminar_sequences = seq_loader() if callable(seq_loader) else ()

    for sm in visible_seminar_modules:
        if sm.external_url:
            continue
        track = track_map[sm.track_id]
        sem_out_rel = f"seminars/{sm.track_id}/{sm.module_id}.html"
        try:
            sem_lead = renderer.render_seminar_module_lead_html(
                sm,
                track,
                root_rel_prefix="../../",
                glossary=glossary_entries,
                visible_modules=visible_seminar_modules,
                live_feed_slugs=live_feed_slugs,
                sequences=seminar_sequences,
            )
        except TypeError:
            sem_lead = renderer.render_seminar_module_lead_html(sm, track, root_rel_prefix="../../")
        try:
            sem_footer = renderer.render_seminar_module_footer_html(
                sm,
                visible_seminar_modules,
                root_rel_prefix="../../",
                sequences=seminar_sequences,
            )
        except TypeError:
            sem_footer = renderer.render_seminar_module_footer_html(
                sm,
                visible_seminar_modules,
                root_rel_prefix="../../",
            )
        sem_sec = ContentSection(
            section_id=sm.module_id,
            title="",
            order=10,
            visible=True,
            body_markdown=sm.body_markdown or sm.summary,
            source_path=sm.source_path,
            sha256=sm.sha256,
            figures=sm.figures,
            figure_code_prefix=sm.topic_code or sm.module_id.upper(),
        )
        sem_page = compose_page(
            page_id="seminars",
            node_id=f"seminar-{sm.module_id}",
            slug=sm.module_id,
            output_rel_path=sem_out_rel,
            title=sm.title,
            subtitle="",
            raw_sections=(sem_sec,),
            publications=pubs_map,
            lang=sm.lang,
            lead_html=sem_lead,
            footer_html=sem_footer,
        )
        sem_html = _render_page_compat(
            page=sem_page,
            profile=profile,
            partials=partials,
            css_rel_path="../../styles/custom.css",
            root_rel_prefix="../../",
            site_graph=site_graph,
        )
        staged_artifacts.append(make_staged_artifact(sem_out_rel, sem_html))
        if not config.include_embargoed_preview and sm.visible and not sm.from_private_vault and sm.track_id in public_track_ids:
            updates_items.append(
                {
                    "id": sm.module_id,
                    "section": "seminar",
                    "track_id": sm.track_id,
                    "kind": sm.module_mode,
                    "title": sm.title,
                    "url": sem_out_rel,
                    "date": sm.revised_at or "2026-12-06",
                    "revised_at": sm.revised_at or "2026-12-06",
                    "content_sha256": compute_main_content_sha256(sem_html),
                }
            )

        if sm.legacy_redirect_from:
            redir_rel = sm.legacy_redirect_from.lstrip("/")
            depth = len(Path(redir_rel).parts) - 1
            redir_prefix = "../" * depth
            target_from_redir = posixpath.relpath(sem_out_rel, posixpath.dirname(redir_rel))
            redir_page = compose_page(
                page_id="seminars",
                node_id=f"seminar-{sm.module_id}",
                slug=f"redirect-{sm.module_id}",
                output_rel_path=redir_rel,
                title=sm.title,
                subtitle="",
                raw_sections=(),
                publications=pubs_map,
                lang=sm.lang,
                lead_html=renderer.render_redirect_lead_html(target_from_redir, sm.title),
            )
            redir_html = renderer.render_page_html(
                page=redir_page,
                profile=profile,
                partials=partials,
                css_rel_path=f"{redir_prefix}styles/custom.css",
                root_rel_prefix=redir_prefix,
                site_graph=site_graph,
            )
            staged_artifacts.append(make_staged_artifact(redir_rel, redir_html))

    home_raw = repo.load_sections("home")
    res_raw = repo.load_sections("research")
    about_raw = repo.load_sections("about")
    notes_raw = repo.load_sections("notes_index")
    try:
        ch_raw = repo.load_sections("thesis_chapters")
    except ContractViolationError:
        ch_raw = ()

    total_hidden = (
        count_hidden_sections(home_raw)
        + count_hidden_sections(res_raw)
        + count_hidden_sections(about_raw)
        + count_hidden_sections(notes_raw)
        + count_hidden_sections(ch_raw)
        + sum(1 for fn in all_feed_nodes if not fn.visible)
        + sum(1 for sm in all_seminar_modules if not sm.visible)
    )

    res_lead = ""
    try:
        seminars_lead = renderer.render_seminars_index_html(
            visible_seminar_tracks,
            visible_seminar_modules,
            root_rel_prefix="../",
            sequences=seminar_sequences,
        )
    except TypeError:
        seminars_lead = renderer.render_seminars_index_html(
            visible_seminar_tracks,
            visible_seminar_modules,
            root_rel_prefix="../",
        )
    feed_index_html = renderer.render_unified_feed_index_html(visible_feed_nodes, root_rel_prefix="../")
    notes_lead = feed_index_html

    ch_colophon = (
        '<div class="colophon-strip" role="region" aria-label="Topic navigation">\n'
        '  <a href="#ch2-kitaev">Exact Kitaev Solution &amp; Gauge Fluxes</a>\n  <span>·</span>\n'
        '  <a href="#ch3-micro">Microscopic Superexchange &amp; Polarization</a>\n  <span>·</span>\n'
        '  <a href="#ch6-kmf">Real-Space Majorana Mean-Field</a>\n  <span>·</span>\n'
        '  <a href="#ch7-vortices">Vortex Quadrupoles &amp; Local Bias</a>\n</div>'
    )
    ch_lead = ""

    composed_pages = [
        (
            compose_page(
                page_id="home",
                node_id="home",
                slug="index",
                output_rel_path="index.html",
                title="Lu Freitas",
                subtitle="Theoretical quantum-matter physicist · PhD in Physics, UFRN, 2024",
                raw_sections=home_raw,
                publications=pubs_map,
                hide_page_title=True,
            ),
            "index.qmd",
            "styles/custom.css",
            "",
        ),
        (
            compose_page(
                page_id="research",
                node_id="research",
                slug="research",
                output_rel_path="research.html",
                title="Published Research",
                subtitle="",
                raw_sections=res_raw,
                publications=pubs_map,
                lead_html=res_lead,
                number_publication_sections=True,
            ),
            "research.qmd",
            "styles/custom.css",
            "",
        ),
        (
            compose_page(
                page_id="seminars",
                node_id="seminars",
                slug="seminars-index",
                output_rel_path="seminars/index.html",
                title="Notes",
                subtitle="",
                raw_sections=(),
                publications=pubs_map,
                lead_html=seminars_lead,
            ),
            "seminars/index.qmd",
            "../styles/custom.css",
            "../",
        ),
        (
            compose_page(
                page_id="about",
                node_id="about",
                slug="about",
                output_rel_path="about.html",
                title="About Me",
                subtitle="",
                raw_sections=about_raw,
                publications=pubs_map,
            ),
            "about.qmd",
            "styles/custom.css",
            "",
        ),
        (
            compose_page(
                page_id="notes",
                node_id="notes",
                slug="notes-index",
                output_rel_path="notes/index.html",
                title="Feed",
                subtitle="",
                raw_sections=notes_raw,
                publications=pubs_map,
                lead_html=notes_lead,
            ),
            "notes/index.qmd",
            "../styles/custom.css",
            "../",
        ),
        (
            compose_page(
                page_id="notes",
                node_id="thesis-chapters",
                slug="thesis-chapters",
                output_rel_path="notes/thesis-chapters.html",
                title="Expository Physics Notes",
                subtitle="",
                raw_sections=ch_raw,
                publications=pubs_map,
                lead_html=ch_lead,
                colophon_html=ch_colophon,
            ),
            "notes/thesis-chapters.qmd",
            "../styles/custom.css",
            "../",
        ),
    ]

    available_targets = {n.target_href for n in visible_feed_nodes if n.target_href}
    if "thesis-chapters.html" not in available_targets:
        composed_pages = [p for p in composed_pages if p[0].node_id != "thesis-chapters"]

    total_visible_sections = 0
    for page_spec, qmd_rel, css_rel, root_pref in composed_pages:
        total_visible_sections += len(page_spec.sections)
        if config.write_qmd_sources:
            store.write_source_text(qmd_rel, renderer.render_page_qmd(page_spec, partials))
        html_text = renderer.render_page_html(
            page=page_spec,
            profile=profile,
            partials=partials,
            css_rel_path=css_rel,
            root_rel_prefix=root_pref,
            site_graph=site_graph,
        )
        staged_artifacts.append(make_staged_artifact(page_spec.output_rel_path, html_text))

    aux_specs = [
        ("about", "working-with-me", "about/working-with-me.qmd", "about/working-with-me.html", "../styles/custom.css", "../"),
    ]
    if "series/papers-worth-understanding.html" in available_targets:
        aux_specs.append(("notes", "series", "notes/series/papers-worth-understanding.qmd", "notes/series/papers-worth-understanding.html", "../../styles/custom.css", "../../"))
    for p_id, n_id, qmd_rel, rel_out, css_rel, root_pref in aux_specs:
        fm, body_md = repo.load_aux_page_source(qmd_rel)
        for token, replacement in partials.items():
            body_md = body_md.replace(token, replacement)
        body_html = renderer.render_markdown_fragment(body_md)
        aux_page = compose_page(
            page_id=p_id,
            node_id=n_id,
            slug=Path(qmd_rel).stem,
            output_rel_path=rel_out,
            title=str(fm.get("title", Path(qmd_rel).stem)),
            subtitle="",
            raw_sections=(),
            publications=pubs_map,
            lang=str(fm.get("lang", "en")),
            lead_html=body_html,
        )
        full_html = renderer.render_page_html(
            page=aux_page,
            profile=profile,
            partials=partials,
            css_rel_path=css_rel,
            root_rel_prefix=root_pref,
            site_graph=site_graph,
        )
        staged_artifacts.append(make_staged_artifact(rel_out, full_html))

    wwm_md = renderer.render_working_with_me_markdown(profile)
    if config.write_qmd_sources:
        store.write_source_text("about/working-with-me.md", wwm_md)
    staged_artifacts.append(make_staged_artifact("about/working-with-me.md", wwm_md))
    staged_artifacts.append(make_staged_artifact("notes/search-index.json", renderer.render_feed_search_index_json(visible_feed_nodes)))
    staged_artifacts.append(
        make_staged_artifact(
            "glossary-index.json",
            render_glossary_index_json(glossary_entries, live_feed_slugs=live_feed_slugs),
        )
    )
    try:
        rss_xml = renderer.render_rss_xml(note_posts, base_url, feed_nodes=visible_feed_nodes)
    except TypeError:
        rss_xml = renderer.render_rss_xml(note_posts, base_url)
    staged_artifacts.append(make_staged_artifact("notes/index.xml", rss_xml))
    staged_artifacts.append(make_staged_artifact("robots.txt", renderer.render_robots_txt(base_url)))
    staged_artifacts.append(make_staged_artifact("sitemap.xml", renderer.render_sitemap_xml(site_graph, base_url)))
    staged_artifacts.append(make_staged_artifact("manifest.webmanifest", render_pwa_manifest_json()))

    updates_items.sort(key=lambda item: (item["section"], item["track_id"], item["id"]))
    css_path = repo.site_root / "styles" / "custom.css"
    css_digest = hashlib.sha256(css_path.read_bytes()).hexdigest() if css_path.is_file() else ""
    build_fingerprint_src = json.dumps(
        {"css": css_digest, "items": [{"id": i["id"], "sha": i["content_sha256"]} for i in updates_items]},
        sort_keys=True,
    )
    build_id = hashlib.sha256(build_fingerprint_src.encode("utf-8")).hexdigest()[:12]
    dates = [str(i.get("revised_at") or i.get("date") or "") for i in updates_items if i.get("revised_at") or i.get("date")]
    latest_date = max(dates) if dates else "2026-12-06"
    if len(latest_date) == 7:  # YYYY-MM
        latest_date = f"{latest_date}-01"
    generated_at = f"{latest_date}T00:00:00Z"

    staged_artifacts = [
        make_staged_artifact(
            art.rel_path,
            art.content_bytes.decode("utf-8").replace('data-build-id=""', f'data-build-id="{build_id}"'),
        )
        if art.rel_path.endswith(".html") and b'data-build-id=""' in art.content_bytes
        else art
        for art in staged_artifacts
    ]

    staged_artifacts.append(
        make_staged_artifact("updates.json", render_updates_json(updates_items, generated_at=generated_at, build_id=build_id))
    )
    sw_src = repo.site_root / "sw.js"
    if sw_src.is_file():
        sw_text = sw_src.read_text(encoding="utf-8").replace("__BUILD_ID__", build_id)
        staged_artifacts.append(make_staged_artifact("sw.js", sw_text))

    static_dirs: list[tuple[Path, str]] = [
        (repo.site_root / "styles", "styles"),
        (repo.site_root / "assets", "assets"),
    ]
    if config.include_embargoed_preview and config.vault_dir:
        vault_img = config.vault_dir / "assets" / "daily-log"
        if vault_img.is_dir():
            static_dirs.append((vault_img, "assets/img/daily-log"))
        vault_sem_img = config.vault_dir / "assets" / "seminars"
        if vault_sem_img.is_dir():
            static_dirs.append((vault_sem_img, "assets/img/seminars"))
        vault_video = config.vault_dir / "assets" / "video"
        if vault_video.is_dir():
            static_dirs.append((vault_video, "assets/video"))

    excluded_static_relpaths = compute_hidden_only_asset_relpaths(
        all_feed_nodes=all_feed_nodes,
        visible_feed_nodes=visible_feed_nodes,
        all_section_groups=(home_raw, res_raw, about_raw, notes_raw, ch_raw),
        staged_artifacts=staged_artifacts,
        include_dev_fixtures=config.include_dev_fixtures,
        all_seminar_modules=all_seminar_modules,
        visible_seminar_modules=visible_seminar_modules,
    )

    # Global uniqueness guard across all staged HTML figure/video IDs (#54)
    seen_fig_ids: dict[str, str] = {}
    fig_id_pat = re.compile(r'\bdata-figure-id="([^"]+)"')
    for art in staged_artifacts:
        if not art.rel_path.endswith(".html"):
            continue
        html_str = art.content_bytes.decode("utf-8", errors="ignore")
        for fid in fig_id_pat.findall(html_str):
            if fid in seen_fig_ids:
                raise ContractViolationError(
                    f"Duplicate global figure ID {fid!r} found in {art.rel_path} (already used in {seen_fig_ids[fid]})."
                )
            seen_fig_ids[fid] = art.rel_path

    hashes = store.commit_artifacts_atomically(
        target_dir=config.out_dir,
        artifacts=tuple(staged_artifacts),
        static_dirs_to_copy=tuple(static_dirs),
        static_files_to_copy=tuple(static_files_to_copy),
        excluded_static_relpaths=excluded_static_relpaths,
    )

    return BuildReceipt(
        out_dir=str(config.out_dir),
        pages_rendered=sum(1 for a in staged_artifacts if a.rel_path.endswith(".html")),
        visible_sections_count=total_visible_sections,
        hidden_sections_count=total_hidden,
        published_notes_count=len(note_posts),
        feed_posts_count=len(visible_feed_nodes),
        artifact_hashes=hashes,
    )
