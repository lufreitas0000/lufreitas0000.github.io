"""Design-by-Contract pure validators for domain models and privacy hygiene."""

from __future__ import annotations

import re
from typing import Iterable

from .models import (
    ContentSection,
    FeedNode,
    PageSpec,
    PublicationRecord,
    SeminarModule,
    SeminarTrack,
)


class ContractViolationError(ValueError):
    """Raised when a domain invariant, epistemic rule, or privacy contract is violated."""


class EmbargoLeakError(ContractViolationError):
    """Raised fail-closed when an embargoed or private-vault item enters a public build."""


FORBIDDEN_PRIVATE_TOKENS: tuple[str, ...] = (
    "physics.freitas@gmail.com",
    "lucas.rodrigues@fisica.ufrn.br",
    "lucas.freitas@fisica.ufrn.br",
    "lu.rdf@fisica.ufrn.br",
    "CPF",
    "RG:",
    "IMPA_ENROLMENT_HISTORY_PRIVATE",
    "MASTER_PROFILE_PRIVATE",
)

ALLOWED_FEED_KINDS: frozenset[str] = frozenset(
    {"note", "expository-note", "concept", "thesis-chapter", "reading", "series", "project", "video", "daily-log"}
)

ALLOWED_DOMAINS: frozenset[str] = frozenset(
    {"", "qsl", "qmb", "qft", "abstract-gov", "general"}
)

ALLOWED_EMBARGO_STATUSES: frozenset[str] = frozenset(
    {"published", "quarantined", "hold_for_owner", "ready_to_promote"}
)

ALLOWED_EVIDENCE_STATUSES: frozenset[str] = frozenset(
    {"verified-note", "exploratory-draft", "expository-synthesis", "obstructed-or-refuted"}
)

ALLOWED_MODULE_MODES: frozenset[str] = frozenset({"standalone", "sequence"})

ALLOWED_TRACK_ACCENTS: frozenset[str] = frozenset(
    {"sage", "sky", "indigo", "ochre", "rose", "navy", "teal", "crimson"}
)

FIGURE_ID_RE: re.Pattern[str] = re.compile(r"^[A-Z0-9][A-Z0-9-]*$")

PRIVATE_OR_LOCAL_URL_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"drive\.google\.com", re.IGNORECASE),
    re.compile(r"docs\.google\.com", re.IGNORECASE),
    re.compile(r"file://", re.IGNORECASE),
    re.compile(r"/home/lu/", re.IGNORECASE),
    re.compile(r"github\.com/lufreitas0000/projects-hub\b", re.IGNORECASE),
    re.compile(
        r"github\.com/lufreitas0000/(?:ksl-sc-bilayer|quadrupolar-ksl-sc|kitaev-lateral-junction|"
        r"kitaev-walk-geometry|kitaev-numerics|kitaev-coherent-spectroscopy|"
        r"qsl-microscopic-models|kitaev-derivation-spin32|qsl-seminars-and-courses|seminars-and-courses)\b",
        re.IGNORECASE,
    ),
)


def require_public_release_url_only(text: str, context: str = "") -> None:
    """Fail closed if private Google Drive, Hub, local filesystem, or private QSL repo URLs appear."""
    for pat in PRIVATE_OR_LOCAL_URL_PATTERNS:
        m = pat.search(text)
        if m:
            raise ContractViolationError(
                f"Private or non-public URL/path ({m.group(0)!r}) forbidden in public website content ({context})."
            )


def require_privacy_hygiene(text: str, context: str = "") -> None:
    """Verifies that retired emails and private identifiers never appear in public content."""
    lower = text.lower()
    for token in FORBIDDEN_PRIVATE_TOKENS:
        if token.lower() in lower:
            raise ContractViolationError(f"Privacy contract violation ({token!r}) detected in {context}.")


