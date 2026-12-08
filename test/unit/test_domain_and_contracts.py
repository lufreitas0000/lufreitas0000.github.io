from __future__ import annotations

import unittest

from web_engine.domain.contracts import (
    ContractViolationError,
    require_privacy_hygiene,
    require_unique_feed_ids,
    require_unique_seminar_ids,
    require_valid_feed_node,
    require_valid_section,
    require_valid_seminar_module,
    require_valid_seminar_track,
)
from web_engine.domain.models import (
    ContentSection,
    FeedNode,
    MarginFigure,
    PublicationRecord,
    SeminarModule,
    SeminarTrack,
    VideoEmbed,
)


def _sample_feed_node(**overrides: object) -> FeedNode:
    base = dict(
        node_id="sample-note",
        title="Sample Note",
        subtitle="Subtitle",
        date="2026-11",
        order=10,
        visible=True,
        kind="note",
        tags=("kitaev-model",),
        summary="A concise summary.",
        body_markdown="Body text.",
        source_path="content/feed/01.md",
        sha256="abc",
    )
    base.update(overrides)
    return FeedNode(**base)  # type: ignore[arg-type]


class TestDomainAndContracts(unittest.TestCase):
    def test_valid_feed_node_passes(self) -> None:
        node = _sample_feed_node(keywords=("majorana", "vortex"))
        self.assertEqual(require_valid_feed_node(node).node_id, "sample-note")
        concept = _sample_feed_node(node_id="sample-concept", kind="concept", date="2026-12-06")
        self.assertEqual(require_valid_feed_node(concept).kind, "concept")

    def test_invalid_feed_node_id_rejected(self) -> None:
        with self.assertRaises(ContractViolationError):
            require_valid_feed_node(_sample_feed_node(node_id="Bad Id!"))

    def test_invalid_feed_date_rejected(self) -> None:
        with self.assertRaises(ContractViolationError):
            require_valid_feed_node(_sample_feed_node(date="Nov 2026"))

    def test_invalid_feed_kind_rejected(self) -> None:
        with self.assertRaises(ContractViolationError):
            require_valid_feed_node(_sample_feed_node(kind="blog-spam"))

    def test_duplicate_feed_ids_rejected(self) -> None:
        n1 = _sample_feed_node(node_id="dup")
        n2 = _sample_feed_node(node_id="dup", order=20)
        with self.assertRaises(ContractViolationError):
            require_unique_feed_ids((n1, n2))

    def test_privacy_hygiene_blocks_private_emails_and_tokens(self) -> None:
        for bad in ("physics.freitas@gmail.com", "lucas.rodrigues@fisica.ufrn.br", "IMPA_ENROLMENT_HISTORY_PRIVATE"):
            with self.assertRaises(ContractViolationError):
                require_privacy_hygiene(f"contact: {bad}", context="unit-test")

    def test_section_unknown_publication_rejected(self) -> None:
        sec = ContentSection(
            section_id="sec-1",
            title="Title",
            order=10,
            visible=True,
            body_markdown="Body",
            source_path="content/research/01.md",
            sha256="abc",
            publication_id="missing_pub",
        )
        known = {
            "p1": PublicationRecord("p1", "T", "A", "PRB", "1", 2024, "10.1", "https://doi.org/10.1")
        }
        with self.assertRaises(ContractViolationError):
            require_valid_section(sec, known_publications=known)

    def test_figure_placement_contract_accepts_fullwidth_and_rejects_unknown(self) -> None:
        for placement in ("margin", "fullwidth", "fullwidth-bottom"):
            fig = MarginFigure(src="../../assets/img/x.svg", alt="Diagram", kind="labeled-svg", placement=placement)
            node = _sample_feed_node(figures=(fig,))
            self.assertEqual(require_valid_feed_node(node).figures[0].placement, placement)
        bad_fig = MarginFigure(src="../../assets/img/x.svg", alt="Diagram", kind="labeled-svg", placement="floating-invalid")
        with self.assertRaises(ContractViolationError):
            require_valid_feed_node(_sample_feed_node(figures=(bad_fig,)))

    def test_seminar_track_and_module_contracts(self) -> None:
        track = SeminarTrack(
            track_id="non-integrable-kitaev-layer",
            title="Generic Non-Integrable Kitaev Layer",
            order=10,
            visible=True,
            summary="Mean-field and fixed-point dynamics.",
            accent="navy",
        )
        self.assertEqual(require_valid_seminar_track(track).track_id, "non-integrable-kitaev-layer")

        bad_accent = SeminarTrack("t", "T", 10, True, "S", accent="neon-green")
        with self.assertRaises(ContractViolationError):
            require_valid_seminar_track(bad_accent)

        standalone = SeminarModule(
            module_id="fp-dynamics",
            track_id="non-integrable-kitaev-layer",
            title="Fixed-Point Dynamics",
            subtitle="",
            order=10,
            visible=True,
            module_mode="standalone",
            summary="Constructive proofs and videos.",
            body_markdown="Prose body.",
            source_path="content/seminars/non-integrable-kitaev-layer/01.md",
            sha256="0",
            videos=(VideoEmbed(src="../../assets/video/a.mp4", poster="../../assets/video/a.png", alt="Demo"),),
        )
        tracks_out, mods_out = require_unique_seminar_ids((track,), (standalone,))
        self.assertEqual(len(tracks_out), 1)
        self.assertEqual(mods_out[0].module_id, "fp-dynamics")

        # Sequence without sequence_group or valid index rejected
        bad_seq = SeminarModule(
            module_id="bad-seq",
            track_id="non-integrable-kitaev-layer",
            title="Bad Seq",
            subtitle="",
            order=20,
            visible=True,
            module_mode="sequence",
            summary="Missing group.",
            body_markdown="Body.",
            source_path="content/seminars/non-integrable-kitaev-layer/02.md",
            sha256="0",
        )
        with self.assertRaises(ContractViolationError):
            require_valid_seminar_module(bad_seq, frozenset({"non-integrable-kitaev-layer"}))

        # Private Drive URL strictly forbidden in public seminar modules
        bad_drive = SeminarModule(
            module_id="leak",
            track_id="non-integrable-kitaev-layer",
            title="Leak",
            subtitle="",
            order=30,
            visible=True,
            module_mode="standalone",
            summary="Has private link.",
            body_markdown="Body.",
            source_path="content/seminars/non-integrable-kitaev-layer/03.md",
            sha256="0",
            pdf_url="https://drive.google.com/file/d/abc/view",
        )
        with self.assertRaises(ContractViolationError):
            require_valid_seminar_module(bad_drive, frozenset({"non-integrable-kitaev-layer"}))

    def test_shorten_ref_label_and_glossary_wiki_integrity(self) -> None:
        from pathlib import Path

        from web_engine.infra.markdown_repo import FileSystemContentRepository
        from web_engine.infra.seminar_renderer import _shorten_ref_label

        cases = {
            "Kitaev (2006), Ann. Phys. 321, 2": "Kitaev 2006 (Ann. Phys.)",
            "Chen, Pereira & Balents (2010), Phys. Rev. B 82, 174440": "Chen et al. 2010 (PRB)",
            "Schaden & Reuther (2023), Phys. Rev. Research 5, 023067": "Schaden & Reuther 2023 (PRR)",
            "Jackeli & Khaliullin, Phys. Rev. Lett. 102, 017205 (2009)": "Jackeli & Khaliullin 2009 (PRL)",
            "Aasen et al., Phys. Rev. X 10, 031014 (2020)": "Aasen et al. 2020 (PRX)",
            "Freitas, Bauer, Egger & Pereira, npj Quantum Materials 9, 33 (2024)": "Freitas et al. 2024 (npj QM)",
            "kitaev-mf repository": "kitaev-mf repository",
        }
        for raw_label, expected in cases.items():
            self.assertEqual(_shorten_ref_label(raw_label), expected)

        repo = FileSystemContentRepository(Path(__file__).resolve().parents[2] / "site")
        glossary = repo.load_glossary()
        self.assertGreaterEqual(len(glossary), 16)
        feed_ids = {n.node_id for n in repo.load_feed_nodes()}
        for entry in glossary:
            if entry.wiki_slug:
                self.assertIn(
                    entry.wiki_slug,
                    feed_ids,
                    f"Glossary term {entry.term_id!r} points to missing Wiki feed slug {entry.wiki_slug!r}",
                )


if __name__ == "__main__":
    unittest.main()
