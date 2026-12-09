"""Unit and regression tests for daily-log feed kind, fail-closed embargo guard, and vault promoter."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
for p in (REPO_ROOT / "src", REPO_ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from web_engine.domain.contracts import (  # noqa: E402
    ContractViolationError,
    EmbargoLeakError,
    require_embargo_cleared,
    require_public_release_url_only,
    require_seminar_embargo_cleared,
)
from web_engine.domain.models import BuildConfig, FeedNode, SeminarModule  # noqa: E402
from web_engine.infra.acid_store import AcidFilesystemStore  # noqa: E402
from web_engine.infra.html_renderer import StaticSiteRenderer  # noqa: E402
from web_engine.infra.markdown_repo import FileSystemContentRepository  # noqa: E402
from web_engine.services.build_site import build_site  # noqa: E402
from web_engine.services.pipeline import filter_and_sort_feed_nodes  # noqa: E402
import promote_matured_posts as promoter  # noqa: E402


def _make_daily_node(**overrides) -> FeedNode:
    base = dict(
        node_id="log-2026-09-25-jw",
        title="Why Jordan-Wigner strings want to be gauge fields",
        subtitle="",
        date="2026-09-25",
        order=100,
        visible=True,
        kind="daily-log",
        tags=("daily-log", "qft"),
        summary="A short reflection on non-local strings.",
        body_markdown="Prose body.",
        source_path="content/feed/log-2026-09-25-jw.md",
        sha256="0" * 64,
        event_date="2026-09-25",
        publish_after="2026-12-24",
        embargo_days=90,
        embargo_status="published",
        domain="qft",
        thread_id="jw-and-gauge",
        from_private_vault=False,
    )
    base.update(overrides)
    return FeedNode(**base)


class TestEmbargoGuards(unittest.TestCase):
    def test_public_build_fails_closed_on_future_publish_after(self) -> None:
        node = _make_daily_node(publish_after="2026-12-24", embargo_status="published")
        with self.assertRaises(EmbargoLeakError):
            require_embargo_cleared(node, "2026-11-24", allow_embargoed_preview=False)
        # Clears once as_of >= publish_after
        cleared = require_embargo_cleared(node, "2026-12-24", allow_embargoed_preview=False)
        self.assertEqual(cleared.node_id, node.node_id)

    def test_public_build_fails_closed_on_quarantined_or_vault_flag(self) -> None:
        with self.assertRaises(EmbargoLeakError):
            require_embargo_cleared(_make_daily_node(publish_after="2026-11-01", embargo_status="quarantined"), "2026-11-24")
        with self.assertRaises(EmbargoLeakError):
            require_embargo_cleared(_make_daily_node(publish_after="2026-11-01", embargo_status="hold_for_owner"), "2026-11-24")
        with self.assertRaises(EmbargoLeakError):
            require_embargo_cleared(_make_daily_node(publish_after="2026-11-01", from_private_vault=True), "2026-11-24")

    def test_daily_log_sorting_and_preview_mode(self) -> None:
        older = _make_daily_node(node_id="log-old", event_date="2026-09-25", from_private_vault=True, embargo_status="quarantined")
        newer = _make_daily_node(node_id="log-new", event_date="2026-10-10", from_private_vault=True, embargo_status="quarantined")
        ordered = filter_and_sort_feed_nodes((older, newer), as_of_iso="2026-11-24", allow_embargoed_preview=True)
        self.assertEqual([n.node_id for n in ordered], ["log-new", "log-old"])

    def test_build_site_refuses_embargoed_preview_into_public_site_dir(self) -> None:
        repo = FileSystemContentRepository(site_root=REPO_ROOT / "site")
        renderer = StaticSiteRenderer(templates_dir=REPO_ROOT / "site" / "templates")
        store = AcidFilesystemStore(site_root=REPO_ROOT / "site")
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(EmbargoLeakError):
                build_site(
                    repo=repo,
                    renderer=renderer,
                    store=store,
                    config=BuildConfig(
                        out_dir=Path(td) / "_site",
                        include_embargoed_preview=True,
                        vault_dir=Path(td),
                    ),
                )

    def test_public_build_excludes_hidden_only_feed_assets_while_fixtures_keeps_them(self) -> None:
        repo = FileSystemContentRepository(site_root=REPO_ROOT / "site")
        renderer = StaticSiteRenderer(templates_dir=REPO_ROOT / "site" / "templates")
        store = AcidFilesystemStore(site_root=REPO_ROOT / "site")
        published_scmft_svgs = sorted(
            p.name for p in (REPO_ROOT / "site" / "assets" / "img" / "gallery" / "feed").glob("scmft-*.svg")
        )
        self.assertEqual(len(published_scmft_svgs), 8)
        expected_hidden_svgs: tuple[str, ...] = ()
        published_kmf_svgs = (
            "kmf-solvable-limits-map.svg",
            "kmf-fixed-point-map-anatomy.svg",
            "kmf-projection-leakage-and-ghosts.svg",
            "kmf-klein-rpa-and-multicell-phases.svg",
            "kmf-weak-field-cubic-gap-paradox.svg",
        )
        with tempfile.TemporaryDirectory() as td:
            pub_dir = Path(td) / "_site"
            fix_dir = Path(td) / "fixtures_site"
            build_site(
                repo=repo,
                renderer=renderer,
                store=store,
                config=BuildConfig(out_dir=pub_dir, write_qmd_sources=False, include_dev_fixtures=False),
            )
            build_site(
                repo=repo,
                renderer=renderer,
                store=store,
                config=BuildConfig(out_dir=fix_dir, write_qmd_sources=False, include_dev_fixtures=True),
            )
            pub_feed_assets = pub_dir / "assets" / "img" / "gallery" / "feed"
            fix_feed_assets = fix_dir / "assets" / "img" / "gallery" / "feed"
            # Published Parts 1–7 SVGs and Part 4 relaxation island assets must ship in both public and fixtures builds
            for svg_name in (*published_scmft_svgs, *published_kmf_svgs):
                self.assertTrue((pub_feed_assets / svg_name).is_file(), f"Published sc-MFT SVG missing from public build: {svg_name}")
                self.assertTrue((fix_feed_assets / svg_name).is_file(), f"Fixtures build missing sc-MFT SVG: {svg_name}")
            for rel_asset in (
                "assets/img/islands/scmft-relaxation-static.svg",
                "assets/js/kitaev_relaxation_flow.mjs",
                "assets/video/scmft_relaxation_smooth_beta10_24fps.mp4",
                "assets/video/scmft_relaxation_smooth_beta10_poster.png",
                "assets/video/scmft_relaxation_exact_t0_24fps.mp4",
                "assets/video/scmft_relaxation_exact_t0_poster.png",
                "assets/img/seminars/scmft-basins-smooth-beta10-115k.png",
                "assets/img/seminars/scmft-basins-exact-t0-115k.png",
                "assets/img/seminars/scmft-weak-field-h012-bifurcation.png",
            ):
                self.assertTrue((pub_dir / rel_asset).is_file(), f"Published seminar asset missing from public build: {rel_asset}")
                self.assertTrue((fix_dir / rel_asset).is_file(), f"Fixtures build missing seminar asset: {rel_asset}")
            # Still-hidden feed drafts must NEVER leak their exclusive SVGs into public _site
            for svg_name in expected_hidden_svgs:
                self.assertFalse((pub_feed_assets / svg_name).exists(), f"Hidden draft SVG leaked to public build: {svg_name}")
                self.assertTrue((fix_feed_assets / svg_name).is_file(), f"Fixtures build missing hidden draft SVG: {svg_name}")

    def test_vault_seminar_embargo_guards_and_preview_merge(self) -> None:
        vault_mod = SeminarModule(
            module_id="quad-vault-part3",
            track_id="qsl-superconductor",
            title="Quadrupolar Bilayers (Part 3): Embargoed Preview",
            subtitle="",
            order=140,
            visible=True,
            module_mode="sequence",
            sequence_group="quadrupolar-spin32-bilayers",
            sequence_title="Quadrupolar Spin-3/2 Kitaev–Superconductor Bilayers",
            sequence_index=3,
            sequence_total=3,
            summary="Embargoed vault summary.",
            body_markdown="Embargoed physics body.",
            source_path="vault/seminars/qsl-superconductor/14-part3.md",
            sha256="0" * 64,
            embargo_status="hold_for_owner",
            publish_after="2027-03-08",
            from_private_vault=True,
        )
        with self.assertRaises(EmbargoLeakError):
            require_seminar_embargo_cleared(vault_mod, "2026-12-08", allow_embargoed_preview=False)
        self.assertEqual(
            require_seminar_embargo_cleared(vault_mod, "2026-12-08", allow_embargoed_preview=True).module_id,
            "quad-vault-part3",
        )

        repo = FileSystemContentRepository(site_root=REPO_ROOT / "site")
        renderer = StaticSiteRenderer(templates_dir=REPO_ROOT / "site" / "templates")
        store = AcidFilesystemStore(site_root=REPO_ROOT / "site")
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vault = root / "vault"
            (vault / "seminars" / "qsl-superconductor").mkdir(parents=True)
            (vault / "assets" / "seminars").mkdir(parents=True)
            (vault / "assets" / "seminars" / "vault-p3-test.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><rect width="20" height="20" fill="#F4EFE3"/></svg>',
                encoding="utf-8",
            )
            (vault / "seminars" / "qsl-superconductor" / "14-quadrupolar-course-part3-test.md").write_text(
                "---\n"
                'id: "quad-vault-part3"\n'
                'topic_code: "KSL-SC-303"\n'
                'track_id: "qsl-superconductor"\n'
                'title: "Quadrupolar Bilayers (Part 3): Embargoed Test Module"\n'
                "order: 140\n"
                "visible: true\n"
                'module_mode: "sequence"\n'
                'sequence_group: "quadrupolar-spin32-bilayers"\n'
                'sequence_title: "Quadrupolar Spin-3/2 Kitaev–Superconductor Bilayers"\n'
                "sequence_index: 3\n"
                "sequence_total: 3\n"
                'embargo_status: "hold_for_owner"\n'
                'publish_after: "2027-03-08"\n'
                "figures:\n"
                '  - src: "../../assets/img/seminars/vault-p3-test.svg"\n'
                '    alt: "Embargoed vault figure."\n'
                '    placement: "fullwidth"\n'
                'summary: "Private Part 3 continuation."\n'
                "---\n\nPrivate vault seminar text.\n",
                encoding="utf-8",
            )
            pub_dir = root / "pub_out"
            prev_dir = root / "preview_vault"
            build_site(
                repo=repo,
                renderer=renderer,
                store=store,
                config=BuildConfig(out_dir=pub_dir, write_qmd_sources=False, include_embargoed_preview=False),
            )
            build_site(
                repo=repo,
                renderer=renderer,
                store=store,
                config=BuildConfig(
                    out_dir=prev_dir,
                    write_qmd_sources=False,
                    include_embargoed_preview=True,
                    vault_dir=vault,
                ),
            )
            self.assertFalse((pub_dir / "seminars" / "qsl-superconductor" / "quad-vault-part3.html").exists())
            self.assertFalse((pub_dir / "assets" / "img" / "seminars" / "vault-p3-test.svg").exists())
            prev_mod = prev_dir / "seminars" / "qsl-superconductor" / "quad-vault-part3.html"
            self.assertTrue(prev_mod.is_file())
            self.assertTrue((prev_dir / "assets" / "img" / "seminars" / "vault-p3-test.svg").is_file())
            prev_idx = (prev_dir / "seminars" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Embargoed vault preview", prev_idx)
            self.assertIn("KSL-SC-303", prev_idx)
            self.assertIn("Part 3 of 3", prev_mod.read_text(encoding="utf-8"))


class TestVaultPromoter(unittest.TestCase):
    def test_promoter_enforces_date_red_approval_scoop_risk_and_privacy(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vault = root / "vault"
            site = root / "site"
            (vault / "daily_log").mkdir(parents=True)
            (vault / "reviews").mkdir(parents=True)
            (vault / "assets" / "daily-log").mkdir(parents=True)
            (site / "content" / "feed").mkdir(parents=True)

            # 1) Quarantined future post -> skipped
            (vault / "daily_log" / "2026-11-24-qsl.md").write_text(
                '---\nid: "log-future"\ntitle: "Future"\ndate: "2026-11-24"\nevent_date: "2026-11-24"\n'
                'publish_after: "2027-02-22"\nembargo_days: 90\nembargo_status: "quarantined"\nkind: "daily-log"\n'
                'domain: "qsl"\nsummary: "S"\n---\nBody.\n',
                encoding="utf-8",
            )
            # 2) Matured + Red approved + low scoop risk + SVG figure -> promoted!
            (vault / "assets" / "daily-log" / "fig1.svg").write_text("<svg/>", encoding="utf-8")
            (vault / "daily_log" / "2026-11-24-gov.md").write_text(
                '---\nid: "log-gov"\ntitle: "Governance Compression"\ndate: "2026-11-24"\nevent_date: "2026-11-24"\n'
                'publish_after: "2026-11-24"\nembargo_days: 0\nembargo_status: "ready_to_promote"\nkind: "daily-log"\n'
                'domain: "abstract-gov"\nsummary: "Opinionated essay."\nfigures:\n  - src: "assets/img/daily-log/fig1.svg"\n    alt: "Diagram"\n---\nProse.\n',
                encoding="utf-8",
            )
            (vault / "reviews" / "2026-11-24-gov.json").write_text(
                json.dumps({"verdict": "APPROVE", "scoop_risk": "low"}),
                encoding="utf-8",
            )
            # 3) Matured but high scoop risk -> blocked!
            (vault / "daily_log" / "2026-08-01-hot.md").write_text(
                '---\nid: "log-hot"\ntitle: "Hot"\ndate: "2026-08-01"\nevent_date: "2026-08-01"\n'
                'publish_after: "2026-10-30"\nembargo_days: 90\nembargo_status: "quarantined"\nkind: "daily-log"\n'
                'domain: "qmb"\nsummary: "S"\n---\nBody.\n',
                encoding="utf-8",
            )
            (vault / "reviews" / "2026-08-01-hot.json").write_text(
                json.dumps({"verdict": "APPROVE", "scoop_risk": "high_unpublished_result"}),
                encoding="utf-8",
            )

            res = promoter.evaluate_and_promote(vault_dir=vault, site_root=site, as_of_iso="2026-11-24")
            self.assertEqual([p["node_id"] for p in res["promoted"]], ["log-gov"])
            promoted_file = site / "content" / "feed" / "log-2026-11-24-gov.md"
            self.assertTrue(promoted_file.is_file())
            self.assertIn('embargo_status: "published"', promoted_file.read_text(encoding="utf-8"))
            self.assertTrue((site / "assets" / "img" / "daily-log" / "fig1.svg").is_file())
            self.assertTrue((vault / "promotions.jsonl").is_file())

    def test_promoter_guards_against_clobbering_revised_or_ledger_recorded_posts_and_private_slugs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vault = root / "vault"
            site = root / "site"
            (vault / "daily_log").mkdir(parents=True)
            (vault / "reviews").mkdir(parents=True)
            (vault / "assets" / "daily-log").mkdir(parents=True)
            (site / "content" / "feed").mkdir(parents=True)
            (site / "assets" / "img" / "daily-log").mkdir(parents=True)

            # 1) Already promoted + revised_at in dest_md (even without ledger) -> MUST NOT clobber post or SVG
            (vault / "assets" / "daily-log" / "rev.svg").write_text("<svg>vault-unscrubbed</svg>", encoding="utf-8")
            (vault / "daily_log" / "2026-11-05-gov.md").write_text(
                '---\nid: "log-rev"\ntitle: "Vault Original"\ndate: "2026-11-05"\nevent_date: "2026-11-05"\n'
                'publish_after: "2026-11-05"\nembargo_days: 0\nembargo_status: "ready_to_promote"\nkind: "daily-log"\n'
                'domain: "abstract-gov"\nsummary: "S"\nfigures:\n  - src: "../../assets/img/daily-log/rev.svg"\n    alt: "A"\n---\nOld.\n',
                encoding="utf-8",
            )
            (vault / "reviews" / "2026-11-05-gov.json").write_text(
                json.dumps({"verdict": "APPROVE", "scoop_risk": "low"}),
                encoding="utf-8",
            )
            dest_rev = site / "content" / "feed" / "log-2026-11-05-gov.md"
            dest_rev.write_text(
                '---\nid: "log-rev"\ntitle: "PI Edited"\ndate: "2026-11-05"\nrevised_at: "2026-12-06"\n'
                'embargo_status: "published"\n---\nPI curated prose.\n',
                encoding="utf-8",
            )
            dest_svg = site / "assets" / "img" / "daily-log" / "rev.svg"
            dest_svg.write_text("<svg>pi-scrubbed</svg>", encoding="utf-8")

            # 2) Already recorded in promotions.jsonl (without revised_at) -> MUST NOT clobber post or SVG
            (vault / "assets" / "daily-log" / "led.svg").write_text("<svg>vault-copy</svg>", encoding="utf-8")
            (vault / "daily_log" / "2026-11-07-gov.md").write_text(
                '---\nid: "log-led"\ntitle: "Ledger Original"\ndate: "2026-11-07"\nevent_date: "2026-11-07"\n'
                'publish_after: "2026-11-07"\nembargo_days: 0\nembargo_status: "ready_to_promote"\nkind: "daily-log"\n'
                'domain: "abstract-gov"\nsummary: "S"\nfigures:\n  - src: "../../assets/img/daily-log/led.svg"\n    alt: "B"\n---\nOld.\n',
                encoding="utf-8",
            )
            (vault / "reviews" / "2026-11-07-gov.json").write_text(
                json.dumps({"verdict": "APPROVE", "scoop_risk": "low"}),
                encoding="utf-8",
            )
            (vault / "promotions.jsonl").write_text(
                json.dumps({"node_id": "log-led", "vault_file": "2026-11-07-gov.md"}) + "\n",
                encoding="utf-8",
            )
            dest_led = site / "content" / "feed" / "log-2026-11-07-gov.md"
            dest_led.write_text('---\nid: "log-led"\n---\nCustom staging edit.\n', encoding="utf-8")
            dest_led_svg = site / "assets" / "img" / "daily-log" / "led.svg"
            dest_led_svg.write_text("<svg>staging-edit</svg>", encoding="utf-8")

            # 3) New candidate containing PRIVATE_REPO_SLUGS in prose or SVG -> blocked fail-closed
            (vault / "assets" / "daily-log" / "badslug.svg").write_text(
                "<svg><text>kitaev-walk-geometry</text></svg>", encoding="utf-8"
            )
            (vault / "daily_log" / "2026-12-04-badsvg.md").write_text(
                '---\nid: "log-badsvg"\ntitle: "Clean Prose Bad SVG"\ndate: "2026-12-04"\nevent_date: "2026-12-04"\n'
                'publish_after: "2026-12-04"\nembargo_days: 0\nembargo_status: "ready_to_promote"\nkind: "daily-log"\n'
                'domain: "abstract-gov"\nsummary: "S"\nfigures:\n  - src: "../../assets/img/daily-log/badslug.svg"\n    alt: "C"\n---\nClean.\n',
                encoding="utf-8",
            )
            (vault / "reviews" / "2026-12-04-badsvg.json").write_text(
                json.dumps({"verdict": "APPROVE", "scoop_risk": "low"}),
                encoding="utf-8",
            )
            (vault / "daily_log" / "2026-12-04-badmd.md").write_text(
                '---\nid: "log-badmd"\ntitle: "Bad Slug"\ndate: "2026-12-04"\nevent_date: "2026-12-04"\n'
                'publish_after: "2026-12-04"\nembargo_days: 0\nembargo_status: "ready_to_promote"\nkind: "daily-log"\n'
                'domain: "abstract-gov"\nsummary: "S"\n---\nMentions website-embargo-vault.\n',
                encoding="utf-8",
            )
            (vault / "reviews" / "2026-12-04-badmd.json").write_text(
                json.dumps({"verdict": "APPROVE", "scoop_risk": "low"}),
                encoding="utf-8",
            )

            res = promoter.evaluate_and_promote(vault_dir=vault, site_root=site, as_of_iso="2026-12-07")
            self.assertEqual(res["promoted"], [])
            reasons = {item["file"]: item["reason"] for item in res["skipped"]}
            self.assertEqual(reasons["2026-11-05-gov.md"], "already_promoted_revised_in_dest")
            self.assertEqual(reasons["2026-11-07-gov.md"], "already_recorded_in_promotions_ledger")
            self.assertIn("figure_privacy_violation", reasons["2026-12-04-badsvg.md"])
            self.assertIn("privacy_violation", reasons["2026-12-04-badmd.md"])
            # Confirm zero clobbering occurred on PI-edited files and SVGs
            self.assertIn("PI curated prose.", dest_rev.read_text(encoding="utf-8"))
            self.assertEqual(dest_svg.read_text(encoding="utf-8"), "<svg>pi-scrubbed</svg>")
            self.assertIn("Custom staging edit.", dest_led.read_text(encoding="utf-8"))
            self.assertEqual(dest_led_svg.read_text(encoding="utf-8"), "<svg>staging-edit</svg>")
            self.assertFalse((site / "assets" / "img" / "daily-log" / "badslug.svg").exists())
            self.assertFalse((site / "content" / "feed" / "log-2026-12-04-badsvg.md").exists())
            self.assertFalse((site / "content" / "feed" / "log-2026-12-04-badmd.md").exists())


class TestPublicReleaseUrlGuard(unittest.TestCase):
    def test_rejects_drive_local_hub_and_private_qsl_urls(self) -> None:
        forbidden = [
            "https://drive.google.com/file/d/1abc/view",
            "https://docs.google.com/presentation/d/1xyz/edit",
            "file:///home/lu/Projects/research/qsl/deliverables/x.pdf",
            "/home/lu/Projects/research/qsl/ksl-sc-bilayer/doc/notes/a.pdf",
            "https://github.com/lufreitas0000/projects-hub/releases/tag/deliverables-qsl",
            "https://github.com/lufreitas0000/ksl-sc-bilayer/releases/tag/wip-notes",
            "https://github.com/lufreitas0000/quadrupolar-ksl-sc/blob/main/README.md",
            "https://github.com/lufreitas0000/qsl-seminars-and-courses/blob/main/README.md",
            "https://github.com/lufreitas0000/seminars-and-courses/blob/main/README.md",
        ]
        for url in forbidden:
            with self.assertRaises(ContractViolationError, msg=f"Should reject {url}"):
                require_public_release_url_only(url, context="unit-test")

    def test_allows_public_repos_and_academic_identifiers(self) -> None:
        allowed = [
            "https://github.com/lufreitas0000/kitaev-mf/releases/download/wip-notes/manuscript_kitaev_mf.pdf",
            "https://github.com/lufreitas0000/kitaev-derivation/releases/tag/wip-notes",
            "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/Majorana-Spin-Representation-Course_v1.6.pdf",
            "https://arxiv.org/abs/2311.15750",
            "https://doi.org/10.1038/s41535-024-00637-9",
        ]
        for url in allowed:
            require_public_release_url_only(url, context="unit-test")

    def test_visible_feed_or_seminar_rejects_private_links(self) -> None:
        from web_engine.domain.contracts import require_valid_feed_node, require_valid_seminar_module

        bad_feed = _make_daily_node(
            body_markdown="See [private](https://github.com/lufreitas0000/ksl-sc-bilayer).",
        )
        with self.assertRaises(ContractViolationError):
            require_valid_feed_node(bad_feed)

        bad_mod = SeminarModule(
            module_id="test-mod",
            track_id="qsl-superconductor",
            title="Test Module",
            subtitle="",
            order=1,
            visible=True,
            module_mode="standalone",
            summary="Summary.",
            body_markdown="Body.",
            source_path="site/content/seminars/qsl-superconductor/test.md",
            sha256="0" * 64,
            pdf_url="https://github.com/lufreitas0000/quadrupolar-ksl-sc/releases/download/wip-notes/x.pdf",
        )
        with self.assertRaises(ContractViolationError):
            require_valid_seminar_module(bad_mod, frozenset({"qsl-superconductor"}))


if __name__ == "__main__":
    unittest.main()