def require_valid_section(
    section: ContentSection,
    known_publications: dict[str, PublicationRecord] | None = None,
) -> ContentSection:
    """Validates structural and epistemic contracts on a single ContentSection."""
    if not section.section_id or not re.match(r"^[a-z0-9][a-z0-9_-]*$", section.section_id):
        raise ContractViolationError(
            f"Invalid section_id {section.section_id!r} in {section.source_path}: must be lowercase alphanumeric/hyphen."
        )
    if not isinstance(section.order, int):
        raise ContractViolationError(f"Section {section.section_id!r} order must be an integer.")
    if not isinstance(section.visible, bool):
        raise ContractViolationError(f"Section {section.section_id!r} visible flag must be a boolean.")
    if section.visible and not (
        section.body_markdown.strip()
        or section.directory_rows
        or section.include_theses_list
        or section.include_education_table
    ):
        raise ContractViolationError(f"Visible section {section.section_id!r} cannot have empty content.")
    if section.publication_id and known_publications is not None:
        if section.publication_id not in known_publications:
            raise ContractViolationError(
                f"Section {section.section_id!r} references unknown publication_id {section.publication_id!r}."
            )
    for fig in section.figures:
        if not fig.src or not fig.alt:
            raise ContractViolationError(
                f"Section {section.section_id!r} has a figure missing required src or alt text."
            )
        if fig.placement not in {"margin", "fullwidth", "fullwidth-bottom"}:
            raise ContractViolationError(
                f"Section {section.section_id!r} has invalid figure placement {fig.placement!r}."
            )
        if fig.figure_id and not FIGURE_ID_RE.match(fig.figure_id):
            raise ContractViolationError(
                f"Section {section.section_id!r} has invalid figure_id {fig.figure_id!r}: expected ^[A-Z0-9][A-Z0-9-]*$."
            )
    require_privacy_hygiene(section.body_markdown, context=section.source_path)
    return section


def require_valid_feed_node(node: FeedNode) -> FeedNode:
    """Validates structural, metadata, and privacy contracts on a Unified Feed node."""
    if not node.node_id or not re.match(r"^[a-z0-9][a-z0-9_-]*$", node.node_id):
        raise ContractViolationError(
            f"Invalid feed node_id {node.node_id!r} in {node.source_path}: must be lowercase alphanumeric/hyphen."
        )
    if not re.match(r"^\d{4}-\d{2}(-\d{2})?$", node.date):
        raise ContractViolationError(
            f"Invalid feed date {node.date!r} in {node.source_path}: expected YYYY-MM or YYYY-MM-DD."
        )
    if node.kind not in ALLOWED_FEED_KINDS:
        raise ContractViolationError(
            f"Invalid feed kind {node.kind!r} in {node.source_path}: expected one of {sorted(ALLOWED_FEED_KINDS)}."
        )
    if node.evidence_status not in ALLOWED_EVIDENCE_STATUSES:
        raise ContractViolationError(
            f"Invalid evidence_status {node.evidence_status!r} in {node.source_path}."
        )
    if node.visible and (not node.title.strip() or not node.summary.strip()):
        raise ContractViolationError(f"Visible feed node {node.node_id!r} requires non-empty title and summary.")
    for fig in node.figures:
        if not fig.src or not fig.alt:
            raise ContractViolationError(
                f"Feed node {node.node_id!r} has a figure missing required src or alt text."
            )
        if fig.placement not in {"margin", "fullwidth", "fullwidth-bottom"}:
            raise ContractViolationError(
                f"Feed node {node.node_id!r} has invalid figure placement {fig.placement!r}."
            )
        if fig.figure_id and not FIGURE_ID_RE.match(fig.figure_id):
            raise ContractViolationError(
                f"Feed node {node.node_id!r} has invalid figure_id {fig.figure_id!r}: expected ^[A-Z0-9][A-Z0-9-]*$."
            )
    combined = " ".join(
        [
            node.title,
            node.subtitle,
            node.summary,
            node.body_markdown,
            node.external_url,
            " ".join(url for _, url in node.source_links),
            " ".join(node.tags),
            " ".join(node.keywords),
        ]
    )
    require_privacy_hygiene(combined, context=node.source_path)
    if node.visible:
        require_public_release_url_only(combined, context=node.source_path)
    else:
        url_fields = " ".join([node.external_url, *(url for _, url in node.source_links)])
        require_public_release_url_only(url_fields, context=node.source_path)
    if node.domain not in ALLOWED_DOMAINS:
        raise ContractViolationError(
            f"Invalid feed domain {node.domain!r} in {node.source_path}: expected one of {sorted(ALLOWED_DOMAINS)}."
        )
    if node.embargo_status not in ALLOWED_EMBARGO_STATUSES:
        raise ContractViolationError(
            f"Invalid embargo_status {node.embargo_status!r} in {node.source_path}."
        )
    if node.embargo_days < 0:
        raise ContractViolationError(f"Negative embargo_days ({node.embargo_days}) in {node.source_path}.")
    for field_name, date_val in (("event_date", node.event_date), ("publish_after", node.publish_after)):
        if date_val and not re.match(r"^\d{4}-\d{2}-\d{2}$", date_val):
            raise ContractViolationError(
                f"Invalid {field_name} {date_val!r} in {node.source_path}: expected YYYY-MM-DD."
            )
    return node


