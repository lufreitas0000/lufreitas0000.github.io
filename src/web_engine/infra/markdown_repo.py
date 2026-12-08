"""Driven Adapter: Loads YAML data, modular Markdown sections, Feed nodes, and NotePosts."""

from __future__ import annotations

import datetime as dt
import hashlib
import re
import subprocess
from pathlib import Path
from typing import Any
import yaml

from ..domain.contracts import ContractViolationError, require_privacy_hygiene
from ..domain.models import (
    ContentSection,
    DirectoryRow,
    FeedNode,
    GlossaryEntry,
    MarginFigure,
    MarginNote,
    NotePost,
    PublicationRecord,
    SeminarModule,
    SeminarSequence,
    SeminarTrack,
    VideoEmbed,
)
from .notebook_parser import parse_qmd_file


class FileSystemContentRepository:
    """Implements ContentRepositoryPort against `site/` and optional `test/fixtures/`."""

    def __init__(self, site_root: Path, fixtures_root: Path | None = None) -> None:
        self._site_root = site_root
        self._data_dir = site_root / "data"
        self._content_dir = site_root / "content"
        self._fixtures_root = fixtures_root

    @property
    def site_root(self) -> Path:
        return self._site_root

    def load_profile(self) -> dict[str, Any]:
        return yaml.safe_load((self._data_dir / "profile.yml").read_text(encoding="utf-8"))

    def load_raw_publications_yaml(self) -> dict[str, Any]:
        return yaml.safe_load((self._data_dir / "publications.yml").read_text(encoding="utf-8"))

    def load_publications(self) -> dict[str, PublicationRecord]:
        raw = self.load_raw_publications_yaml()
        records: dict[str, PublicationRecord] = {}
        for item in raw.get("authored_publications", []):
            rec = PublicationRecord(
                pub_id=str(item["id"]),
                title=str(item["title"]),
                authors=str(item["authors"]),
                journal=str(item["journal"]),
                volume_pages=str(item.get("volume_pages", "")),
                year=int(item["year"]),
                doi=str(item["doi"]),
                doi_url=str(item["doi_url"]),
                arxiv_id=str(item["arxiv_id"]) if item.get("arxiv_id") else None,
                arxiv_url=str(item["arxiv_url"]) if item.get("arxiv_url") else None,
            )
            records[rec.pub_id] = rec
        return records

    def load_sections(self, group_dir: str) -> tuple[ContentSection, ...]:
        folder = self._content_dir / group_dir
        if not folder.exists():
            raise ContractViolationError(f"Missing modular content folder: {folder}")
        return tuple(self._parse_section_file(p) for p in sorted(folder.glob("*.md")))

    def load_feed_nodes(self) -> tuple[FeedNode, ...]:
        folder = self._content_dir / "feed"
        if not folder.exists():
            return ()
        return tuple(self._parse_feed_file(p, from_private_vault=False) for p in sorted(folder.glob("*.md")))

    def load_vault_feed_nodes(self, vault_dir: Path) -> tuple[FeedNode, ...]:
        """Load quarantined daily-log entries from the separate private embargo vault (local preview only)."""
        folder = vault_dir / "daily_log"
        if not folder.is_dir():
            return ()
        return tuple(self._parse_feed_file(p, from_private_vault=True) for p in sorted(folder.glob("*.md")))

    def load_note_posts(self, include_dev_fixtures: bool = False) -> tuple[NotePost, ...]:
        sources: list[Path] = []
        posts_dir = self._site_root / "notes" / "posts"
        if posts_dir.exists():
            sources.extend(sorted(posts_dir.glob("*.qmd")))
        if include_dev_fixtures and self._fixtures_root:
            dev_notes = self._fixtures_root / "notes"
            if dev_notes.exists():
                sources.extend(sorted(dev_notes.glob("*.qmd")))

        posts: list[NotePost] = []
        for qmd_path in sources:
            fm, body_md = parse_qmd_file(qmd_path)
            if fm.get("draft", False) or not fm.get("visible", True):
                continue
            require_privacy_hygiene(body_md, context=str(qmd_path))
            slug = qmd_path.stem
            pub_date = str(fm.get("date", "2026-11-09"))
            nb_rel = fm.get("notebook_path")
            nb_path = (qmd_path.parent / str(nb_rel)).resolve() if nb_rel else None
            src_links = tuple(
                (str(s.get("label", s["url"])), str(s["url"]))
                for s in (fm.get("source_links") or [])
                if isinstance(s, dict) and s.get("url")
            )
            posts.append(
                NotePost(
                    slug=slug,
                    title=str(fm.get("title", slug)),
                    subtitle=str(fm.get("subtitle", "")),
                    date=pub_date,
                    revised_at=str(fm.get("revised_at", pub_date)),
                    lang=str(fm.get("lang", "en")),
                    article_type=str(fm.get("article_type", "research-note")),
                    evidence_status=str(fm.get("evidence_status", "exploratory-draft")),
                    body_markdown=body_md,
                    series=str(fm.get("series") or ""),
                    prerequisites=str(fm.get("prerequisites") or ""),
                    conventions=str(fm.get("conventions") or ""),
                    source_links=src_links,
                    notebook_path=nb_path,
                )
            )
        return tuple(posts)

    def load_aux_page_source(self, rel_qmd_path: str) -> tuple[dict[str, Any], str]:
        return parse_qmd_file(self._site_root / rel_qmd_path)

    def load_seminar_tracks(self) -> tuple[SeminarTrack, ...]:
        tracks_path = self._data_dir / "seminars_tracks.yml"
        if not tracks_path.exists():
            return ()
        raw = yaml.safe_load(tracks_path.read_text(encoding="utf-8")) or {}
        tracks: list[SeminarTrack] = []
        for item in raw.get("tracks", []):
            tracks.append(
                SeminarTrack(
                    track_id=str(item["id"]),
                    title=str(item["title"]),
                    order=int(item.get("order", 100)),
                    visible=bool(item.get("visible", False)),
                    summary=str(item.get("summary", "")),
                    accent=str(item.get("accent", "navy")),
                    scope_note=str(item.get("scope_note", "")),
                    code_prefix=str(item.get("code_prefix", "")),
                )
            )
        return tuple(tracks)

    def load_seminar_sequences(self) -> tuple[SeminarSequence, ...]:
        tracks_path = self._data_dir / "seminars_tracks.yml"
        if not tracks_path.exists():
            return ()
        raw = yaml.safe_load(tracks_path.read_text(encoding="utf-8")) or {}
        sequences: list[SeminarSequence] = []
        for item in raw.get("sequences", []):
            sequences.append(
                SeminarSequence(
                    sequence_id=str(item["id"]),
                    track_id=str(item.get("track_id", "")),
                    title=str(item["title"]),
                    summary=str(item.get("summary", "")),
                    order=int(item.get("order", 100)),
                )
            )
        return tuple(sequences)

    def load_glossary(self) -> tuple[GlossaryEntry, ...]:
        path = self._data_dir / "glossary.yml"
        if not path.is_file():
            return ()
        raw_text = path.read_text(encoding="utf-8")
        raw = yaml.safe_load(raw_text) or {}
        entries: list[GlossaryEntry] = []
        for item in raw.get("terms", []):
            entries.append(
                GlossaryEntry(
                    term_id=str(item["id"]),
                    term=str(item["term"]),
                    symbol=str(item.get("symbol", "")),
                    definition=str(item.get("definition", "")),
                    wiki_slug=str(item.get("wiki_slug", "")),
                    match_tags=tuple(str(t) for t in (item.get("match_tags") or [])),
                    planned_wiki_slug=str(item.get("planned_wiki_slug", "")),
                )
            )
        return tuple(entries)

    def _resolve_updated_display(self, path: Path, raw_revised_at: str) -> str:
        clean = raw_revised_at.strip()
        if re.search(r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}", clean):
            return clean
        try:
            proc = subprocess.run(
                [
                    "git",
                    "--no-optional-locks",
                    "-C",
                    str(path.parent),
                    "log",
                    "-1",
                    "--format=%cd",
                    "--date=format:%Y-%m-%d %H:%M %z",
                    "--",
                    path.name,
                ],
                text=True,
                capture_output=True,
                check=False,
                timeout=5,
            )
            out = proc.stdout.strip()
            if proc.returncode == 0 and out:
                m = re.match(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}) ([+-])(\d{2})(\d{2})$", out)
                if m:
                    base, sign, hh, mm = m.groups()
                    if hh == "00" and mm == "00":
                        return f"{base} UTC"
                    tz = f"UTC{sign}{int(hh)}" if mm == "00" else f"UTC{sign}{int(hh)}:{mm}"
                    return f"{base} {tz}"
                return out
        except (OSError, subprocess.SubprocessError):
            pass
        tz_brt = dt.timezone(dt.timedelta(hours=-3))
        stamp = dt.datetime.fromtimestamp(path.stat().st_mtime, tz=tz_brt)
        return stamp.strftime("%Y-%m-%d %H:%M UTC-3")

    def load_seminar_modules(self) -> tuple[SeminarModule, ...]:
        root = self._content_dir / "seminars"
        if not root.is_dir():
            return ()
        modules: list[SeminarModule] = []
        for track_dir in sorted(p for p in root.iterdir() if p.is_dir()):
            for md_path in sorted(track_dir.glob("*.md")):
                modules.append(
                    self._parse_seminar_module(md_path, default_track_id=track_dir.name, from_private_vault=False)
                )
        return tuple(modules)

    def load_vault_seminar_modules(self, vault_dir: Path) -> tuple[SeminarModule, ...]:
        """Load quarantined seminar modules from the separate private embargo vault (local preview only)."""
        root = vault_dir / "seminars"
        if not root.is_dir():
            return ()
        modules: list[SeminarModule] = []
        for track_dir in sorted(p for p in root.iterdir() if p.is_dir()):
            for md_path in sorted(track_dir.glob("*.md")):
                modules.append(
                    self._parse_seminar_module(md_path, default_track_id=track_dir.name, from_private_vault=True)
                )
        return tuple(modules)

    def _parse_videos(self, fm: dict[str, Any]) -> tuple[VideoEmbed, ...]:
        return tuple(
            VideoEmbed(
                src=str(v["src"]),
                poster=str(v["poster"]),
                alt=str(v["alt"]),
                caption=str(v.get("caption", "")),
                width=int(v.get("width", 1280)),
                height=int(v.get("height", 840)),
                video_id=str(v.get("id") or v.get("video_id") or ""),
            )
            for v in (fm.get("videos") or [])
        )

    def _parse_seminar_module(
        self,
        path: Path,
        *,
        default_track_id: str,
        from_private_vault: bool = False,
    ) -> SeminarModule:
        fm, body_md, sha = self._parse_frontmatter(path)
        tags = tuple(str(t) for t in (fm.get("tags") or []))
        keywords = tuple(str(k) for k in (fm.get("keywords") or []))
        related = tuple(str(r) for r in (fm.get("related_modules") or []))
        glossary_terms = tuple(str(g) for g in (fm.get("glossary_terms") or []))
        src_links = tuple(
            (str(s.get("label", s["url"])), str(s["url"]))
            for s in (fm.get("source_links") or [])
            if isinstance(s, dict) and s.get("url")
        )
        raw_revised = str(fm.get("revised_at", ""))
        source_rel = (
            f"vault/seminars/{default_track_id}/{path.name}"
            if from_private_vault
            else str(path.relative_to(self._site_root))
        )
        return SeminarModule(
            module_id=str(fm.get("id", path.stem)),
            track_id=str(fm.get("track_id", default_track_id)),
            title=str(fm["title"]),
            subtitle=str(fm.get("subtitle", "")),
            order=int(fm.get("order", 100)),
            visible=bool(fm.get("visible", False)),
            module_mode=str(fm.get("module_mode", "standalone")),
            summary=str(fm.get("summary", "")),
            body_markdown=body_md,
            source_path=source_rel,
            sha256=sha,
            topic_code=str(fm.get("topic_code", "")),
            sequence_group=str(fm.get("sequence_group", "")),
            sequence_title=str(fm.get("sequence_title", "")),
            sequence_index=int(fm.get("sequence_index", 0)),
            sequence_total=int(fm.get("sequence_total", 0)),
            prerequisites=str(fm.get("prerequisites", "")),
            conventions=str(fm.get("conventions", "")),
            evidence_status=str(fm.get("evidence_status", "expository-synthesis")),
            revised_at=raw_revised,
            updated_display=self._resolve_updated_display(path, raw_revised),
            glossary_terms=glossary_terms,
            tags=tags,
            keywords=keywords,
            figures=self._parse_figures(fm),
            videos=self._parse_videos(fm),
            related_modules=related,
            pdf_url=str(fm.get("pdf_url", "")),
            external_url=str(fm.get("external_url", "")),
            source_links=src_links,
            legacy_redirect_from=str(fm.get("legacy_redirect_from", "")),
            lang=str(fm.get("lang", "en")),
            embargo_status=str(fm.get("embargo_status", "quarantined" if from_private_vault else "published")),
            publish_after=str(fm.get("publish_after", "")),
            from_private_vault=from_private_vault,
        )

    def _parse_frontmatter(self, path: Path) -> tuple[dict[str, Any], str, str]:
        raw_bytes = path.read_bytes()
        sha = hashlib.sha256(raw_bytes).hexdigest()
        raw_text = raw_bytes.decode("utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw_text, flags=re.DOTALL)
        if not m:
            raise ContractViolationError(f"Modular file {path} is missing YAML frontmatter (--- ... ---).")
        fm_clean = re.sub(r'(?<!\\)\\(?![\\"])', r"\\\\", m.group(1))
        fm = yaml.safe_load(fm_clean) or {}
        body_md = m.group(2).strip()
        require_privacy_hygiene(body_md, context=str(path))
        return fm, body_md, sha

    def _parse_figures(self, fm: dict[str, Any]) -> tuple[MarginFigure, ...]:
        return tuple(
            MarginFigure(
                src=str(f["src"]),
                alt=str(f["alt"]),
                caption=str(f.get("caption", "")),
                kind=str(f.get("kind", "flagship")),
                max_width=str(f.get("max_width", "100%")),
                placement=str(f.get("placement", "margin")),
                figure_id=str(f.get("id") or f.get("figure_id") or ""),
            )
            for f in (fm.get("figures") or [])
        )

    def _parse_section_file(self, path: Path) -> ContentSection:
        fm, body_md, sha = self._parse_frontmatter(path)
        notes = tuple(
            MarginNote(
                pill_text=str(n["pill"]),
                body_text=str(n["body"]),
                pill_tone=str(n.get("tone", "neutral")),
                element_id=str(n.get("id", "")),
            )
            for n in (fm.get("margin_notes") or [])
        )
        dir_rows = tuple(
            DirectoryRow(
                label=str(r["label"]),
                href=str(r["href"]),
                description_text=str(r["description"]),
            )
            for r in (fm.get("directory_rows") or [])
        )
        return ContentSection(
            section_id=str(fm.get("id", path.stem)),
            title=str(fm.get("title", "")),
            order=int(fm.get("order", 100)),
            visible=bool(fm.get("visible", True)),
            body_markdown=body_md,
            source_path=str(path.relative_to(self._site_root)),
            sha256=sha,
            publication_id=str(fm["publication_id"]) if fm.get("publication_id") else None,
            citation_line_text=str(fm["citation_line"]) if fm.get("citation_line") else None,
            figures=self._parse_figures(fm),
            margin_notes=notes,
            directory_rows=dir_rows,
            include_theses_list=bool(fm.get("include_theses_list", False)),
            include_education_table=bool(fm.get("include_education_table", False)),
            include_external_references=bool(fm.get("include_external_references", False)),
            include_notes_archive=bool(fm.get("include_notes_archive", False)),
            accent=str(fm.get("accent", "")),
        )

    def _parse_feed_file(self, path: Path, *, from_private_vault: bool = False) -> FeedNode:
        fm, body_md, sha = self._parse_frontmatter(path)
        tags = tuple(str(t) for t in (fm.get("tags") or []))
        keywords = tuple(str(k) for k in (fm.get("keywords") or []))
        src_links = tuple(
            (str(s.get("label", s["url"])), str(s["url"]))
            for s in (fm.get("source_links") or [])
            if isinstance(s, dict) and s.get("url")
        )
        pub_date = str(fm.get("date", "2026-11"))
        source_rel = str(path.name if from_private_vault else path.relative_to(self._site_root))
        return FeedNode(
            node_id=str(fm.get("id", path.stem)),
            title=str(fm["title"]),
            subtitle=str(fm.get("subtitle", "")),
            date=pub_date,
            order=int(fm.get("order", 100)),
            visible=bool(fm.get("visible", True)),
            kind=str(fm.get("kind", "note")),
            tags=tags,
            summary=str(fm.get("summary", "")),
            body_markdown=body_md,
            source_path=source_rel,
            sha256=sha,
            target_href=str(fm.get("target_href", "")),
            external_url=str(fm.get("external_url", "")),
            figures=self._parse_figures(fm),
            lang=str(fm.get("lang", "en")),
            keywords=keywords,
            evidence_status=str(fm.get("evidence_status", "verified-note")),
            revised_at=str(fm.get("revised_at", pub_date)),
            series=str(fm.get("series", "")),
            prerequisites=str(fm.get("prerequisites", "")),
            conventions=str(fm.get("conventions", "")),
            source_links=src_links,
            event_date=str(fm.get("event_date", "")),
            publish_after=str(fm.get("publish_after", "")),
            embargo_days=int(fm.get("embargo_days", 0)),
            embargo_status=str(fm.get("embargo_status", "quarantined" if from_private_vault else "published")),
            domain=str(fm.get("domain", "")),
            thread_id=str(fm.get("thread_id", "")),
            from_private_vault=from_private_vault,
            topic_code=str(fm.get("topic_code", "")),
        )