def require_embargo_cleared(
    node: FeedNode,
    as_of_iso: str,
    *,
    allow_embargoed_preview: bool = False,
) -> FeedNode:
    """Fail-closed guard preventing quarantined or future-embargoed posts from entering public builds."""
    if allow_embargoed_preview:
        return node
    if node.from_private_vault:
        raise EmbargoLeakError(
            f"Private vault post {node.node_id!r} ({node.source_path}) cannot enter a public build."
        )
    if node.embargo_status in {"quarantined", "hold_for_owner"}:
        raise EmbargoLeakError(
            f"Embargoed post {node.node_id!r} ({node.source_path}) has embargo_status={node.embargo_status!r}."
        )
    if node.publish_after and node.publish_after > as_of_iso:
        raise EmbargoLeakError(
            f"Post {node.node_id!r} ({node.source_path}) is embargoed until {node.publish_after} (today={as_of_iso})."
        )
    return node


def require_seminar_embargo_cleared(
    module: SeminarModule,
    as_of_iso: str,
    *,
    allow_embargoed_preview: bool = False,
) -> SeminarModule:
    """Fail-closed guard preventing quarantined or vault seminar modules from entering public builds."""
    if allow_embargoed_preview:
        return module
    if module.from_private_vault:
        raise EmbargoLeakError(
            f"Private vault seminar module {module.module_id!r} ({module.source_path}) cannot enter a public build."
        )
    if module.embargo_status in {"quarantined", "hold_for_owner"}:
        raise EmbargoLeakError(
            f"Embargoed seminar module {module.module_id!r} ({module.source_path}) has embargo_status={module.embargo_status!r}."
        )
    if module.publish_after and module.publish_after > as_of_iso:
        raise EmbargoLeakError(
            f"Seminar module {module.module_id!r} ({module.source_path}) is embargoed until {module.publish_after} (today={as_of_iso})."
        )
    return module


def require_unique_feed_ids(nodes: Iterable[FeedNode]) -> tuple[FeedNode, ...]:
    """Ensures all FeedNode entries have unique node_id values."""
    items = tuple(nodes)
    seen: set[str] = set()
    for n in items:
        if n.node_id in seen:
            raise ContractViolationError(f"Duplicate feed node_id {n.node_id!r}.")
        seen.add(n.node_id)
    return items


def require_unique_ids_and_orders(sections: Iterable[ContentSection], page_id: str) -> tuple[ContentSection, ...]:
    """Ensures no two sections in the same page share a section_id or order key."""
    sec_tuple = tuple(sections)
    seen_ids: set[str] = set()
    seen_orders: set[int] = set()
    for s in sec_tuple:
        if s.section_id in seen_ids:
            raise ContractViolationError(f"Duplicate section_id {s.section_id!r} in page {page_id!r}.")
        if s.order in seen_orders:
            raise ContractViolationError(f"Duplicate section order {s.order} in page {page_id!r} ({s.section_id!r}).")
        seen_ids.add(s.section_id)
        seen_orders.add(s.order)
    return sec_tuple


def require_valid_page(page: PageSpec) -> PageSpec:
    """Validates page-level contracts."""
    if not page.page_id or not page.output_rel_path:
        raise ContractViolationError("PageSpec must define non-empty page_id and output_rel_path.")
    require_unique_ids_and_orders(page.sections, page.page_id)
    return page


def require_valid_seminar_track(track: SeminarTrack) -> SeminarTrack:
    """Validates structural, visual-accent, and privacy contracts on a SeminarTrack."""
    if not track.track_id or not re.match(r"^[a-z0-9][a-z0-9_-]*$", track.track_id):
        raise ContractViolationError(f"Invalid track_id {track.track_id!r}: must be lowercase alphanumeric/hyphen.")
    if not isinstance(track.order, int):
        raise ContractViolationError(f"Track {track.track_id!r} order must be an integer.")
    if not isinstance(track.visible, bool):
        raise ContractViolationError(f"Track {track.track_id!r} visible flag must be a boolean.")
    if track.accent not in ALLOWED_TRACK_ACCENTS:
        raise ContractViolationError(
            f"Track {track.track_id!r} has invalid accent {track.accent!r}: expected one of {sorted(ALLOWED_TRACK_ACCENTS)}."
        )
    if not track.title.strip() or not track.summary.strip():
        raise ContractViolationError(f"Track {track.track_id!r} requires non-empty title and summary.")
    require_privacy_hygiene(f"{track.title} {track.summary} {track.scope_note}", context=f"track:{track.track_id}")
    return track


def require_valid_seminar_module(
    module: SeminarModule,
    known_track_ids: frozenset[str],
) -> SeminarModule:
    """Validates structural, dependency-mode, media, and privacy contracts on a SeminarModule."""
    if not module.module_id or not re.match(r"^[a-z0-9][a-z0-9_-]*$", module.module_id):
        raise ContractViolationError(
            f"Invalid module_id {module.module_id!r} in {module.source_path}: must be lowercase alphanumeric/hyphen."
        )
    if module.track_id not in known_track_ids:
        raise ContractViolationError(
            f"Seminar module {module.module_id!r} references unknown track_id {module.track_id!r}."
        )
    if module.module_mode not in ALLOWED_MODULE_MODES:
        raise ContractViolationError(
            f"Seminar module {module.module_id!r} has invalid module_mode {module.module_mode!r}."
        )
    if module.evidence_status not in ALLOWED_EVIDENCE_STATUSES:
        raise ContractViolationError(
            f"Seminar module {module.module_id!r} has invalid evidence_status {module.evidence_status!r}."
        )
    if module.embargo_status not in ALLOWED_EMBARGO_STATUSES:
        raise ContractViolationError(
            f"Seminar module {module.module_id!r} has invalid embargo_status {module.embargo_status!r}."
        )
    if module.publish_after and not re.match(r"^\d{4}-\d{2}-\d{2}$", module.publish_after):
        raise ContractViolationError(
            f"Seminar module {module.module_id!r} has invalid publish_after {module.publish_after!r}: expected YYYY-MM-DD."
        )
    if module.module_mode == "sequence":
        if not module.sequence_group.strip():
            raise ContractViolationError(
                f"Sequence module {module.module_id!r} must declare a non-empty sequence_group."
            )
        if module.sequence_total < 2 or not (1 <= module.sequence_index <= module.sequence_total):
            raise ContractViolationError(
                f"Sequence module {module.module_id!r} has invalid index {module.sequence_index}/{module.sequence_total}."
            )
    if module.visible and (not module.title.strip() or not module.summary.strip()):
        raise ContractViolationError(f"Visible seminar module {module.module_id!r} requires non-empty title and summary.")
    if module.visible and not module.external_url and not module.body_markdown.strip():
        raise ContractViolationError(
            f"Visible seminar module {module.module_id!r} must provide body_markdown or external_url."
        )
    for fig in module.figures:
        if not fig.src or not fig.alt:
            raise ContractViolationError(f"Seminar module {module.module_id!r} has figure missing src or alt.")
        if fig.placement not in {"margin", "fullwidth", "fullwidth-bottom"}:
            raise ContractViolationError(
                f"Seminar module {module.module_id!r} has invalid figure placement {fig.placement!r}."
            )
        if fig.figure_id and not FIGURE_ID_RE.match(fig.figure_id):
            raise ContractViolationError(
                f"Seminar module {module.module_id!r} has invalid figure_id {fig.figure_id!r}: expected ^[A-Z0-9][A-Z0-9-]*$."
            )
    for vid in module.videos:
        if not vid.src or not vid.poster or not vid.alt:
            raise ContractViolationError(
                f"Seminar module {module.module_id!r} has video missing required src, poster, or alt."
            )
        if vid.video_id and not FIGURE_ID_RE.match(vid.video_id):
            raise ContractViolationError(
                f"Seminar module {module.module_id!r} has invalid video_id {vid.video_id!r}: expected ^[A-Z0-9][A-Z0-9-]*$."
            )
    combined = " ".join(
        [
            module.title,
            module.subtitle,
            module.summary,
            module.body_markdown,
            module.prerequisites,
            module.conventions,
            module.pdf_url,
            module.external_url,
            " ".join(module.tags),
            " ".join(module.keywords),
            " ".join(url for _, url in module.source_links),
        ]
    )
    require_privacy_hygiene(combined, context=module.source_path)
    if module.visible:
        require_public_release_url_only(combined, context=f"{module.module_id} ({module.source_path})")
    else:
        url_fields = " ".join([module.pdf_url, module.external_url, *(url for _, url in module.source_links)])
        require_public_release_url_only(url_fields, context=f"{module.module_id} ({module.source_path})")
    return module


def require_unique_seminar_ids(
    tracks: Iterable[SeminarTrack],
    modules: Iterable[SeminarModule],
) -> tuple[tuple[SeminarTrack, ...], tuple[SeminarModule, ...]]:
    """Ensures unique track_id and module_id across all Notes entries."""
    track_tuple = tuple(tracks)
    seen_tracks: set[str] = set()
    for t in track_tuple:
        require_valid_seminar_track(t)
        if t.track_id in seen_tracks:
            raise ContractViolationError(f"Duplicate seminar track_id {t.track_id!r}.")
        seen_tracks.add(t.track_id)

    known_tracks = frozenset(seen_tracks)
    mod_tuple = tuple(modules)
    seen_mods: set[str] = set()
    for m in mod_tuple:
        require_valid_seminar_module(m, known_tracks)
        if m.module_id in seen_mods:
            raise ContractViolationError(f"Duplicate seminar module_id {m.module_id!r}.")
        seen_mods.add(m.module_id)

    return track_tuple, mod_tuple
