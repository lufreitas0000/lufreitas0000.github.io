from __future__ import annotations

import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from bs4 import BeautifulSoup

from web_engine.domain.contracts import FORBIDDEN_PRIVATE_TOKENS

PKG_ROOT = Path(__file__).resolve().parent.parent.parent
PUBLIC_OUT = PKG_ROOT / "build" / "_site"
FIXTURE_OUT = PKG_ROOT / "build" / "fixtures_site"


def _rendered_site_html_files(root: Path) -> list[Path]:
    return [p for p in sorted(root.rglob("*.html")) if "assets" not in p.relative_to(root).parts]


class TestSiteE2E(unittest.TestCase):
    def test_primary_nav_has_exact_five_tabs_everywhere(self) -> None:
        html_files = _rendered_site_html_files(PUBLIC_OUT)
        self.assertGreaterEqual(len(html_files), 10)
        for html_file in html_files:
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            nav = soup.find("nav", attrs={"aria-label": "Primary"})
            self.assertIsNotNone(nav, f"Missing primary nav in {html_file}")
            links = [a.get_text(strip=True) for a in nav.find_all("a")]
            self.assertEqual(links, ["Home", "Research", "Notes", "About Me", "Feed"])
            mob_nav = soup.find("nav", attrs={"aria-label": "Mobile navigation"})
            self.assertIsNotNone(mob_nav, f"Missing mobile nav in {html_file}")
            mob_links = [a.get_text(strip=True) for a in mob_nav.find_all("a")]
            self.assertEqual(mob_links, ["Home", "Research", "Notes", "About", "Feed"])

    def test_accessibility_landmarks_and_single_h1(self) -> None:
        for html_file in _rendered_site_html_files(PUBLIC_OUT):
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            self.assertIsNotNone(soup.find("a", class_="skip-link"))
            self.assertIsNotNone(soup.find("main", id="main-content"))
            self.assertEqual(len(soup.find_all("h1")), 1, f"Expected 1 h1 in {html_file}")

    def test_three_project_notes_are_published(self) -> None:
        feed_html = (PUBLIC_OUT / "notes" / "index.html").read_text(encoding="utf-8")
        soup = BeautifulSoup(feed_html, "html.parser")
        cards = soup.select(".feed-card")
        self.assertEqual(len(cards), 74)
        card_kinds = [card.get("data-kind") for card in cards]
        self.assertEqual(card_kinds.count("project"), 3)
        self.assertEqual(card_kinds.count("daily-log"), 19)
        self.assertEqual(card_kinds.count("note"), 15)
        self.assertEqual(card_kinds.count("concept"), 37)
        self.assertFalse(soup.select(".feed-tag-btn"))

        published_projects = {
            "kitaev-mf": "https://github.com/lufreitas0000/kitaev-mf",
            "kitaev-derivation-jl": "https://github.com/lufreitas0000/kitaev-derivation",
            "bosonize-lean": "https://github.com/lufreitas0000/bosonize-lean",
        }
        for slug, source in published_projects.items():
            path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(path.exists(), path)
            note = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
            self.assertEqual(len(note.find_all("h1")), 1)
            self.assertIsNotNone(note.find("a", href=source))
            self.assertTrue(note.select_one(".note-provenance").has_attr("hidden"))
            back_nav = note.find("nav", attrs={"aria-label": "Back navigation"})
            self.assertIsNotNone(back_nav)
            self.assertEqual([link["href"] for link in back_nav.find_all("a")], ["../index.html"])
            self.assertIsNotNone(note.find("nav", attrs={"aria-label": "Post navigation"}))

        derivation = (PUBLIC_OUT / "notes" / "feed" / "kitaev-derivation-jl.html").read_text(encoding="utf-8")
        self.assertIn("archived and replaced", derivation)
        self.assertIn("https://github.com/lufreitas0000/KitaevDerivation.jl", derivation)
        self.assertIn("https://github.com/lufreitas0000/kitaev-derivation", derivation)
        self.assertIn("Lean 4", derivation)
        bosonize = (PUBLIC_OUT / "notes" / "feed" / "bosonize-lean.html").read_text(encoding="utf-8")
        self.assertIn("44 frozen V1 modules", bosonize)
        self.assertIn("54 lock-verified Core modules", bosonize)
        self.assertIn("CoupledWire", bosonize)
        self.assertIn("finite energy cutoff", bosonize)
        self.assertIn("infinite-volume limits", bosonize)
        self.assertIn("https://github.com/yang-mills-group/YM", bosonize)

        promoted_logs = {
            "log-2026-11-05-abstract-gov": "2026-11-05-abstract-gov-epistemology-to-mechanics.svg",
            "log-2026-11-07-abstract-gov": "2026-11-07-abstract-gov-hypothesis-metrology.svg",
            "log-2026-11-09-abstract-gov": "2026-11-09-abstract-gov-risk-matrix-and-snapshots.svg",
            "log-2026-11-12-abstract-gov": "2026-11-12-abstract-gov-data-classes-p0-p3.svg",
            "log-2026-11-14-abstract-gov": "2026-11-14-abstract-gov-four-records-and-legacy-audit.svg",
            "log-2026-11-15-abstract-gov": "2026-11-15-abstract-gov-pg10-lawful-transitions-and-launcher.svg",
            "log-2026-11-18-abstract-gov": "2026-11-18-abstract-gov-horizon-changelog-and-navigator.svg",
            "log-2026-11-19-abstract-gov": "2026-11-19-abstract-gov-rule-triggers-and-portability.svg",
            "log-2026-11-21-abstract-gov": "2026-11-21-abstract-gov-learn-compression-and-svd-guards.svg",
            "log-2026-11-22-abstract-gov": "2026-11-22-abstract-gov-cyclic-spiral-and-repo-gate.svg",
            "log-2026-11-23-abstract-gov": "2026-11-23-abstract-gov-spiral3f-and-abstract-governance-birth.svg",
            "log-2026-11-26-abstract-gov": "2026-11-26-abstract-gov-three-views-intelligibility.svg",
            "log-2026-11-28-abstract-gov": "2026-11-28-abstract-gov-fail-closed-lattice.svg",
            "log-2026-11-29-abstract-gov": "2026-11-29-abstract-gov-constitutional-v4-1.svg",
            "log-2026-12-02-qsl-quadrupolar-integrability": "2026-12-02-qsl-quadrupolar-integrability.svg",
            "log-2026-12-02-qsl-dual-route-spontaneous-chirality": "2026-12-02-qsl-dual-route-spontaneous-chirality.svg",
            "log-2026-12-03-qsl-odd-freq-bipartite-selection": "2026-12-03-qsl-odd-freq-bipartite-selection.svg",
            "log-2026-12-03-qsl-visons-woodbury-and-su2-instability": "2026-12-03-qsl-visons-woodbury-and-su2-instability.svg",
            "log-2026-12-04-abstract-gov": "2026-12-04-abstract-gov-three-powers-and-epistemic-qa.svg",
        }
        for log_slug, svg_name in promoted_logs.items():
            promoted_log = PUBLIC_OUT / "notes" / "feed" / f"{log_slug}.html"
            self.assertTrue(promoted_log.exists(), promoted_log)
            promoted_soup = BeautifulSoup(promoted_log.read_text(encoding="utf-8"), "html.parser")
            self.assertEqual(len(promoted_soup.find_all("h1")), 1)
            self.assertTrue(
                (PUBLIC_OUT / "assets" / "img" / "daily-log" / svg_name).is_file(),
                svg_name,
            )
        # Ensure zero quarantined 90d physics logs, unreviewed 0d logs, hold_for_owner digests, or hidden KM drafts leaked into public build
        for quarantined_slug in (
            "log-2026-09-25-qft.html",
            "log-2026-09-26-qft.html",
            "log-2026-09-29-qft.html",
            "log-2026-10-04-qft.html",
            "log-2026-10-06-qmb.html",
            "log-2026-10-07-qmb.html",
            "log-2026-10-08-qmb.html",
            "log-2026-11-02-qsl.html",
            "log-2026-11-03-qsl.html",
            "log-2026-11-04-qsl.html",
            "log-2026-11-05-qsl.html",
            "log-2026-11-07-weekly-arc-01.html",
            "log-2026-11-27-qmb.html",
            "log-2026-11-28-qmb.html",
            "log-2026-11-29-qmb.html",
            "log-2026-11-30-qmb.html",
            "log-2026-11-30-qsl.html",
            "log-2026-12-01-qmb.html",
            "log-2026-12-01-qsl.html",
            "log-2026-12-02-qmb.html",
            "log-2026-12-02-qsl.html",
            "log-2026-12-03-qmb.html",
            "log-2026-12-03-qsl.html",
            "log-2026-12-04-qsl.html",
            "log-2026-12-04-qsl-higgs-confinement-and-waveguide-cancellation.html",
            "log-2026-12-04-qsl-spin32-virtual-charge.html",
            "log-2026-12-04-qsl-tracing-multipolar-exchange.html",
            "log-2026-12-05-qsl-illusory-diamagnetism-and-abrikosov-bounds.html",
            "log-2026-12-06-qsl-refuted-phase3-and-seesaw-ultralocality.html",
            "log-2026-12-06-qsl-lateral-junction-hypotheses-and-gates.html",
            "log-2026-12-07-qsl-lateral-junction-settlement.html",
            "log-2026-12-08-qsl-hartree-saddle-hubbard-vs-collective-and-mexican-hat.html",
            "log-2026-12-05-qmb.html",
            "log-2026-12-05-qsl.html",
            "log-2026-12-06-qmb.html",
            "log-2026-12-06-qsl.html",
            "log-2026-12-07-qmb.html",
            "log-2026-12-07-qsl.html",
            "log-2026-12-08-qmb.html",
            "log-2026-12-08-qsl.html",
            "log-2026-12-13-qmb.html",
            "log-2026-12-13-qmb-sub600-wave2.html",
            "log-2026-12-14-qmb.html",
            "log-2026-12-14-qmb-r100-closure.html",
            "spectral-geometry-digest-01-random-walks.html",
        ):
            self.assertFalse((PUBLIC_OUT / "notes" / "feed" / quarantined_slug).exists())

        research_html = (PUBLIC_OUT / "research.html").read_text(encoding="utf-8")
        self.assertIn("counterpropagating Majorana edge modes", research_html)
        self.assertNotIn("counterpropagating chiral Majorana modes", research_html)

        about_html = (PUBLIC_OUT / "about.html").read_text(encoding="utf-8")
        self.assertIn("kitaev-derivation", about_html)
        self.assertIn("bosonize-lean", about_html)

        self.assertFalse((PUBLIC_OUT / "notes" / "feed" / "open-followups-kitaev-defects-and-vortices.html").exists())
        self.assertFalse((PUBLIC_OUT / "notes" / "thesis-chapters.html").exists())
        self.assertFalse((PUBLIC_OUT / "notes" / "series").exists())

        published_notes = {
            "announcement-majorana-scmft-seminars",
            "announcement-microscopic-derivations-seminars",
            "announcement-non-integrable-kitaev-vortices-and-sum-rules",
            "announcement-pure-kitaev-layer-seminars",
            "announcement-qsl-superconductor-seminars",
            "announcement-quadrupolar-bilayers-course",
            "kitaev-mf-exact-spectra-parity-and-resolvents",
            "kitaev-mf-fixed-point-map",
            "kitaev-mf-solvable-limits",
            "kitaev-mf-solver-acceleration-and-wave4",
            "kmf-foundations-part5-projection-and-ghosts",
            "kmf-foundations-part6-symmetry-rpa-and-multicell",
            "kmf-foundations-part7-weak-field-gap-and-limits",
            "kslsc-phenomenology-eft-and-projection-foundation",
            "kslsc-projection-jastrow-and-wick-benchmarks",
        }
        published_concepts = {
            "gaussian-wick-energy",
            "two-pi-luttinger-ward-functional",
            "picard-iteration-and-linear-mixing",
            "diis-and-anderson-acceleration",
            "good-broyden-quasi-newton",
            "newton-type-basins-of-attraction",
            "degenerate-zero-temperature-projectors",
            "low-energy-projection-and-operator-realizability",
            "schrieffer-wolff-perturbation-theory",
            "mott-insulators-local-moments",
            "su2-so3-representations",
            "spherical-tensor-multipoles",
            "majorana-fermions-and-clifford-algebras",
            "gutzwiller-projection-and-gauge-redundancy",
            "z2-vison-flux-and-wilson-loops",
            "projective-symmetry-groups",
            "octahedral-gamma8-quartets-and-multipoles",
            "octupolar-kondo-and-odd-frequency-pairing",
            "majorana-zero-modes-and-cdgm-vortex-cores",
            "kitaev-honeycomb-model",
            "hubbard-kanamori-multiplets",
            "tp-isomorphism-spin-orbit",
            "chern-topology-sixteenfold-way",
            "dynamical-structure-factor-sum-rules",
            "pauli-sos-sdp-bounds",
            "thermal-fractionalization",
            "krylov-kpm-ftlm",
            "2d-coherent-spectroscopy",
            "klein-duality",
            "feshbach-schur-resolvent",
            "orthogonal-grassmannian-variational-manifold",
            "elitzur-theorem-and-gauge-redundancy",
            "anyon-condensation-and-higgs-confinement",
            "spin-three-halves-clifford-and-dynkin",
            "plucker-simple-bivectors-and-whitney-graphs",
            "vison-aharonov-bohm-scattering-and-hopping",
            "jackiw-rebbi-and-woodbury-defect-modes",
        }
        search_index = json.loads(
            (PUBLIC_OUT / "notes" / "search-index.json").read_text(encoding="utf-8")
        )
        expected_ids = set(published_projects) | set(promoted_logs) | published_notes | published_concepts
        self.assertEqual(expected_ids, {entry["id"] for entry in search_index})
        self.assertTrue(all(entry["keywords"] for entry in search_index))
        self.assertEqual({entry["kind"] for entry in search_index}, {"project", "daily-log", "note", "concept"})

    def test_kitaev_mf_hub_is_standalone_and_future_notes_are_not_linked(self) -> None:
        path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf.html"
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(len(soup.find_all("h1")), 1)

        headings = soup.select("main h2")
        section_ids = {heading.get("id") for heading in headings}
        self.assertGreaterEqual(len(headings), 5)
        self.assertTrue(
            {"majorana", "fixed-point", "benchmarks", "directions", "series"}.issubset(section_ids),
            section_ids,
        )
        text = soup.get_text(" ", strip=True)
        for phrase in (
            "quasifree",
            "fixed-point",
            "self-consistent",
            "anisotropic",
            "perturbation theory",
            "Gaussian",
            "physical",
            "planned",
        ):
            self.assertIn(phrase.lower(), text.lower())

        note_html = str(soup)
        self.assertIn(r"\Phi", note_html)
        self.assertIn(r"\bar U", note_html)
        self.assertIn(r"\mathbf 1", note_html)
        self.assertIsNotNone(
            soup.find("a", href="https://lufreitas0000.github.io/kitaev-mf/kitaev-mf-labbook.pdf")
        )
        self.assertIsNotNone(
            soup.find("a", href="https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/MILESTONE_ROADMAP.md")
        )

        for link in soup.select("main a[href]"):
            href = link.get("href", "")
            if href.startswith(("http:", "https:", "mailto:", "#")):
                continue
            self.assertTrue(
                (path.parent / href).resolve().exists(),
                f"Broken internal article link: {href}",
            )
        self.assertEqual(len(soup.select(".note-provenance:not([hidden])")), 0)
        self.assertFalse(
            any(
                path.name in link.get("href", "")
                for path in (
                    Path("kitaev-mf-fixed-point-map.html"),
                    Path("kitaev-mf-exact-reference.html"),
                    Path("kitaev-mf-solver-acceleration.html"),
                )
                for link in soup.select("main a[href]")
            )
        )

    def test_kitaev_dispersion_local_fallback_and_controls(self) -> None:
        article_path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf.html"
        soup = BeautifulSoup(article_path.read_text(encoding="utf-8"), "html.parser")
        island = soup.find("figure", id="kmf-dispersion")
        self.assertIsNotNone(island)
        image = island.find("img")
        self.assertFalse(image.has_attr("hidden"))
        self.assertTrue((article_path.parent / image["src"]).resolve().is_file())
        self.assertTrue(island.find("canvas").has_attr("hidden"))
        self.assertTrue(island.find(class_="kmf-controls").has_attr("hidden"))
        slider = island.find("input", id="kmf-jz-ratio")
        self.assertEqual(
            (slider["min"], slider["max"], slider["step"], slider["value"]),
            ("0", "2", "0.02", "1"),
        )
        script = soup.find("script", src="../../assets/js/kitaev_dispersion.mjs")
        self.assertEqual(script.get("type"), "module")
        self.assertTrue((article_path.parent / script["src"]).resolve().is_file())
        for page in ("index.html", "research.html", "about.html"):
            html = (PUBLIC_OUT / page).read_text(encoding="utf-8")
            self.assertNotIn('id="kmf-dispersion"', html)
            self.assertNotIn("kitaev_dispersion.mjs", html)

    def test_ubar_quadrature_has_static_table_and_optional_controls(self) -> None:
        path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf.html"
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        island = soup.find("figure", id="kmf-ubar")
        self.assertIsNotNone(island)
        self.assertGreaterEqual(len(island.select("tbody tr")), 5)
        self.assertTrue(island.find(class_="kmf-ubar-controls").has_attr("hidden"))
        self.assertIn("0.5248657458506", island.get_text())
        self.assertIsNotNone(soup.find("script", src="../../assets/js/kitaev_ubar.mjs"))
        self.assertTrue((path.parent / "../../assets/js/kitaev_ubar.mjs").resolve().is_file())

    def test_jacobian_and_claim_ledger_have_accessible_static_fallbacks(self) -> None:
        path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf.html"
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        jac = soup.find("figure", id="kmf-jacobian")
        self.assertIsNotNone(jac)
        img = jac.find("img")
        self.assertFalse(img.has_attr("hidden"))
        self.assertTrue((path.parent / img["src"]).resolve().is_file())
        self.assertTrue(jac.find("canvas").has_attr("hidden"))
        self.assertTrue(jac.find(class_="kmf-controls").has_attr("hidden"))
        self.assertIsNotNone(soup.find("script", src="../../assets/js/kitaev_jacobian_toy.mjs"))
        details = soup.select("details.kmf-claim-ledger")
        self.assertEqual(len(details), 1)
        self.assertIn("Uncontrolled approximation", details[0].get_text())
        self.assertEqual(len(soup.select("details.kmf-figure-provenance")), 1)

    def test_immutable_figure_provenance_and_csv_download(self) -> None:
        from csv import DictReader

        path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf.html"
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        source = soup.select_one("details.kmf-figure-provenance")
        self.assertIsNotNone(source)
        links = [a.get("href") for a in source.find_all("a")]
        for sha in (
            "aa5dddc31f86fec607ebe095830c5ba95a2ccff7",
            "a19dd702295698c37e089749942fc3ee98ed006c",
            "86f4ca92935e4e84b4b49634caf7c178c582c805",
        ):
            self.assertTrue(any("/blob/" + sha + "/" in link for link in links))
        csv_link = source.find("a", href="../../assets/data/islands/kitaev-ubar-midpoint.csv")
        self.assertIsNotNone(csv_link)
        data_path = (path.parent / csv_link["href"]).resolve()
        with data_path.open(encoding="utf-8", newline="") as stream:
            rows = list(DictReader(stream))
        self.assertEqual([r["N"] for r in rows], ["8", "16", "32", "64", "96", "128", "256"])
        for row in rows:
            self.assertAlmostEqual(
                abs(float(row["midpoint_ubar"]) - float(row["reference_ubar"])),
                float(row["absolute_difference"]),
                delta=1e-12,
            )

    def test_home_personal_intro_and_gallery(self) -> None:
        import yaml

        home = BeautifulSoup((PUBLIC_OUT / "index.html").read_text(encoding="utf-8"), "html.parser")
        self.assertIn("passionate about understanding nature through theory and mathematics", home.get_text())
        img = home.find("img", src="assets/img/gallery/home/kitaev-vortex-gauge-string.svg")
        self.assertIsNotNone(img)
        self.assertIn("gauge string", img["alt"])

        gallery = PKG_ROOT / "site" / "assets" / "img" / "gallery"
        manifest = yaml.safe_load((gallery / "index.yml").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema_version"], 1)
        ids = [entry["id"] for entry in manifest["entries"]]
        self.assertEqual(len(ids), len(set(ids)))
        for entry in manifest["entries"]:
            selected = gallery / entry["file"]
            self.assertTrue(selected.is_file(), selected)
            if "deduplicated_from" in entry:
                removed = gallery / entry["deduplicated_from"]
                self.assertFalse(removed.exists(), removed)
            elif "original" in entry:
                original = gallery / entry["original"]
                self.assertTrue(original.is_file(), original)
                self.assertEqual(selected.read_bytes(), original.read_bytes())
            self.assertTrue((PUBLIC_OUT / "assets" / "img" / "gallery" / entry["file"]).is_file())


    def test_fixture_notes_support_search_math_and_breadcrumbs(self) -> None:
        fixture_index = FIXTURE_OUT / "notes" / "index.html"
        soup = BeautifulSoup(fixture_index.read_text(encoding="utf-8"), "html.parser")
        self.assertIsNotNone(soup.find("button", id="feed-search-toggle"))
        search_input = soup.find("input", id="feed-search-input")
        self.assertIsNotNone(search_input)
        self.assertTrue(search_input.has_attr("hidden"))
        self.assertFalse(soup.select(".feed-tag-btn"))
        fixture_entries = json.loads((FIXTURE_OUT / "notes" / "search-index.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(fixture_entries), 4)
        self.assertTrue(any(entry["tags"] for entry in fixture_entries))

        note_path = FIXTURE_OUT / "notes" / "feed" / "microscopic-superexchange-and-electric-polarization.html"
        note = BeautifulSoup(note_path.read_text(encoding="utf-8"), "html.parser")
        title = note.find("h1")
        self.assertIsNotNone(title)
        self.assertIn(r"\(t_{2g}^5\)", title.get_text())
        back_nav = note.find("nav", attrs={"aria-label": "Back navigation"})
        self.assertIsNotNone(back_nav)
        links = [link["href"] for link in back_nav.find_all("a")]
        self.assertEqual(links, ["../index.html"])
        for href in links:
            self.assertTrue((note_path.parent / href).resolve().is_file())
        self.assertEqual(len(note.find_all("h1")), 1)
        self.assertFalse(note.select(".paper-citation-line"))
        provenance = note.select_one(".note-provenance")
        self.assertIsNotNone(provenance)
        self.assertTrue(provenance.has_attr("hidden"))
        self.assertNotIn("Category: Expository-Note", note.get_text())

    def test_floating_navigation_and_top_control(self) -> None:
        soup = BeautifulSoup((PUBLIC_OUT / "research.html").read_text(encoding="utf-8"), "html.parser")
        self.assertIsNotNone(soup.find("nav", id="floating-navigation"))
        self.assertIsNotNone(soup.find("button", id="quick-menu-toggle"))
        self.assertIsNotNone(soup.find("button", id="back-to-top"))
        self.assertIsNotNone(soup.find("script", src="assets/js/site_navigation.js"))
        self.assertTrue((PUBLIC_OUT / "assets" / "js" / "site_navigation.js").exists())

    def test_privacy_hygiene_across_all_public_outputs(self) -> None:
        private_qsl_tokens = (
            "kitaev-walk-geometry",
            "kitaev-numerics",
            "kitaev-coherent-spectroscopy",
            "ksl-sc-bilayer",
            "kitaev-lateral-junction",
            "quadrupolar-ksl-sc",
            "kitaev-derivation-spin32",
            "qsl-microscopic-models",
            "hc-14",
            "hc-16",
            "hc-lj-",
            "uow-",
            "ksb-",
        )
        for f in PUBLIC_OUT.rglob("*"):
            if f.is_file() and f.suffix in (".html", ".xml", ".json", ".md", ".txt"):
                txt = f.read_text(encoding="utf-8").lower()
                for tok in FORBIDDEN_PRIVATE_TOKENS:
                    self.assertNotIn(tok.lower(), txt, f"Token {tok!r} leaked in {f}")
                if f.suffix == ".html":
                    for qtok in private_qsl_tokens:
                        self.assertNotIn(qtok, txt, f"Private QSL repo/tracking token {qtok!r} leaked in {f}")

    def test_rss_and_sitemap_and_json_ld_valid(self) -> None:
        rss_root = ET.fromstring((PUBLIC_OUT / "notes" / "index.xml").read_text(encoding="utf-8"))
        rss_items = rss_root.findall(".//item")
        self.assertGreaterEqual(len(rss_items), 74, "RSS feed must include all visible Feed posts")
        last_build = rss_root.findtext(".//lastBuildDate") or ""
        self.assertNotIn("11 Nov 2026", last_build, "RSS lastBuildDate must reflect newest post date")
        ET.fromstring((PUBLIC_OUT / "sitemap.xml").read_text(encoding="utf-8"))
        home_html = (PUBLIC_OUT / "index.html").read_text(encoding="utf-8")
        self.assertIn("application/ld+json", home_html)
        self.assertIn("https://lufreitas0000.github.io/", home_html)

    def test_fixtures_isolated_from_public_build(self) -> None:
        self.assertFalse((PUBLIC_OUT / "notes" / "posts").exists())
        self.assertTrue((FIXTURE_OUT / "notes" / "posts").exists())

    def test_km01_km03_km05_series_notes_published_and_mathematically_structured(self) -> None:
        km05_path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf-fixed-point-map.html"
        self.assertTrue(km05_path.is_file(), km05_path)
        raw = km05_path.read_text(encoding="utf-8")
        soup = BeautifulSoup(raw, "html.parser")
        self.assertEqual(len(soup.find_all("h1")), 1)
        h2_ids = {h.get("id") for h in soup.select("main h2")}
        self.assertTrue({"definition", "stationarity", "stability", "damping"}.issubset(h2_ids), h2_ids)
        text = soup.get_text(" ", strip=True)
        for required_term in (
            "Banach Contraction Principle",
            "Ostrowski",
            "Non-hyperbolic",
            "damped Picard",
            "dual gradient ascent",
        ):
            self.assertIn(required_term, text)
        self.assertNotIn("converges locally if and only if", text.lower())
        self.assertEqual(len(soup.select("details.kmf-claim-ledger")), 1)
        body_paragraphs = soup.select(".tufte-main > p")
        self.assertGreaterEqual(len(body_paragraphs), 5)
        for p_el in body_paragraphs[:-1]:
            self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in KM-05: {p_el}")

        km01_path = PUBLIC_OUT / "notes" / "feed" / "kitaev-mf-exact-spectra-parity-and-resolvents.html"
        self.assertTrue(km01_path.is_file(), km01_path)
        km01_soup = BeautifulSoup(km01_path.read_text(encoding="utf-8"), "html.parser")
        km01_h2 = {h.get("id") for h in km01_soup.select("main h2")}
        self.assertTrue(
            {"torus-flux-and-wilson-loops", "matter-spectrum-and-parity", "feshbach-schur-resolvent"}.issubset(km01_h2),
            km01_h2,
        )
        self.assertEqual(len(km01_soup.select("details.kmf-claim-ledger")), 1)
        for p_el in km01_soup.select(".tufte-main > p")[:-1]:
            self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in KM-01: {p_el}")

    def test_mobile_print_mathjax_and_nojs_accessibility_contracts(self) -> None:
        import re

        known_html_tags = {
            "a", "abbr", "article", "aside", "b", "blockquote", "br", "button", "canvas", "caption", "cite",
            "code", "col", "colgroup", "data", "dd", "del", "details", "dfn", "div", "dl", "dt", "em",
            "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr",
            "i", "img", "input", "ins", "kbd", "label", "legend", "li", "main", "mark", "nav", "noscript",
            "ol", "optgroup", "option", "output", "p", "picture", "pre", "q", "s", "samp", "script",
            "section", "select", "small", "source", "span", "strong", "sub", "summary", "sup", "svg", "path",
            "circle", "rect", "line", "polygon", "polyline", "g", "text", "table", "tbody", "td", "tfoot",
            "th", "thead", "time", "tr", "u", "ul", "var", "video", "wbr",
        }
        for out_dir in (PUBLIC_OUT, FIXTURE_OUT):
            for html_file in _rendered_site_html_files(out_dir):
                raw = html_file.read_text(encoding="utf-8")
                soup = BeautifulSoup(raw, "html.parser")
                # 1) Document metadata & landmarks
                self.assertTrue(soup.find("html").get("lang"), f"Missing lang in {html_file}")
                vp = soup.find("meta", attrs={"name": "viewport"})
                self.assertIsNotNone(vp, f"Missing viewport meta in {html_file}")
                self.assertIn("width=device-width", vp.get("content", ""))
                self.assertIsNotNone(soup.find("header"), html_file)
                main_el = soup.find("main", id="main-content")
                self.assertIsNotNone(main_el, html_file)
                self.assertEqual(main_el.get("tabindex"), "-1", html_file)
                self.assertIsNotNone(soup.find("footer"), html_file)
                # 2) Valid heading outline (no skipped levels like h1 -> h3)
                levels = [int(h.name[1]) for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])]
                self.assertEqual(levels.count(1), 1, f"Expected 1 h1 in {html_file}")
                for prev, curr in zip(levels, levels[1:]):
                    self.assertLessEqual(curr, prev + 1, f"Heading jump h{prev}->h{curr} in {html_file}")
                # 3) No-JS progressive enhancement: JS-only chrome starts hidden
                self.assertTrue(soup.find("nav", id="floating-navigation").has_attr("hidden"), html_file)
                self.assertTrue(soup.find("div", id="quick-menu-panel").has_attr("hidden"), html_file)
                self.assertTrue(soup.find("button", id="back-to-top").has_attr("hidden"), html_file)
                feed_controls = soup.select_one(".feed-controls-wrapper")
                if feed_controls is not None:
                    self.assertTrue(feed_controls.has_attr("hidden"), f"Feed controls must hide without JS in {html_file}")
                    for btn in feed_controls.select(".feed-filter-btn"):
                        self.assertIn(btn.get("aria-pressed"), ("true", "false"), html_file)
                # 4) Accessible buttons, SVGs, images, and mobile-safe tables
                for btn in soup.find_all("button"):
                    self.assertTrue(btn.get("type"), f"Button missing type in {html_file}")
                    self.assertTrue(btn.get("aria-label") or btn.get_text(strip=True), f"Unnamed button in {html_file}")
                for img in soup.find_all("img"):
                    self.assertTrue(img.get("alt"), f"Image missing alt in {html_file}")
                for tbl in soup.find_all("table"):
                    self.assertIsNotNone(tbl.find_parent(class_="table-wrapper"), f"Unwrapped table in {html_file}")
                    for th in tbl.select("thead th"):
                        self.assertEqual(th.get("scope"), "col", f"Table header missing scope='col' in {html_file}")
                # 5) MathJax config & valid HTML5 math delimiters
                self.assertIn("window.MathJax", raw, html_file)
                self.assertNotIn(r"\mathds{", raw, f"Unsupported MathJax v3 macro \\mathds in {html_file}")
                self.assertIsNotNone(soup.find("script", id="MathJax-script"), html_file)
                self.assertNotIn('<p><div class="math-scroll">', raw, f"Invalid <p><div> math nesting in {html_file}")
                main_html = str(main_el)
                self.assertEqual(
                    len(re.findall(r"\\\(", main_html)),
                    len(re.findall(r"\\\)", main_html)),
                    f"Unbalanced inline math in {html_file}",
                )
                self.assertEqual(len(re.findall(r"\$\$", main_html)) % 2, 0, f"Odd $$ count in {html_file}")
                for tag in main_el.find_all(True):
                    self.assertIn(tag.name, known_html_tags, f"Corrupted tag <{tag.name}> in {html_file}")

        # 6) CSS contracts for mobile no-JS navigation, MathJax overflow/borders, reduced motion, and print
        css = (PUBLIC_OUT / "styles" / "custom.css").read_text(encoding="utf-8")
        self.assertIn("html.js-nav-ready .site-header nav[aria-label=\"Primary\"]", css)
        self.assertNotIn("\n  .site-header nav[aria-label=\"Primary\"] { display: none; }", css)
        self.assertIn(".math-scroll mjx-container[display=\"true\"]", css)
        self.assertNotIn(".tufte-main p, .tufte-main li, .tufte-main dd { max-width: 100%; overflow-x: auto;", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn("summary:focus-visible", css)
        self.assertIn(".kmf-ubar-controls", css)
        self.assertIn(".feed-controls-wrapper", css)
        self.assertIn("break-after: avoid", css)
        self.assertIn("break-inside: avoid", css)
        self.assertIn(".site-footer-inner.license-notice", css)
        self.assertIn(".tufte-fullwidth-figure", css)

    def test_seminars_and_courses_phase1_modules_videos_and_redirects(self) -> None:
        import re as _re

        # 1) Public Notes index (/seminars/index.html) renders all 5 physics tracks with zero noisy pill tags
        pub_idx = (PUBLIC_OUT / "seminars" / "index.html").read_text(encoding="utf-8")
        pub_soup = BeautifulSoup(pub_idx, "html.parser")
        self.assertEqual(pub_soup.find("h1").get_text(strip=True), "Notes")
        self.assertEqual(len(pub_soup.select(".seminar-badge, .seminar-badge-row, .seminar-part-tag")), 0)
        self.assertEqual(len(pub_soup.select(".seminar-card-eyebrow .seminar-topic-code")), 0)
        for noisy_pill in (
            "Self-contained module",
            "Recommended sequence",
            "Companion PDFs",
            "Interactive canvas",
        ):
            self.assertNotIn(noisy_pill, pub_idx)
        for track_title in (
            "Spin & Parton Foundations",
            "Kitaev & Multipolar Spin Liquids",
            "Non-Integrable Kitaev Layers",
            "Spin Liquid–Superconductor Hybrids",
            "Microscopic Models & Materials",
        ):
            self.assertIn(track_title, pub_soup.get_text())
        pub_tracks = [s.get("id") for s in pub_soup.select("section.seminar-track-section")]
        self.assertEqual(
            pub_tracks,
            [
                "track-algebraic-foundations",
                "track-pure-kitaev-layer",
                "track-non-integrable-kitaev-layer",
                "track-qsl-superconductor",
                "track-microscopic-derivations",
            ],
        )
        # Top Track Jump Bar matches all 5 tracks with standardized topic code prefixes
        jump_links = pub_soup.select("nav.seminar-track-nav a.seminar-track-jump")
        self.assertEqual(len(jump_links), 5)
        self.assertEqual(
            [a.get("href") for a in jump_links],
            [f"#{tid}" for tid in pub_tracks],
        )
        for prefix in ("FND", "KSL", "KMF", "KSL-SC", "MIC"):
            self.assertIn(prefix, pub_soup.select_one("nav.seminar-track-nav").get_text())

        fix_idx = (FIXTURE_OUT / "seminars" / "index.html").read_text(encoding="utf-8")
        fix_soup = BeautifulSoup(fix_idx, "html.parser")
        fix_tracks = [s.get("id") for s in fix_soup.select("section.seminar-track-section")]
        self.assertEqual(fix_tracks, pub_tracks)

        # 1b) Unified sequence cards per category, Topic Codes, explicit CTAs, and zero raw ASCII math on index
        t0_sec = pub_soup.find("section", id="track-algebraic-foundations")
        self.assertIsNotNone(t0_sec)
        self.assertEqual(len(t0_sec.select("article.seminar-module-card")), 2)
        self.assertEqual(len(t0_sec.select("ol.seminar-sequence-parts li a.seminar-part-link")), 6)
        t_pure_sec = pub_soup.find("section", id="track-pure-kitaev-layer")
        self.assertIsNotNone(t_pure_sec)
        self.assertEqual(len(t_pure_sec.select("article.seminar-module-card")), 1)
        self.assertEqual(len(t_pure_sec.select("ol.seminar-sequence-parts li a.seminar-part-link")), 4)
        t1_sec = pub_soup.find("section", id="track-non-integrable-kitaev-layer")
        self.assertIsNotNone(t1_sec)
        self.assertEqual(len(t1_sec.select("article.seminar-module-card")), 2)
        seq_card = t1_sec.select_one("article.seminar-module-card.mode-sequence-collection#course-majorana-scmft-foundations")
        self.assertIsNotNone(seq_card)
        self.assertEqual(len(seq_card.select("ol.seminar-sequence-parts li a.seminar-part-link")), 4)
        self.assertEqual(len(pub_soup.select("article.seminar-module-card")), 9)
        self.assertEqual(len(pub_soup.select(".seminar-card-prereq")), 0)
        for card in pub_soup.select("article.seminar-module-card"):
            self.assertIsNotNone(card.select_one("a.seminar-card-cta"), f"Missing CTA link on card: {card}")
        pub_idx_txt = pub_soup.find("main", id="main-content").get_text()
        for code in (
            "FND-101",
            "FND-102",
            "FND-103",
            "FND-201",
            "FND-202",
            "FND-203",
            "KSL-101",
            "KMF-101",
            "KMF-105",
            "KSL-SC-101",
            "KSL-SC-201",
            "KSL-SC-301",
            "KSL-SC-302",
            "MIC-101",
        ):
            self.assertIn(code, pub_idx_txt, f"Missing topic code {code!r} on seminars/index.html")
        for raw_clutter in ("115,200", "V_i", "U_ij", "Lhat^a", "Ohat", "j_eff=3/2", "c_- in", "C_2x/C_2y", "M \\ L"):
            self.assertNotIn(raw_clutter, pub_idx_txt, f"Unpolished token {raw_clutter!r} leaked onto seminars/index.html")
        # Track 4 Module 4 (interlayer QSL-SC Kondo derivation) is live in public build
        live_kondo = "seminars/microscopic-derivations/microscopic-qsl-sc-kondo-coupling.html"
        self.assertTrue((PUBLIC_OUT / live_kondo).is_file(), f"Missing live module in public build: {live_kondo}")

        # 2) All Track-0, Track-1 + Track-2 live modules render cleanly with full-width figures, zero mid-prose links, and privacy hygiene
        track0_slugs = (
            "majorana-spin-representation-theory",
            "clifford-algebras-and-majorana-embeddings",
            "spin-three-halves-integrability-and-qsl",
            "algebraic-projective-and-field-foundations",
            "gutzwiller-projection-and-2pi-actions",
            "finite-lattice-rigor-and-benchmarks",
        )
        track1_slugs = (
            "fixed-point-dynamics-and-basins",
            "scmft-part1-so4-spin-representations",
            "scmft-part2-hs-and-grassmannian",
            "scmft-part3-kkt-constraints-and-models",
            "scmft-part4-solvers-and-certificates",
            "bulk-phases-projection-and-rpa",
            "vortex-properties-ldos-and-interactions",
            "vortex-dynamics-mobility-and-scattering",
            "exact-sum-rules-and-topological-constraints",
        )
        track2_slugs = (
            "pure-kitaev-kinematics-walks-and-dos",
            "pure-kitaev-static-numerical-benchmarks",
            "pure-kitaev-exact-dynamics",
            "pure-kitaev-numerical-dynamics",
        )
        allowed_public_github_repos = {
            "lufreitas0000.github.io",
            "kitaev-mf",
            "kitaev-derivation",
            "KitaevDerivation.jl",
            "bosonize-lean",
        }
        forbidden_generic_tokens = ("drive.google.com", "/home/")
        all_live = [
            *[("algebraic-foundations", s) for s in track0_slugs],
            *[("non-integrable-kitaev-layer", s) for s in track1_slugs],
            *[("pure-kitaev-layer", s) for s in track2_slugs],
        ]
        for track_dir, slug in all_live:
            pub_path = PUBLIC_OUT / "seminars" / track_dir / f"{slug}.html"
            self.assertTrue(pub_path.is_file(), f"Missing published seminar module: {track_dir}/{slug}")
            raw = pub_path.read_text(encoding="utf-8")
            raw_lower = raw.lower()
            for tok in (*FORBIDDEN_PRIVATE_TOKENS, *forbidden_generic_tokens):
                self.assertNotIn(tok.lower(), raw_lower, f"Private token {tok!r} leaked in seminar {slug}")
            for repo_slug in _re.findall(r"github\.com/lufreitas0000/([A-Za-z0-9_.-]+)", raw):
                self.assertIn(
                    repo_slug,
                    allowed_public_github_repos,
                    f"Non-allowlisted/private GitHub repo URL {repo_slug!r} found in public seminar {slug}",
                )
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.select(".seminar-badge, .seminar-badge-row, .seminar-part-tag")), 0)
            back_link = soup.select_one("a.directional-back-link")
            self.assertIsNotNone(back_link, f"Missing directional back-link in {slug}")
            self.assertEqual(back_link.get_text(strip=True), "← Back to Notes")
            footer_back = soup.select_one("p.seminar-back-link a")
            self.assertIsNotNone(footer_back, f"Missing footer back-link in {slug}")
            self.assertEqual(footer_back.get_text(strip=True), "← All Notes")
            main_txt = soup.find("main", id="main-content").get_text()
            code_badge = soup.select_one(".seminar-topic-code")
            self.assertIsNotNone(code_badge, f"Missing topic code badge in {slug}")
            expected_prefix = {
                "algebraic-foundations": "FND-",
                "pure-kitaev-layer": "KSL-",
                "non-integrable-kitaev-layer": "KMF-",
            }[track_dir]
            self.assertTrue(
                code_badge.get_text(strip=True).startswith(expected_prefix),
                f"Unexpected topic code {code_badge.get_text(strip=True)!r} in {slug}",
            )
            self.assertRegex(
                main_txt,
                r"Updated:\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+UTC",
                f"Expected full date-time Updated stamp in {slug}",
            )
            conv_drawer = soup.select_one("details.seminar-conventions-drawer")
            self.assertIsNotNone(conv_drawer, f"Missing glossary/conventions drawer in {slug}")
            self.assertFalse(conv_drawer.has_attr("open"), f"Glossary drawer must start collapsed in {slug}")
            self.assertIn("Glossary, conventions & module info", conv_drawer.find("summary").get_text())
            wide_figs = soup.select("figure.tufte-fullwidth-figure")
            if slug != "finite-lattice-rigor-and-benchmarks":
                self.assertGreaterEqual(len(wide_figs), 1, f"Expected fullwidth figure in {slug}")
            for fig in wide_figs:
                img = fig.find("img")
                self.assertIsNotNone(img)
                self.assertTrue(
                    (pub_path.parent / img["src"]).resolve().is_file(),
                    f"Missing figure asset {img['src']} in {slug}",
                )
            body_ps = soup.select(".tufte-main > p")
            self.assertGreaterEqual(len(body_ps), 4, f"Too few body paragraphs in {slug}")
            for p_el in body_ps:
                self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {slug}: {p_el}")
            for el in soup.select("main p, main figcaption, main .seminar-callout"):
                txt = el.get_text()
                self.assertNotIn("**", txt, f"Raw bold markdown leaked in {slug}: {txt[:120]}")
                self.assertNotIn("`", txt, f"Raw backtick markdown leaked in {slug}: {txt[:120]}")
            for a_el in soup.select("main a[href]"):
                href = a_el.get("href", "")
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                self.assertTrue(
                    (pub_path.parent / href).resolve().is_file(),
                    f"Broken relative link {href!r} in seminar {slug}",
                )

        # 2b) Parton Gauge Theory sequence (FND-201..203) splits cleanly with Companion PDF, arXiv links, zero \bm, and 4 appendix drawers
        alg_path = (
            PUBLIC_OUT / "seminars" / "algebraic-foundations" / "algebraic-projective-and-field-foundations.html"
        )
        alg_soup = BeautifulSoup(alg_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIn("FND-201", alg_soup.get_text())
        self.assertIn("Part 1 of 3", alg_soup.get_text())
        self.assertIn("Companion PDF", alg_soup.get_text())
        self.assertNotIn("like introducing vector potentials", alg_soup.get_text())
        self.assertNotIn("This self-contained course note", alg_soup.get_text())
        self.assertGreaterEqual(len(alg_soup.select("a.seminar-ref-chip")), 4)
        for chip in alg_soup.select("a.seminar-ref-chip"):
            self.assertIn("arxiv.org/abs/", chip.get("href", ""))
        alg_cover = alg_soup.select_one("figure.tufte-fullwidth-figure.vibe-art img")
        self.assertIsNotNone(alg_cover, "Expected bespoke text-free cover SVG on FND-201")
        self.assertEqual((alg_path.parent / alg_cover["src"]).resolve().name, "cover-fnd-parton-gauge.svg")
        alg_figs = alg_soup.select("figure.tufte-fullwidth-figure.labeled-svg img")
        self.assertEqual(len(alg_figs), 1)
        self.assertEqual((alg_path.parent / alg_figs[0]["src"]).resolve().name, "qsl-functorial-projection-and-howe.svg")
        alg_h2_ids = {h2.get("id") for h2 in alg_soup.select("main h2")}
        self.assertEqual(
            alg_h2_ids,
            {"two-traditions", "parton-counting-and-gauge", "projective-symmetries-and-anyons", "references"},
        )

        fnd202_path = PUBLIC_OUT / "seminars" / "algebraic-foundations" / "gutzwiller-projection-and-2pi-actions.html"
        fnd202_soup = BeautifulSoup(fnd202_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIn("FND-202", fnd202_soup.get_text())
        self.assertIn("Part 2 of 3", fnd202_soup.get_text())
        self.assertNotIn("\\bm{", fnd202_path.read_text(encoding="utf-8"))
        fnd202_cover = fnd202_soup.select_one("figure.tufte-fullwidth-figure.vibe-art img")
        self.assertIsNotNone(fnd202_cover, "Expected bespoke text-free cover SVG on FND-202")
        self.assertEqual((fnd202_path.parent / fnd202_cover["src"]).resolve().name, "cover-fnd-parton-gauge.svg")
        fnd202_figs = fnd202_soup.select("figure.tufte-fullwidth-figure.labeled-svg img")
        self.assertEqual(len(fnd202_figs), 1)
        self.assertEqual((fnd202_path.parent / fnd202_figs[0]["src"]).resolve().name, "qsl-projective-cohomology-and-2pi.svg")

        fnd203_path = PUBLIC_OUT / "seminars" / "algebraic-foundations" / "finite-lattice-rigor-and-benchmarks.html"
        fnd203_soup = BeautifulSoup(fnd203_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIn("FND-203", fnd203_soup.get_text())
        self.assertIn("Part 3 of 3", fnd203_soup.get_text())
        self.assertNotIn("\\bm{", fnd203_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(fnd203_soup.select("figure.tufte-fullwidth-figure img")), 2)
        self.assertIsNotNone(fnd203_soup.select_one(".tufte-section-wide-figures"))

        all_fnd_drawers: list[str] = []
        for fslug in track0_slugs:
            fp = PUBLIC_OUT / "seminars" / "algebraic-foundations" / f"{fslug}.html"
            fsoup = BeautifulSoup(fp.read_text(encoding="utf-8"), "html.parser")
            self.assertIn("Companion PDF", fsoup.get_text(), f"Missing Companion PDF on {fslug}")
            all_fnd_drawers.extend(d.get("id", "") for d in fsoup.select("details.seminar-appendix-drawer"))
        self.assertEqual(
            all_fnd_drawers,
            [
                "drawer-embeddings-m4-m6",
                "drawer-fock-ladders-spin32",
                "drawer-box15-models",
                "appendix-a-representation-and-centers",
                "appendix-b-functorial-kinematics",
                "appendix-c-measures-and-2pi",
                "appendix-d-numerics-and-formalization",
            ],
        )
        self.assertTrue(fnd203_soup.select("details.seminar-appendix-drawer .table-wrapper > table"))

        # 2c) Spin & Majorana sequence (FND-101..103): FND-101 physical O_h plate, FND-102 repaired Majorana cover + Tufte Wiki sidenotes
        msr_path = (
            PUBLIC_OUT / "seminars" / "algebraic-foundations" / "majorana-spin-representation-theory.html"
        )
        msr_soup = BeautifulSoup(msr_path.read_text(encoding="utf-8"), "html.parser")
        msr_txt = msr_soup.get_text()
        self.assertIn("FND-101", msr_txt)
        self.assertIn("Part 1 of 3", msr_txt)
        self.assertIn("Companion PDF", msr_txt)
        self.assertNotIn("When physicists write", msr_txt)
        self.assertIn("\\Lambda = (V, E)", msr_txt)
        self.assertIn("O_h", msr_txt)
        cover_fig = msr_soup.select_one("figure.tufte-fullwidth-figure.vibe-art img")
        self.assertIsNotNone(cover_fig, "Expected flagship text-free physical cover art SVG on FND-101")
        cover_svg_file = (msr_path.parent / cover_fig["src"]).resolve()
        self.assertEqual(cover_svg_file.name, "res-octahedron-clean.svg")
        cover_root = ET.parse(cover_svg_file).getroot()
        cover_text_nodes = [
            el.tag for el in cover_root.iter() if el.tag.endswith(("}text", "}tspan")) or el.tag in ("text", "tspan")
        ]
        self.assertEqual(len(cover_text_nodes), 0, "FND-101 cover SVG must remain strictly text-free")
        ref_chips = msr_soup.select("a.seminar-ref-chip")
        self.assertEqual(len(ref_chips), 7)
        for chip in ref_chips:
            self.assertIn("arxiv.org/abs/", chip.get("href", ""))
        msr_drawer = msr_soup.select_one("details.seminar-conventions-drawer")
        self.assertIsNotNone(msr_drawer)
        self.assertIn("[Theorem]", msr_drawer.get_text())
        self.assertGreaterEqual(len(msr_drawer.select("a.glossary-wiki-link")), 5)
        self.assertGreaterEqual(len(msr_soup.select("details.tufte-sidenote a.glossary-wiki-link")), 7)
        self.assertEqual(len(msr_soup.select("details.tufte-sidenote span.glossary-wiki-planned[data-wiki-slug]")), 0)
        self.assertNotIn("github.com/lufreitas0000/lufreitas0000.github.io/issues/", msr_path.read_text(encoding="utf-8"))
        self.assertIn("1.4 Why", msr_txt)

        fnd102_path = PUBLIC_OUT / "seminars" / "algebraic-foundations" / "clifford-algebras-and-majorana-embeddings.html"
        fnd102_soup = BeautifulSoup(fnd102_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIn("FND-102", fnd102_soup.get_text())
        self.assertIn("Part 2 of 3", fnd102_soup.get_text())
        fnd102_cover = fnd102_soup.select_one("figure.tufte-fullwidth-figure.vibe-art img")
        self.assertIsNotNone(fnd102_cover, "Expected repaired text-free Majorana cover SVG on FND-102")
        self.assertEqual((fnd102_path.parent / fnd102_cover["src"]).resolve().name, "majorana-spin-cover-art.svg")
        self.assertGreaterEqual(len(fnd102_soup.select("details.tufte-sidenote a.glossary-wiki-link")), 4)
        self.assertEqual(len(fnd102_soup.select("details.tufte-sidenote span.glossary-wiki-planned[data-wiki-slug]")), 0)

        fnd103_path = PUBLIC_OUT / "seminars" / "algebraic-foundations" / "spin-three-halves-integrability-and-qsl.html"
        fnd103_soup = BeautifulSoup(fnd103_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIn("FND-103", fnd103_soup.get_text())
        self.assertIn("Part 3 of 3", fnd103_soup.get_text())
        fnd103_cover = fnd103_soup.select_one("figure.tufte-fullwidth-figure.vibe-art img")
        self.assertIsNotNone(fnd103_cover, "Expected bespoke text-free cover SVG on FND-103")
        self.assertEqual((fnd103_path.parent / fnd103_cover["src"]).resolve().name, "cover-fnd-spin32-quartet.svg")
        fnd103_figs = fnd103_soup.select("figure.tufte-fullwidth-figure.labeled-svg img")
        self.assertEqual(len(fnd103_figs), 1)
        self.assertEqual((fnd103_path.parent / fnd103_figs[0]["src"]).resolve().name, "majorana-spin32-oh-and-box15.svg")

        for old_slug in ("majorana-spin-representation-theory", "algebraic-projective-and-field-foundations"):
            redir_path = PUBLIC_OUT / "seminars" / "non-integrable-kitaev-layer" / f"{old_slug}.html"
            self.assertTrue(redir_path.is_file(), f"Missing legacy redirect: {redir_path}")
            redir_txt = redir_path.read_text(encoding="utf-8")
            self.assertIn(f"../algebraic-foundations/{old_slug}.html", redir_txt)

        # 2d) KSL-101..104 carry verified arXiv source chips and zero meta-chatter / internal jargon leaks
        for kslug in track2_slugs:
            kpath = PUBLIC_OUT / "seminars" / "pure-kitaev-layer" / f"{kslug}.html"
            ksoup = BeautifulSoup(kpath.read_text(encoding="utf-8"), "html.parser")
            ktxt = ksoup.get_text()
            kchips = ksoup.select("a.seminar-ref-chip")
            self.assertGreaterEqual(len(kchips), 5, f"Expected >= 5 arXiv chips in {kslug}")
            for chip in kchips:
                self.assertIn("arxiv.org/abs/", chip.get("href", ""), f"Non-arXiv chip in {kslug}")
            for bad in ("This self-contained module", "Lakatosian falsifier", "non-LLM falsifier", "\\kappa_{\\mathrm{KWG}}", "\\kappa_{\\mathrm{KCS}}"):
                self.assertNotIn(bad, ktxt, f"Unscrubbed token {bad!r} in {kslug}")

        # 2e) KMF-101..109 carry verified arXiv source chips, zero meta-chatter / \bm leaks, and KMF-107 has #takeaways
        for kmslug in track1_slugs:
            kmpath = PUBLIC_OUT / "seminars" / "non-integrable-kitaev-layer" / f"{kmslug}.html"
            kmraw = kmpath.read_text(encoding="utf-8")
            kmsoup = BeautifulSoup(kmraw, "html.parser")
            kmtxt = kmsoup.get_text()
            kmchips = kmsoup.select("a.seminar-ref-chip")
            self.assertGreaterEqual(len(kmchips), 4, f"Expected >= 4 arXiv chips in {kmslug}")
            for chip in kmchips:
                self.assertIn("arxiv.org/abs/", chip.get("href", ""), f"Non-arXiv chip in {kmslug}")
            for bad in (
                "This self-contained",
                "This standalone seminar",
                "This closing post",
                "PhD-extension program",
                "in the Feed",
                "\\bm{",
            ):
                self.assertNotIn(bad, kmraw, f"Unscrubbed token {bad!r} in {kmslug}")
                self.assertNotIn(bad, kmtxt, f"Unscrubbed text {bad!r} in {kmslug}")
        kmf107_soup = BeautifulSoup(
            (PUBLIC_OUT / "seminars" / "non-integrable-kitaev-layer" / "vortex-properties-ldos-and-interactions.html").read_text(encoding="utf-8"),
            "html.parser",
        )
        self.assertIsNotNone(kmf107_soup.find("h2", id="takeaways"))

        # 3) Flagship Fixed-Point Dynamics module (KMF-105) embeds all 4 24 fps MP4 videos, fig07-fig10, + live #kmf-relaxation canvas
        fp_path = PUBLIC_OUT / "seminars" / "non-integrable-kitaev-layer" / "fixed-point-dynamics-and-basins.html"
        fp_soup = BeautifulSoup(fp_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIn("KMF-105", fp_soup.get_text())
        self.assertIn("Part 1 of 5", fp_soup.get_text())
        videos = fp_soup.select("figure.seminar-video-figure video")
        self.assertEqual(len(videos), 4)
        for v in videos:
            self.assertTrue((fp_path.parent / v["poster"]).resolve().is_file())
            src_el = v.find("source")
            self.assertIsNotNone(src_el)
            self.assertTrue((fp_path.parent / src_el["src"]).resolve().is_file())
        for fig_name in (
            "scmft-fig07-bloch-modes-and-wick-channels.png",
            "scmft-fig08-thermal-pitchfork-and-gauge-twins.png",
            "scmft-fig09-damping-stability-window-and-cobweb.png",
            "scmft-fig10-weak-field-morse-barrier-and-ball.png",
        ):
            self.assertTrue((PUBLIC_OUT / "assets" / "img" / "seminars" / fig_name).is_file(), fig_name)
        # Canonical #kmf-relaxation sandbox lives exclusively in KMF-105 (fp_path)
        fp_soup = BeautifulSoup(fp_path.read_text(encoding="utf-8"), "html.parser")
        island = fp_soup.find("figure", id="kmf-relaxation")
        self.assertIsNotNone(island, fp_path)
        self.assertFalse(island.find("img").has_attr("hidden"))
        self.assertTrue(island.find("canvas").has_attr("hidden"))
        script = fp_soup.find("script", src="../../assets/js/kitaev_relaxation_flow.mjs")
        self.assertIsNotNone(script)
        self.assertEqual(script.get("type"), "module")
        self.assertTrue((fp_path.parent / script["src"]).resolve().is_file())

        # KMF-104 uses static Track A/B purification schematic + cross-link to KMF-105 (no duplicate #kmf-relaxation)
        kmf104_path = PUBLIC_OUT / "seminars" / "non-integrable-kitaev-layer" / "scmft-part4-solvers-and-certificates.html"
        kmf104_soup = BeautifulSoup(kmf104_path.read_text(encoding="utf-8"), "html.parser")
        self.assertIsNone(kmf104_soup.find(id="kmf-relaxation"), kmf104_path)
        self.assertIsNone(kmf104_soup.find("script", src="../../assets/js/kitaev_relaxation_flow.mjs"), kmf104_path)
        static_fig = kmf104_soup.find("figure", id="kmf-track-ab-purification")
        self.assertIsNotNone(static_fig, kmf104_path)
        self.assertIsNotNone(
            kmf104_soup.find("a", href=lambda h: isinstance(h, str) and "fixed-point-dynamics-and-basins.html" in h),
            kmf104_path,
        )

        # 3b) Vortex Properties module embeds 24 fps chiral separation MP4 + live #kmf-vortex-explorer canvas + badge
        vp_path = PUBLIC_OUT / "seminars" / "non-integrable-kitaev-layer" / "vortex-properties-ldos-and-interactions.html"
        vp_soup = BeautifulSoup(vp_path.read_text(encoding="utf-8"), "html.parser")
        vp_videos = vp_soup.select("figure.seminar-video-figure video")
        self.assertEqual(len(vp_videos), 1)
        self.assertTrue((vp_path.parent / vp_videos[0]["poster"]).resolve().is_file())
        self.assertTrue((vp_path.parent / vp_videos[0].find("source")["src"]).resolve().is_file())
        vp_island = vp_soup.find("figure", id="kmf-vortex-explorer")
        self.assertIsNotNone(vp_island)
        self.assertFalse(vp_island.find("img").has_attr("hidden"))
        self.assertTrue(vp_island.find("canvas").has_attr("hidden"))
        vp_script = vp_soup.find("script", src="../../assets/js/kitaev_vortex_explorer.mjs")
        self.assertIsNotNone(vp_script)
        self.assertEqual(vp_script.get("type"), "module")
        self.assertTrue((vp_path.parent / vp_script["src"]).resolve().is_file())
        for img_name in (
            "nm-m7-gutzwiller-vison-potential-and-lahtinen-mzm.png",
            "nm-m7-ldos-disorder-and-vacancy-kkt.png",
            "nm-m8-vison-hopping-interference-and-bands.png",
            "nm-m8-majorana-scattering-mobility-and-lifetime.png",
            "nm-m9-spectral-lmi-and-solvable-sum-rules.png",
            "nm-m9-global-parity-gauss-and-holonomy-map.png",
        ):
            self.assertTrue((PUBLIC_OUT / "assets" / "img" / "seminars" / img_name).is_file(), img_name)

        # Track-2 Module 1 interactive #kwg-orthocenter island
        pk1_path = PUBLIC_OUT / "seminars" / "pure-kitaev-layer" / "pure-kitaev-kinematics-walks-and-dos.html"
        pk1_soup = BeautifulSoup(pk1_path.read_text(encoding="utf-8"), "html.parser")
        kwg_island = pk1_soup.find("figure", id="kwg-orthocenter")
        self.assertIsNotNone(kwg_island)
        self.assertFalse(kwg_island.find("img").has_attr("hidden"))
        self.assertTrue(kwg_island.find("canvas").has_attr("hidden"))
        self.assertTrue(kwg_island.select_one(".kwg-controls").has_attr("hidden"))
        for rng in kwg_island.select('input[type="range"]'):
            self.assertEqual(rng.get("step"), "0.001")
        kwg_script = pk1_soup.find("script", src="../../assets/js/kitaev_walk_orthocenter.mjs")
        self.assertIsNotNone(kwg_script)
        self.assertEqual(kwg_script.get("type"), "module")
        self.assertTrue((pk1_path.parent / kwg_script["src"]).resolve().is_file())

        # Track-2 Module 3 exact 24 fps two-vison quench video
        pk3_path = PUBLIC_OUT / "seminars" / "pure-kitaev-layer" / "pure-kitaev-exact-dynamics.html"
        pk3_soup = BeautifulSoup(pk3_path.read_text(encoding="utf-8"), "html.parser")
        pk3_vids = pk3_soup.select("figure.seminar-video-figure video")
        self.assertEqual(len(pk3_vids), 1)
        self.assertTrue((pk3_path.parent / pk3_vids[0]["poster"]).resolve().is_file())
        self.assertTrue((pk3_path.parent / pk3_vids[0].find("source")["src"]).resolve().is_file())

        # 4) Fragment-preserving redirects exist at old /notes/feed/scmft-part*.html URLs
        scmft_part_slugs = (
            "scmft-part1-so4-spin-representations",
            "scmft-part2-hs-and-grassmannian",
            "scmft-part3-kkt-constraints-and-models",
            "scmft-part4-solvers-and-certificates",
        )
        for part_slug in scmft_part_slugs:
            redir_path = PUBLIC_OUT / "notes" / "feed" / f"{part_slug}.html"
            self.assertTrue(redir_path.is_file(), f"Missing redirect stub for {part_slug}")
            redir_raw = redir_path.read_text(encoding="utf-8")
            self.assertIn("window.location.hash", redir_raw)
            expected_target = f"../../seminars/non-integrable-kitaev-layer/{part_slug}.html"
            self.assertIn(expected_target, redir_raw)

        # 4b) Chronological Feed announcement for Track 1 completion links cleanly to all 4 new modules
        ann_path = PUBLIC_OUT / "notes" / "feed" / "announcement-non-integrable-kitaev-vortices-and-sum-rules.html"
        self.assertTrue(ann_path.is_file(), ann_path)
        ann_soup = BeautifulSoup(ann_path.read_text(encoding="utf-8"), "html.parser")
        for new_slug in track1_slugs[6:]:
            expected_href = f"../../seminars/non-integrable-kitaev-layer/{new_slug}.html"
            self.assertIsNotNone(ann_soup.find("a", href=expected_href), expected_href)

        # 5) All 4 tracks' interactive scripts stay strictly isolated from non-seminar root pages
        for page in ("index.html", "research.html", "about.html"):
            html_txt = (PUBLIC_OUT / page).read_text(encoding="utf-8")
            self.assertNotIn('id="kmf-relaxation"', html_txt)
            self.assertNotIn('id="kmf-vortex-explorer"', html_txt)
            self.assertNotIn('id="kwg-orthocenter"', html_txt)
            self.assertNotIn('id="kslsc-lateral-explorer"', html_txt)
            self.assertNotIn('id="kd-sw-explorer"', html_txt)
            self.assertNotIn("kitaev_relaxation_flow.mjs", html_txt)
            self.assertNotIn("kitaev_vortex_explorer.mjs", html_txt)
            self.assertNotIn("kitaev_walk_orthocenter.mjs", html_txt)
            self.assertNotIn("kslsc_lateral_explorer.mjs", html_txt)
            self.assertNotIn("kd_superexchange_explorer.mjs", html_txt)

    def test_microscopic_derivations_track_modules_widget_and_privacy(self) -> None:
        md_slugs = (
            "microscopic-spin-half-derivation",
            "microscopic-charge-density-validity-and-ring-exchange",
            "microscopic-spin-three-halves-quartets-and-materials",
            "microscopic-qsl-sc-kondo-coupling",
        )
        kondo_html = (PUBLIC_OUT / "seminars/microscopic-derivations/microscopic-qsl-sc-kondo-coupling.html").read_text(encoding="utf-8")
        self.assertIn("mic-104-interfacial-kondo-geometry.svg", kondo_html)
        self.assertIn("md-m4-d5-vs-d1-kondo-anisotropy-and-octupoles.png", kondo_html)
        # Wave 2B P0 verification on MIC-104: corrected dipole sign, arXiv IDs, related module slug, and track prose
        self.assertIn("2\\mathbf{S} + \\mathbf{L}", kondo_html)
        self.assertIn("2\\mathbf{S} - \\mathbf{l}", kondo_html)
        self.assertNotIn("2\\mathbf{S} - \\mathbf{L}", kondo_html)
        self.assertIn("1710.09381", kondo_html)
        self.assertIn("2108.07722", kondo_html)
        self.assertNotIn("1710.06448", kondo_html)
        self.assertNotIn("2107.01211", kondo_html)
        self.assertIn("qsl-sc-problem-statement-and-geometries.html", kondo_html)
        self.assertNotIn("in Track 2", kondo_html)
        forbidden_tokens = (
            *FORBIDDEN_PRIVATE_TOKENS,
            "drive.google.com",
            "/home/",
            "kitaev-derivation-spin32",
            "qsl-microscopic-models",
            "quadrupolar-ksl-sc",
            "ksl-sc-bilayer",
            "kitaev-lateral-junction",
            "kitaev-walk-geometry",
            "kitaev-numerics",
            "kitaev-coherent-spectroscopy",
            "finite-qmb",
            "hc-16",
            "hc-14",
            "uow-",
            "sup-",
            "pr #",
        )
        hidden_kd_svgs = (
            "kd-t2g-multiplets-and-charge-density.svg",
            "kd-adiabatic-g-validity-and-intruders.svg",
        )

        # 1) All 3 standalone modules exist, pass strict privacy & HTML hygiene, and resolve all figures/links
        for slug in md_slugs:
            pub_path = PUBLIC_OUT / "seminars" / "microscopic-derivations" / f"{slug}.html"
            self.assertTrue(pub_path.is_file(), f"Missing published Track 4 module: {slug}")
            raw = pub_path.read_text(encoding="utf-8")
            raw_lower = raw.lower()
            for tok in forbidden_tokens:
                self.assertNotIn(tok.lower(), raw_lower, f"Private/internal token {tok!r} leaked in {slug}")
            for hsvg in hidden_kd_svgs:
                self.assertNotIn(hsvg, raw, f"Hidden draft SVG {hsvg!r} referenced in {slug}")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.select(".seminar-badge, .seminar-badge-row, .seminar-part-tag")), 0)
            code_badge = soup.select_one(".seminar-topic-code")
            self.assertIsNotNone(code_badge, f"Missing topic code badge in {slug}")
            self.assertTrue(
                code_badge.get_text(strip=True).startswith("MIC-"),
                f"Expected MIC- topic code in {slug}, got {code_badge.get_text(strip=True)!r}",
            )
            self.assertRegex(
                soup.get_text(),
                r"Updated:\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+UTC",
                f"Expected full date-time Updated stamp in {slug}",
            )
            self.assertNotIn("**", soup.get_text(), f"Raw markdown bold token in {slug}")
            wide_figs = soup.select("figure.tufte-fullwidth-figure.labeled-svg")
            self.assertGreaterEqual(len(wide_figs), 1, f"Missing fullwidth figure in {slug}")
            for fig in wide_figs:
                img = fig.find("img")
                self.assertIsNotNone(img)
                self.assertTrue(
                    (pub_path.parent / img["src"]).resolve().is_file(),
                    f"Missing figure asset {img['src']} in {slug}",
                )
            body_ps = soup.select(".tufte-main > p")
            self.assertGreaterEqual(len(body_ps), 3, f"Too few body paragraphs in {slug}")
            for p_el in body_ps:
                self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {slug}: {p_el}")
            for a_el in soup.select("main a[href]"):
                href = a_el.get("href", "")
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                self.assertTrue(
                    (pub_path.parent / href).resolve().is_file(),
                    f"Broken relative link {href!r} in {slug}",
                )
            ref_chips = soup.select("a.seminar-ref-chip")
            arxiv_chips = [c for c in ref_chips if "arxiv.org/abs/" in c.get("href", "")]
            self.assertGreaterEqual(len(arxiv_chips), 5, f"Expected >= 5 arXiv source chips in {slug}")
            for chip in ref_chips:
                self.assertNotIn("doi.org/", chip.get("href", ""), f"Paywalled DOI source chip in {slug}")
            self.assertNotIn("This self-contained module", raw)

        # 2) All 3 new seminar PNGs exist in public build; both hidden kd draft SVGs stay absent
        for name in (
            "md-m1-t2g5-multiplets-bias-and-soc.png",
            "md-m2-charge-density-validity-and-ring.png",
            "md-m3-spin32-quartet-multipolar-and-materials.png",
        ):
            self.assertTrue((PUBLIC_OUT / "assets" / "img" / "seminars" / name).is_file(), f"Missing {name}")
        for hsvg in hidden_kd_svgs:
            self.assertFalse((PUBLIC_OUT / "assets" / "img" / "gallery" / "feed" / hsvg).exists())

        # 3) Module 01 mounts #kd-sw-explorer with static SVG fallback, hidden canvas, module JS, and index badge
        m1_path = PUBLIC_OUT / "seminars" / "microscopic-derivations" / "microscopic-spin-half-derivation.html"
        m1_soup = BeautifulSoup(m1_path.read_text(encoding="utf-8"), "html.parser")
        island = m1_soup.find("figure", id="kd-sw-explorer")
        self.assertIsNotNone(island)
        self.assertFalse(island.find("img", class_="kd-sw-static").has_attr("hidden"))
        self.assertTrue(island.find("canvas").has_attr("hidden"))
        script = m1_soup.find("script", src="../../assets/js/kd_superexchange_explorer.mjs")
        self.assertIsNotNone(script)
        self.assertEqual(script.get("type"), "module")
        self.assertTrue((m1_path.parent / script["src"]).resolve().is_file())
        self.assertTrue((PUBLIC_OUT / "assets" / "img" / "islands" / "kd-sw-explorer-static.svg").is_file())

        sem_idx = BeautifulSoup((PUBLIC_OUT / "seminars" / "index.html").read_text(encoding="utf-8"), "html.parser")
        md_sec = sem_idx.find("section", id="track-microscopic-derivations")
        self.assertIsNotNone(md_sec)
        self.assertEqual(len(md_sec.select("article.seminar-module-card")), 1)
        self.assertEqual(len(md_sec.select("ol.seminar-sequence-parts li a.seminar-part-link")), 4)

        # 4) Chronological Feed announcement links all 4 live Track 4 modules cleanly
        ann_path = PUBLIC_OUT / "notes" / "feed" / "announcement-microscopic-derivations-seminars.html"
        self.assertTrue(ann_path.is_file())
        ann_raw = ann_path.read_text(encoding="utf-8")
        for slug in md_slugs:
            self.assertIn(f"../../seminars/microscopic-derivations/{slug}.html", ann_raw)

    def test_qsl_superconductor_track_modules_widget_and_privacy(self) -> None:
        qsl_sc_expected = (
            ("qsl-sc-problem-statement-and-geometries", "KSL-SC-101"),
            ("qsl-sc-course-part2-superconducting-vortices-and-proximity", "KSL-SC-102"),
            ("qsl-sc-review-aasen2020-and-defects", "KSL-SC-103"),
            ("qsl-sc-side-by-side-layers", "KSL-SC-104"),
            ("qsl-sc-bilayer-bulk-phases", "KSL-SC-201"),
            ("qsl-sc-bilayer-with-vortices", "KSL-SC-202"),
            ("qsl-sc-course-part4-quartet-solvable-model-and-vorticity", "KSL-SC-203"),
            ("qsl-sc-course-part5-electron-detection-and-host-parity", "KSL-SC-204"),
        )
        forbidden_tokens = (
            *FORBIDDEN_PRIVATE_TOKENS,
            "drive.google.com",
            "/home/",
            "ksl-sc-bilayer",
            "quadrupolar-ksl-sc",
            "kitaev-lateral-junction",
            "kitaev-walk-geometry",
            "kitaev-numerics",
            "kitaev-coherent-spectroscopy",
            "hc-16",
            "hc-14",
            "hc-lj-",
            "ksb-",
            "uow-",
            "sup-",
            "pr #",
            "39-anchor",
            "plot02",
            "probes 1a",
            "dec2b",
            "opt_m08",
        )
        hidden_series_e_svgs = (
            "kslsc-bilayer-kondo-pairing-architecture.svg",
            "kslsc-bulk-phases-rpa-and-projection.svg",
            "kslsc-vison-vortex-winding-and-probes.svg",
            "kslsc-vison-trapping-and-finite-t.svg",
        )

        # 1) All 8 deduplicated KSL-SC modules exist, pass strict privacy/HTML/P0 hygiene, and resolve all figures/links
        for slug, expected_code in qsl_sc_expected:
            pub_path = PUBLIC_OUT / "seminars" / "qsl-superconductor" / f"{slug}.html"
            self.assertTrue(pub_path.is_file(), f"Missing published QSL+SC module: {slug}")
            raw = pub_path.read_text(encoding="utf-8")
            raw_lower = raw.lower()
            for tok in forbidden_tokens:
                self.assertNotIn(tok.lower(), raw_lower, f"Private/internal token {tok!r} leaked in {slug}")
            for hsvg in hidden_series_e_svgs:
                self.assertNotIn(hsvg, raw, f"Hidden Series-E SVG {hsvg!r} referenced in {slug}")
            self.assertNotIn("\\kappa_{\\mathrm{solver}}", raw, f"Undefined solver kappa in {slug}")
            self.assertNotIn("\\sgn(", raw, f"Non-standard \\sgn macro in {slug}")
            self.assertNotIn("``leaks''", raw, f"TeX-style double-backtick quotes in {slug}")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.select(".seminar-badge, .seminar-badge-row, .seminar-part-tag")), 0)
            code_badge = soup.select_one(".seminar-topic-code")
            self.assertIsNotNone(code_badge, f"Missing topic code badge in {slug}")
            self.assertEqual(
                code_badge.get_text(strip=True),
                expected_code,
                f"Expected topic code {expected_code} in {slug}, got {code_badge.get_text(strip=True)!r}",
            )
            self.assertRegex(
                soup.get_text(),
                r"Updated:\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+UTC",
                f"Expected full date-time Updated stamp in {slug}",
            )
            rendered_txt = soup.get_text()
            self.assertNotIn("**", rendered_txt, f"Raw markdown bold token in {slug}")
            self.assertNotIn("`", rendered_txt, f"Raw markdown backtick in {slug}")
            wide_figs = soup.select("figure.tufte-fullwidth-figure.labeled-svg")
            self.assertGreaterEqual(len(wide_figs), 1, f"Missing fullwidth figure in {slug}")
            for fig in wide_figs:
                img = fig.find("img")
                self.assertIsNotNone(img)
                self.assertTrue(
                    (pub_path.parent / img["src"]).resolve().is_file(),
                    f"Missing figure asset {img['src']} in {slug}",
                )
            body_ps = soup.select(".tufte-main > p")
            self.assertGreaterEqual(len(body_ps), 3, f"Too few body paragraphs in {slug}")
            for p_el in body_ps:
                self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {slug}: {p_el}")
            for a_el in soup.select("main a[href]"):
                href = a_el.get("href", "")
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                self.assertTrue(
                    (pub_path.parent / href).resolve().is_file(),
                    f"Broken relative link {href!r} in {slug}",
                )

        # 2) All 5 seminar PNGs absent/present parity & 0 hidden SVGs leaked
        for idx, name in enumerate(
            (
                "qs-m1-geometries-and-universality-map.png",
                "qs-m2-qhe-sc-qsl-and-line-defect-bridge.png",
                "qs-m3-lateral-unequal-v-eft-and-hypotheses.png",
                "qs-m4-bilayer-bulk-projection-and-rpa.png",
                "qs-m5-bilayer-vortex-eft-and-spectroscopy.png",
            ),
            start=1,
        ):
            self.assertTrue((PUBLIC_OUT / "assets" / "img" / "seminars" / name).is_file(), f"Missing qs-m{idx}: {name}")
        for hsvg in hidden_series_e_svgs:
            self.assertFalse((PUBLIC_OUT / "assets" / "img" / "gallery" / "feed" / hsvg).exists())

        # 3) Lateral explorer island mounts on KSL-SC-104 and seminars/index.html renders 2x4 sequence cards + deck CTA
        m3_path = PUBLIC_OUT / "seminars" / "qsl-superconductor" / "qsl-sc-side-by-side-layers.html"
        m3_soup = BeautifulSoup(m3_path.read_text(encoding="utf-8"), "html.parser")
        island = m3_soup.find("figure", id="kslsc-lateral-explorer")
        self.assertIsNotNone(island)
        self.assertFalse(island.find("img", class_="kslsc-lateral-static").has_attr("hidden"))
        self.assertTrue(island.find("canvas").has_attr("hidden"))
        script = m3_soup.find("script", src="../../assets/js/kslsc_lateral_explorer.mjs")
        self.assertIsNotNone(script)
        self.assertEqual(script.get("type"), "module")
        self.assertTrue((m3_path.parent / script["src"]).resolve().is_file())
        self.assertTrue(
            (PUBLIC_OUT / "assets" / "img" / "islands" / "kslsc-lateral-explorer-static.svg").is_file()
        )
        sem_idx = BeautifulSoup((PUBLIC_OUT / "seminars" / "index.html").read_text(encoding="utf-8"), "html.parser")
        qsl_sec = sem_idx.find("section", id="track-qsl-superconductor")
        self.assertIsNotNone(qsl_sec)
        self.assertEqual(len(qsl_sec.select("article.seminar-module-card")), 3)
        self.assertEqual(len(qsl_sec.select("ol.seminar-sequence-parts li a.seminar-part-link")), 10)
        self.assertIsNotNone(qsl_sec.find("a", href="../assets/decks/qsl-sc-projector/index.html"))
        self.assertIsNotNone(qsl_sec.select_one("article#course-quadrupolar-spin32-bilayers"))

        for quad_slug in (
            "quadrupolar-course-part1-cl6-projection-and-pairing",
            "quadrupolar-course-part2-local-su2-woodbury-and-higgs",
        ):
            qpath = PUBLIC_OUT / "seminars" / "qsl-superconductor" / f"{quad_slug}.html"
            self.assertTrue(qpath.is_file(), f"Missing public quadrupolar course module: {qpath}")
            qraw = qpath.read_text(encoding="utf-8")
            self.assertNotIn("quadrupolar-ksl-sc", qraw.lower())
            qsoup = BeautifulSoup(qraw, "html.parser")
            for p_el in qsoup.select(".tufte-main > p"):
                self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {quad_slug}: {p_el}")
            for fig in qsoup.select("figure.tufte-fullwidth-figure img"):
                self.assertTrue((qpath.parent / fig["src"]).resolve().is_file())
        for embargoed_sem in (
            "quadrupolar-course-part3-dispersive-sc-and-seesaw-locality.html",
            "quadrupolar-course-part4-core-wetting-screening-and-capture.html",
        ):
            self.assertFalse((PUBLIC_OUT / "seminars" / "qsl-superconductor" / embargoed_sem).exists())

        # 3b) Retired course slugs emit redirect stubs and merged pages retain clean course SVGs & deck links
        for old_slug, target_slug in (
            ("qsl-sc-course-part1-microscopic-route", "qsl-sc-problem-statement-and-geometries"),
            ("qsl-sc-course-part3-spin-half-bilayer-and-defects", "qsl-sc-bilayer-with-vortices"),
        ):
            redir_path = PUBLIC_OUT / "seminars" / "qsl-superconductor" / f"{old_slug}.html"
            self.assertTrue(redir_path.is_file(), f"Missing KSL-SC legacy redirect stub: {redir_path}")
            redir_html = redir_path.read_text(encoding="utf-8")
            self.assertIn(f"{target_slug}.html", redir_html)

        course_companion_slugs = (
            "qsl-sc-problem-statement-and-geometries",
            "qsl-sc-course-part2-superconducting-vortices-and-proximity",
            "qsl-sc-bilayer-with-vortices",
            "qsl-sc-course-part4-quartet-solvable-model-and-vorticity",
            "qsl-sc-course-part5-electron-detection-and-host-parity",
        )
        for cslug in course_companion_slugs:
            cpath = PUBLIC_OUT / "seminars" / "qsl-superconductor" / f"{cslug}.html"
            csoup = BeautifulSoup(cpath.read_text(encoding="utf-8"), "html.parser")
            self.assertIsNotNone(
                csoup.find("a", href="../../assets/decks/qsl-sc-projector/index.html"),
                f"Missing projector-deck companion link on {cslug}",
            )
            svgs = [img.get("src", "") for img in csoup.select("img") if "qsl-sc-course-" in img.get("src", "")]
            self.assertTrue(len(svgs) >= 1, f"Expected clean course SVG on {cslug}")
            for ssrc in svgs:
                self.assertTrue((cpath.parent / ssrc).resolve().is_file(), f"Missing rendered SVG target {ssrc} on {cslug}")

        # 3c) Visual Projector Deck publishes self-contained with all assets & videos intact
        deck_path = PUBLIC_OUT / "assets" / "decks" / "qsl-sc-projector" / "index.html"
        self.assertTrue(deck_path.is_file(), f"Missing published projector deck: {deck_path}")
        deck_raw = deck_path.read_text(encoding="utf-8")
        self.assertNotIn("Georgia", deck_raw)
        self.assertIn("../../../seminars/index.html", deck_raw)
        asset_refs = set(re.findall(r'(?:assets/|\.\./\.\./video/)[^"\'\s`<>]+', deck_raw))
        self.assertGreaterEqual(len(asset_refs), 29)
        for aref in sorted(asset_refs):
            self.assertTrue((deck_path.parent / aref).resolve().is_file(), f"Broken deck asset ref: {aref}")

        # 4) Chronological Feed announcement links all 5 core QSL+SC architecture/bilayer pages cleanly
        ann_path = PUBLIC_OUT / "notes" / "feed" / "announcement-qsl-superconductor-seminars.html"
        self.assertTrue(ann_path.is_file())
        ann_raw = ann_path.read_text(encoding="utf-8")
        for slug in (
            "qsl-sc-problem-statement-and-geometries",
            "qsl-sc-review-aasen2020-and-defects",
            "qsl-sc-side-by-side-layers",
            "qsl-sc-bilayer-bulk-phases",
            "qsl-sc-bilayer-with-vortices",
        ):
            self.assertIn(f"../../seminars/qsl-superconductor/{slug}.html", ann_raw)

    def test_published_kslsc_foundation_synthesis_post(self) -> None:
        slug = "kslsc-phenomenology-eft-and-projection-foundation"
        pub_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
        self.assertTrue(pub_path.is_file(), f"Missing published KSL-SC foundation post: {pub_path}")
        raw = pub_path.read_text(encoding="utf-8")
        raw_lower = raw.lower()
        forbidden_tokens = (
            *FORBIDDEN_PRIVATE_TOKENS,
            "drive.google.com",
            "/home/",
            "ksl-sc-bilayer",
            "hc-16",
            "hc-14",
            "pr #",
            "ksb-f04",
        )
        for tok in forbidden_tokens:
            self.assertNotIn(tok.lower(), raw_lower, f"Private/internal token {tok!r} leaked in {slug}")

        soup = BeautifulSoup(raw, "html.parser")
        self.assertEqual(len(soup.find_all("h1")), 1)
        section_ids = {h2.get("id") for h2 in soup.select("main h2")}
        expected_sections = {
            "local-kinematics",
            "spin-bundle-eft",
            "weak-coupling-vison",
            "physical-projection",
            "tunneling-and-defects",
            "universal-synthesis",
            "appendices",
        }
        self.assertTrue(expected_sections.issubset(section_ids), section_ids)

        expected_wide_svgs = (
            "kslsc-fig1-two-rooms-and-regimes.svg",
            "kslsc-fig2-spin-bundle-eft.svg",
            "kslsc-fig4-lehmann-doublets.svg",
        )
        expected_side_svgs = (
            "kslsc-side1-two-rooms.svg",
            "kslsc-side2-vison-hexagon.svg",
            "kslsc-side3-vortex-vison.svg",
            "kslsc-side4-junction-vs-bilayer.svg",
            "kslsc-side5-stripe-vs-gauge.svg",
        )
        wide_figs = soup.select("figure.tufte-fullwidth-figure.labeled-svg")
        self.assertEqual(len(wide_figs), 3, f"Expected 3 wide labeled SVGs distributed across {slug}")
        side_figs = soup.select("figure.tufte-side-figure.labeled-svg")
        self.assertEqual(len(side_figs), 5, f"Expected 5 Tufte side illustrations in {slug}")
        rendered_wide_names = set()
        for fig in wide_figs:
            img = fig.find("img")
            self.assertIsNotNone(img)
            svg_pub = (pub_path.parent / img["src"]).resolve()
            self.assertTrue(svg_pub.is_file(), f"Missing public SVG {svg_pub}")
            rendered_wide_names.add(svg_pub.name)
            ET.parse(svg_pub)
        self.assertEqual(rendered_wide_names, set(expected_wide_svgs))
        rendered_side_names = set()
        for fig in side_figs:
            img = fig.find("img")
            self.assertIsNotNone(img)
            svg_pub = (pub_path.parent / img["src"]).resolve()
            self.assertTrue(svg_pub.is_file(), f"Missing public side SVG {svg_pub}")
            rendered_side_names.add(svg_pub.name)
            ET.parse(svg_pub)
        self.assertEqual(rendered_side_names, set(expected_side_svgs))
        for svg_name in (*expected_wide_svgs, *expected_side_svgs):
            self.assertTrue((FIXTURE_OUT / "assets" / "img" / "gallery" / "feed" / svg_name).is_file())

        sidenotes = soup.select("details.tufte-sidenote")
        self.assertEqual(len(sidenotes), 8, f"Expected 8 collapsible Tufte sidenotes in {slug}")
        for sn in sidenotes:
            self.assertFalse(sn.has_attr("open"), "Tufte sidenotes must start collapsed by default")
            self.assertIsNotNone(sn.find("summary"))

        toc = soup.select_one("nav.seminar-toc")
        self.assertIsNotNone(toc, "Expected article roadmap TOC")
        for toc_link in toc.select("a[href^='#']"):
            frag = toc_link["href"].lstrip("#")
            self.assertIn(frag, section_ids, f"TOC fragment #{frag} does not match an h2 id in {slug}")
        self.assertGreaterEqual(len(soup.select("div.seminar-related-nav")), 2, "Expected course connection blocks")

        callouts = soup.select("div.seminar-callout")
        self.assertGreaterEqual(len(callouts), 5, f"Expected colored thematic callouts in {slug}")

        appendices = soup.select("details.note-appendix")
        self.assertEqual(len(appendices), 3, f"Expected 3 collapsed technical appendices in {slug}")
        for app in appendices:
            self.assertFalse(app.has_attr("open"), "Appendices must start collapsed by default")
            self.assertIsNotNone(app.find("summary"))

        # Verify dedicated linked companion note for Gutzwiller projection, Jastrow repair, and Wick benchmarks
        comp_slug = "kslsc-projection-jastrow-and-wick-benchmarks"
        comp_path = PUBLIC_OUT / "notes" / "feed" / f"{comp_slug}.html"
        self.assertTrue(comp_path.is_file(), f"Missing published projection companion note: {comp_path}")
        comp_raw = comp_path.read_text(encoding="utf-8")
        comp_lower = comp_raw.lower()
        for tok in forbidden_tokens:
            self.assertNotIn(tok.lower(), comp_lower, f"Private/internal token {tok!r} leaked in {comp_slug}")
        comp_soup = BeautifulSoup(comp_raw, "html.parser")
        self.assertEqual(len(comp_soup.find_all("h1")), 1)
        comp_figs = comp_soup.select("figure.tufte-fullwidth-figure.labeled-svg")
        self.assertEqual(len(comp_figs), 1)
        comp_svg = (comp_path.parent / comp_figs[0].find("img")["src"]).resolve()
        self.assertEqual(comp_svg.name, "kslsc-fig3-projection-and-jastrow.svg")
        self.assertTrue(comp_svg.is_file())
        ET.parse(comp_svg)
        self.assertTrue((FIXTURE_OUT / "assets" / "img" / "gallery" / "feed" / comp_svg.name).is_file())
        self.assertEqual(len(comp_soup.select("details.note-appendix")), 1)
        self.assertEqual(len(comp_soup.select("details.tufte-sidenote")), 1)
        self.assertIsNotNone(comp_soup.find("a", href=f"./{slug}.html#physical-projection"))
        self.assertIsNotNone(soup.find("a", href=f"./{comp_slug}.html"))
        comp_ps = comp_soup.select(".tufte-main > p")
        for p_el in comp_ps[:-1]:
            self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {comp_slug}: {p_el}")
        for a_el in comp_soup.select("main a[href]"):
            href = a_el.get("href", "")
            if href.startswith(("http:", "https:", "mailto:", "#")):
                continue
            target_path = href.split("#", 1)[0]
            self.assertTrue(
                (comp_path.parent / target_path).resolve().is_file(),
                f"Broken public relative link {href!r} in {comp_slug}",
            )

        # Ensure hidden Series E draft-only SVGs remain excluded from public output
        for hidden_svg in (
            "kslsc-bilayer-kondo-pairing-architecture.svg",
            "kslsc-bulk-phases-rpa-and-projection.svg",
            "kslsc-vison-vortex-winding-and-probes.svg",
            "kslsc-vison-trapping-and-finite-t.svg",
        ):
            self.assertFalse(
                (PUBLIC_OUT / "assets" / "img" / "gallery" / "feed" / hidden_svg).exists(),
                f"Hidden Series E SVG leaked into public output: {hidden_svg}",
            )

        body_ps = soup.select(".tufte-main > p")
        self.assertGreaterEqual(len(body_ps), 6)
        for p_el in body_ps[:-1]:
            self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {slug}: {p_el}")
        for a_el in soup.select("main a[href]"):
            href = a_el.get("href", "")
            if href.startswith(("http:", "https:", "mailto:", "#")):
                continue
            target_path = href.split("#", 1)[0]
            self.assertTrue(
                (pub_path.parent / target_path).resolve().is_file(),
                f"Broken public relative link {href!r} in {slug}",
            )

        # Ensure Feed index keeps each same-day series contiguous and orders newer KSL-SC (2026-12-04) ahead of Parts 5-7 (2026-12-02)
        notes_idx = BeautifulSoup((PUBLIC_OUT / "notes" / "index.html").read_text(encoding="utf-8"), "html.parser")
        feed_hrefs = [a.get("href", "") for a in notes_idx.select("article.feed-card h2.feed-card-title a")]
        kslsc_block = [f"feed/{slug}.html", f"feed/{comp_slug}.html"]
        kmf_block = [
            "feed/kmf-foundations-part5-projection-and-ghosts.html",
            "feed/kmf-foundations-part6-symmetry-rpa-and-multicell.html",
            "feed/kmf-foundations-part7-weak-field-gap-and-limits.html",
        ]
        kslsc_idx = feed_hrefs.index(kslsc_block[0])
        kmf_idx = feed_hrefs.index(kmf_block[0])
        self.assertEqual(feed_hrefs[kslsc_idx : kslsc_idx + len(kslsc_block)], kslsc_block)
        self.assertEqual(feed_hrefs[kmf_idx : kmf_idx + len(kmf_block)], kmf_block)
        self.assertLess(kslsc_idx, kmf_idx, f"Expected newer KSL-SC notes before KMF Parts 5-7, got {feed_hrefs}")

    def test_published_kmf_foundations_parts5_to_7(self) -> None:
        part_specs = (
            ("kmf-foundations-part5-projection-and-ghosts", "kmf-projection-leakage-and-ghosts.svg"),
            ("kmf-foundations-part6-symmetry-rpa-and-multicell", "kmf-klein-rpa-and-multicell-phases.svg"),
            ("kmf-foundations-part7-weak-field-gap-and-limits", "kmf-weak-field-cubic-gap-paradox.svg"),
        )
        forbidden_generic_tokens = ("drive.google.com", "/home/")
        for slug, svg_name in part_specs:
            pub_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(pub_path.is_file(), f"Missing published QSL Parts 5-7 post: {slug}")
            raw = pub_path.read_text(encoding="utf-8")
            raw_lower = raw.lower()
            for tok in (*FORBIDDEN_PRIVATE_TOKENS, *forbidden_generic_tokens):
                self.assertNotIn(tok.lower(), raw_lower, f"Private token {tok!r} leaked in {slug}")
            soup = BeautifulSoup(raw, "html.parser")
            wide_figs = soup.select("figure.tufte-fullwidth-figure.labeled-svg")
            self.assertGreaterEqual(len(wide_figs), 1, f"Expected fullwidth SVG figure in {slug}")
            for fig in wide_figs:
                img = fig.find("img")
                self.assertIsNotNone(img, f"Missing img in fullwidth figure of {slug}")
                img_pub = (pub_path.parent / img["src"]).resolve()
                self.assertTrue(img_pub.is_file(), f"Missing public SVG {img['src']} in {slug}")
                ET.parse(img_pub)
            self.assertTrue((PUBLIC_OUT / "assets" / "img" / "gallery" / "feed" / svg_name).is_file())
            self.assertTrue((FIXTURE_OUT / "assets" / "img" / "gallery" / "feed" / svg_name).is_file())
            body_ps = soup.select(".tufte-main > p")
            self.assertGreaterEqual(len(body_ps), 4, f"Too few body paragraphs in {slug}")
            for p_el in body_ps[:-1]:
                self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {slug}: {p_el}")
            for a_el in soup.select("main a[href]"):
                href = a_el.get("href", "")
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                self.assertTrue(
                    (pub_path.parent / href).resolve().is_file(),
                    f"Broken public relative link {href!r} in {slug}",
                )

    def test_progressive_qsl_drafts_isolated_fullwidth_and_privacy_clean(self) -> None:
        promoted_km_slugs = (
            "kitaev-mf-exact-spectra-parity-and-resolvents",
            "kitaev-mf-solvable-limits",
            "kitaev-mf-fixed-point-map",
        )
        svg_km_slugs = {
            "kitaev-mf-solvable-limits",
            "kitaev-mf-fixed-point-map",
        }
        retired_qsl_slugs = (
            "kwg-foundations-part1-walks-orthocenters-and-elliptic-dos",
            "kwg-foundations-part2-chiral-defects-and-block-toeplitz",
            "kwg-foundations-part3-full-q-two-vison-perturbation",
            "kd-foundations-part1-sw-multiplets-and-charge-density",
            "kd-foundations-part2-perturbative-validity-and-ring-exchange",
            "kn-foundations-exact-oracles-sdp-and-susceptibility",
            "kcs-foundations-2d-coherent-spectroscopy",
            "kslsc-part1-kondo-bilayer-formalism-and-pairing",
            "kslsc-part2-bulk-swave-phases-rpa-and-projection",
            "kslsc-part3-vison-vortex-conversion-and-winding",
            "kslsc-part4-vison-trapping-and-finite-temperature",
        )
        for slug in retired_qsl_slugs:
            self.assertFalse((PUBLIC_OUT / "notes" / "feed" / f"{slug}.html").exists())
            self.assertFalse((FIXTURE_OUT / "notes" / "feed" / f"{slug}.html").exists())
        allowed_public_github_repos = {
            "lufreitas0000.github.io",
            "kitaev-mf",
            "kitaev-derivation",
            "KitaevDerivation.jl",
            "bosonize-lean",
        }
        forbidden_generic_tokens = ("drive.google.com", "/home/")
        import re as _re
        for slug in promoted_km_slugs:
            # 1) Live in public build and privacy-clean
            pub_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(pub_path.is_file(), f"Missing promoted QSL note in public build: {slug}")
            raw = pub_path.read_text(encoding="utf-8")
            raw_lower = raw.lower()
            for tok in (*FORBIDDEN_PRIVATE_TOKENS, *forbidden_generic_tokens):
                self.assertNotIn(tok.lower(), raw_lower, f"Private token {tok!r} leaked in {slug}")
            for repo_slug in _re.findall(r"github\.com/lufreitas0000/([A-Za-z0-9_.-]+)", raw):
                self.assertIn(
                    repo_slug,
                    allowed_public_github_repos,
                    f"Non-allowlisted GitHub repo URL {repo_slug!r} found in {slug}",
                )
            soup = BeautifulSoup(raw, "html.parser")
            if slug in svg_km_slugs:
                wide_figs = soup.select("figure.tufte-fullwidth-figure.labeled-svg")
                self.assertGreaterEqual(len(wide_figs), 1, f"Expected fullwidth SVG figure in {slug}")
                for fig in wide_figs:
                    img = fig.find("img")
                    self.assertIsNotNone(img, f"Missing img in fullwidth figure of {slug}")
                    self.assertTrue(
                        (pub_path.parent / img["src"]).resolve().is_file(),
                        f"Missing SVG asset {img['src']} referenced in {slug}",
                    )
            # 3) Zero mid-sentence links in body paragraphs (closing Sources and references paragraph excepted)
            body_ps = soup.select(".tufte-main > p")
            self.assertGreaterEqual(len(body_ps), 4, f"Too few body paragraphs in {slug}")
            for p_el in body_ps[:-1]:
                self.assertEqual(len(p_el.find_all("a")), 0, f"Unexpected mid-prose link in {slug}: {p_el}")
            # 4) Every relative sibling link resolves inside public build
            for a_el in soup.select("main a[href]"):
                href = a_el.get("href", "")
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                self.assertTrue(
                    (pub_path.parent / href).resolve().is_file(),
                    f"Broken relative link {href!r} in {slug}",
                )

        # Verify updated public kitaev-derivation hub has fullwidth figure and Wave-4 highlights
        kd_pub = (PUBLIC_OUT / "notes" / "feed" / "kitaev-derivation-jl.html").read_text(encoding="utf-8")
        kd_soup = BeautifulSoup(kd_pub, "html.parser")
        self.assertGreaterEqual(len(kd_soup.select("figure.tufte-fullwidth-figure.labeled-svg")), 1)
        self.assertIn("816-state", kd_pub)
        self.assertIn("Null-Dzyaloshinskii", kd_pub)
        self.assertIn("https://github.com/lufreitas0000/kitaev-derivation/releases/tag/wip-notes", kd_pub)

    def test_atomic_concept_wiki_posts_and_complete_feed_dates(self) -> None:
        import re as _re

        # 1) Every Feed markdown source must declare a complete YYYY-MM-DD date
        feed_src_dir = PKG_ROOT / "site" / "content" / "feed"
        for md_path in sorted(feed_src_dir.glob("*.md")):
            raw = md_path.read_text(encoding="utf-8")
            m = _re.search(r'^date:\s*"([^"]+)"', raw, flags=_re.MULTILINE)
            self.assertIsNotNone(m, f"Missing date field in {md_path.name}")
            self.assertRegex(
                m.group(1),
                r"^\d{4}-\d{2}-\d{2}$",
                f"Incomplete date {m.group(1)!r} in {md_path.name}; expected YYYY-MM-DD",
            )

        # 2) Feed index exposes a Concepts filter button
        feed_soup = BeautifulSoup((PUBLIC_OUT / "notes" / "index.html").read_text(encoding="utf-8"), "html.parser")
        concept_btn = feed_soup.find("button", attrs={"data-filter": "concept"})
        self.assertIsNotNone(concept_btn)
        self.assertEqual(concept_btn.get_text(strip=True), "Concepts")

        # 3) All 9 atomic wiki concept posts render cleanly with valid internal links and verified DOIs
        concept_slugs = (
            "gaussian-wick-energy",
            "two-pi-luttinger-ward-functional",
            "picard-iteration-and-linear-mixing",
            "diis-and-anderson-acceleration",
            "good-broyden-quasi-newton",
            "newton-type-basins-of-attraction",
            "degenerate-zero-temperature-projectors",
            "low-energy-projection-and-operator-realizability",
            "schrieffer-wolff-perturbation-theory",
        )
        for slug in concept_slugs:
            pub_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(pub_path.is_file(), f"Missing concept post: {slug}")
            raw = pub_path.read_text(encoding="utf-8")
            self.assertIn("https://doi.org/", raw, f"Expected verified DOI link in {slug}")
            for tok in (*FORBIDDEN_PRIVATE_TOKENS, "drive.google.com", "/home/"):
                self.assertNotIn(tok.lower(), raw.lower(), f"Forbidden token {tok!r} in {slug}")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1)
            for a_el in soup.select("main a[href]"):
                href = a_el.get("href", "")
                if href.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                self.assertTrue(
                    (pub_path.parent / href).resolve().is_file(),
                    f"Broken relative link {href!r} in concept post {slug}",
                )

        # 4) Hidden open-followups draft renders in fixtures with Freitas-Pereira example and resolved concept link
        fu_fixture = FIXTURE_OUT / "notes" / "feed" / "open-followups-kitaev-defects-and-vortices.html"
        self.assertTrue(fu_fixture.is_file())
        fu_raw = fu_fixture.read_text(encoding="utf-8")
        self.assertIn("Freitas", fu_raw)
        self.assertIn("low-energy-projection-and-operator-realizability.html", fu_raw)

    def test_pwa_manifest_icons_sw_and_updates_json_isolation(self) -> None:
        manifest_path = PUBLIC_OUT / "manifest.webmanifest"
        self.assertTrue(manifest_path.is_file())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["display"], "standalone")
        self.assertEqual(manifest["background_color"], "#F4EFE3")
        self.assertEqual(manifest["theme_color"], "#F4EFE3")
        self.assertEqual(manifest["start_url"], "/notes/index.html")
        for icon in manifest["icons"]:
            icon_rel = str(icon["src"]).lstrip("/")
            self.assertTrue((PUBLIC_OUT / icon_rel).is_file(), f"Missing PWA icon {icon_rel}")
        self.assertTrue((PUBLIC_OUT / "assets" / "img" / "icons" / "apple-touch-icon-180.png").is_file())

        sw_path = PUBLIC_OUT / "sw.js"
        self.assertTrue(sw_path.is_file())
        sw_text = sw_path.read_text(encoding="utf-8")
        self.assertNotIn("__BUILD_ID__", sw_text)
        self.assertIn("lu-mathjax-v1", sw_text)
        self.assertIn("isHtmlNavigationRequest", sw_text)
        self.assertIn('req.mode === "navigate"', sw_text)
        self.assertIn("text/html", sw_text)

        updates_path = PUBLIC_OUT / "updates.json"
        self.assertTrue(updates_path.is_file())
        updates = json.loads(updates_path.read_text(encoding="utf-8"))
        self.assertEqual(updates["schema_version"], 1)
        items = updates["items"]
        self.assertGreaterEqual(len(items), 45)
        seen_ids = set()
        for item in items:
            self.assertNotIn(item["id"], seen_ids)
            seen_ids.add(item["id"])
            self.assertEqual(len(item["content_sha256"]), 64)
            self.assertTrue((PUBLIC_OUT / item["url"]).is_file(), f"Missing updates URL {item['url']}")
            self.assertNotIn("log-2026-09-25", item["id"])
            self.assertNotIn("open-followups", item["id"])

        for html_file in (PUBLIC_OUT / "index.html", PUBLIC_OUT / "notes" / "feed" / "kitaev-mf.html"):
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            vp = soup.find("meta", attrs={"name": "viewport"})
            self.assertIsNotNone(vp)
            self.assertIn("viewport-fit=cover", vp["content"])
            tc = soup.find("meta", attrs={"name": "theme-color"})
            self.assertEqual(tc["content"], "#F4EFE3")
            self.assertIsNotNone(soup.find("link", attrs={"rel": "manifest"}))
            self.assertIsNotNone(soup.find("link", attrs={"rel": "apple-touch-icon"}))
            self.assertIsNotNone(soup.find("nav", attrs={"aria-label": "Mobile navigation"}))
            self.assertFalse(soup.find(id="pwa-hub-pill"))
            self.assertFalse(soup.find(id="pwa-hub-drawer"))
            self.assertFalse(soup.find(id="pwa-page-bar"))

    def test_round2_figure_ids_wiki_sidenotes_accents_and_sitemap_order(self) -> None:
        """Enforce Round-2 contracts (#54, #57, #58, #59, #60): unique Figure IDs, Tufte Wiki sidenotes, distinct track accents, and ordered Site Map."""
        seen_global_fig_ids: dict[str, str] = {}
        for html_file in sorted(PUBLIC_OUT.rglob("*.html")):
            rel = str(html_file.relative_to(PUBLIC_OUT))
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")

            # 1) Zero duplicate DOM id attributes within any single HTML document
            seen_dom_ids: set[str] = set()
            for el in soup.find_all(attrs={"id": True}):
                dom_id = str(el["id"])
                self.assertNotIn(dom_id, seen_dom_ids, f"Duplicate DOM id={dom_id!r} in {rel}")
                seen_dom_ids.add(dom_id)

            # 2) Global uniqueness of [data-figure-id] and valid internal #fig-... badge targets
            for fig in soup.find_all(attrs={"data-figure-id": True}):
                fid = str(fig["data-figure-id"])
                self.assertNotIn(
                    fid,
                    seen_global_fig_ids,
                    f"Duplicate global figure ID {fid!r} in {rel} and {seen_global_fig_ids.get(fid)}",
                )
                seen_global_fig_ids[fid] = rel
            for badge in soup.select("a.figure-id-badge[href^='#']"):
                target_id = str(badge["href"]).lstrip("#")
                self.assertIn(target_id, seen_dom_ids, f"Broken figure badge anchor #{target_id} in {rel}")

        # 3) Every published Notes prose module carries matching <TOPIC-CODE>-F01, sidenotes, and zero raw GitHub Issue URLs
        seminar_pages = [
            p
            for p in sorted((PUBLIC_OUT / "seminars").rglob("*.html"))
            if p.parent.name != "seminars"
        ]
        prose_count = 0
        total_sidenotes = 0
        total_live_wiki = 0
        total_planned_wiki = 0
        for sem_path in seminar_pages:
            raw = sem_path.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            if soup.select_one('div.seminar-callout[role="status"]'):
                continue
            prose_count += 1
            code_el = soup.select_one(".seminar-lead-strip .seminar-topic-code")
            self.assertIsNotNone(code_el, f"Missing topic code in {sem_path.name}")
            code = code_el.get_text(strip=True)
            figs = soup.select("main figure")
            self.assertGreaterEqual(len(figs), 1, f"Expected >= 1 figure (opening plate) in {sem_path.name}")
            for fig in figs:
                fid = fig.get("data-figure-id", "")
                self.assertRegex(
                    fid,
                    rf"^{re.escape(code)}-[FV]\d{{2}}$",
                    f"Figure in {sem_path.name} has invalid/missing data-figure-id={fid!r} (expected {code}-[FV]NN)",
                )
            self.assertIsNotNone(
                soup.select_one(".tufte-section-wide-figures"),
                f"Expected .tufte-section-wide-figures layout on Notes page {sem_path.name}",
            )
            sidenotes = soup.select("details.tufte-sidenote")
            self.assertGreaterEqual(len(sidenotes), 2, f"Expected >= 2 Tufte Wiki sidenotes in {sem_path.name}")
            total_sidenotes += len(sidenotes)
            total_live_wiki += len(soup.select("details.tufte-sidenote a.glossary-wiki-link"))
            total_planned_wiki += len(
                soup.select("details.tufte-sidenote span.glossary-wiki-planned[data-wiki-slug]")
            )
            self.assertNotIn(
                "github.com/lufreitas0000/lufreitas0000.github.io/issues/",
                raw,
                f"Raw GitHub Issue URL leaked in Notes module {sem_path.name}",
            )
        self.assertEqual(prose_count, 33)
        self.assertGreaterEqual(total_sidenotes, 100)
        self.assertGreaterEqual(total_live_wiki, 130)
        self.assertEqual(total_planned_wiki, 0)

        # 4) Notes index tracks have 5 distinct adjacent accents and ordered Site Map without "(Part 1):" prefixes
        idx_soup = BeautifulSoup((PUBLIC_OUT / "seminars" / "index.html").read_text(encoding="utf-8"), "html.parser")
        track_accents = [
            next((c for c in sec.get("class", []) if c.startswith("accent-")), "")
            for sec in idx_soup.select("section.seminar-track-section")
        ]
        self.assertEqual(track_accents, ["accent-sage", "accent-sky", "accent-indigo", "accent-ochre", "accent-rose"])
        for branch in idx_soup.select(".sitemap-branch"):
            title_el = branch.select_one(".sitemap-branch-title")
            if title_el and title_el.get_text(strip=True) == "Notes":
                sem_links = [a.get_text(strip=True) for a in branch.select("ul.sitemap-children li a")]
                self.assertEqual(len(sem_links), 33)
                self.assertEqual(sem_links[0], "Spin Multipoles & Cubic Symmetry")
                self.assertFalse(any("Quadrupolar Bilayers (Part" in t for t in sem_links))
                break
        else:
            self.fail("Missing Notes branch in footer Site Map")

        # 5) Resolved prerequisites in KSL-SC drawer render clickable links rather than raw module slugs
        kslsc_p2 = (
            PUBLIC_OUT / "seminars" / "qsl-superconductor" / "qsl-sc-course-part2-superconducting-vortices-and-proximity.html"
        )
        p2_drawer = BeautifulSoup(kslsc_p2.read_text(encoding="utf-8"), "html.parser").select_one(
            "details.seminar-conventions-drawer"
        )
        self.assertIsNotNone(p2_drawer)
        self.assertNotIn("qsl-sc-problem-statement-and-geometries", p2_drawer.get_text())
        self.assertTrue(
            any("qsl-sc-problem-statement-and-geometries.html" in a.get("href", "") for a in p2_drawer.select("a"))
        )

    def test_wave1_fnd_parity_and_first_three_concept_wiki_posts(self) -> None:
        """Verify FND-102..103 didactic parity (#51) and first 3 Concept Wiki posts + upgraded glossary links (#43-#45)."""
        new_wiki_slugs = (
            "mott-insulators-local-moments",
            "su2-so3-representations",
            "spherical-tensor-multipoles",
        )
        forbidden_embargo_tokens = (
            "quadrupolar-ksl-sc",
            "KSL-SC-303",
            "KSL-SC-304",
            "KSL-SC-401",
            "KSL-SC-402",
            "KSL-SC-403",
        )
        for slug in new_wiki_slugs:
            wiki_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(wiki_path.is_file(), f"Missing rendered Concept Wiki page: {wiki_path}")
            raw = wiki_path.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1, f"Expected single h1 in {slug}")
            self.assertEqual(raw.count("$$") % 2, 0, f"Unbalanced display math delimiters in {slug}")
            for bad in forbidden_embargo_tokens:
                self.assertNotIn(bad, raw, f"Embargoed token {bad!r} leaked into {slug}")
            # Verify every local relative link in the article body resolves cleanly
            main_el = soup.find("main")
            self.assertIsNotNone(main_el)
            for a in main_el.find_all("a", href=True):
                href = str(a["href"])
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_rel = href.split("#", 1)[0].split("?", 1)[0]
                if not target_rel:
                    continue
                resolved = (wiki_path.parent / target_rel).resolve()
                self.assertTrue(resolved.is_file(), f"Broken local link {href!r} in {slug}")

        # Verify zero planned placeholders remain anywhere in public HTML for the 3 published slugs
        for html_file in _rendered_site_html_files(PUBLIC_OUT):
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            for slug in new_wiki_slugs:
                stale = soup.select(f'span.glossary-wiki-planned[data-wiki-slug="{slug}"]')
                self.assertEqual(
                    len(stale),
                    0,
                    f"Un-upgraded glossary placeholder for {slug!r} in {html_file.relative_to(PUBLIC_OUT)}",
                )

        # Verify FND-101 sidenotes auto-upgraded into live .glossary-wiki-link anchors resolving to the 3 wiki pages
        fnd101_path = PUBLIC_OUT / "seminars" / "algebraic-foundations" / "majorana-spin-representation-theory.html"
        fnd101_soup = BeautifulSoup(fnd101_path.read_text(encoding="utf-8"), "html.parser")
        for slug in new_wiki_slugs:
            links = fnd101_soup.select(f'details.tufte-sidenote a.glossary-wiki-link[data-glossary-term="{slug}"]')
            self.assertGreaterEqual(len(links), 1, f"Missing upgraded sidenote link for {slug} in FND-101")
            href = str(links[0]["href"])
            self.assertTrue(href.endswith(f"notes/feed/{slug}.html"), href)
            self.assertTrue((fnd101_path.parent / href).resolve().is_file(), href)

        # Verify FND-102 and FND-103 didactic parity markers and v1.6 Companion PDF link
        fnd102_raw = (
            PUBLIC_OUT / "seminars" / "algebraic-foundations" / "clifford-algebras-and-majorana-embeddings.html"
        ).read_text(encoding="utf-8")
        self.assertIn("Majorana-Spin-Representation-Course_v1.6.pdf", fnd102_raw)
        self.assertIn("Basis-independent Kramers proof", fnd102_raw)
        self.assertIn("Pedagogical distinction", fnd102_raw)
        self.assertEqual(fnd102_raw.count("$$") % 2, 0)

        fnd103_raw = (
            PUBLIC_OUT / "seminars" / "algebraic-foundations" / "spin-three-halves-integrability-and-qsl.html"
        ).read_text(encoding="utf-8")
        self.assertIn("Majorana-Spin-Representation-Course_v1.6.pdf", fnd103_raw)
        self.assertIn("Epistemic hierarchy of solvability", fnd103_raw)
        self.assertIn("Instructive counterexample", fnd103_raw)
        self.assertIn("Sigma_c", fnd103_raw)
        self.assertEqual(fnd103_raw.count("$$") % 2, 0)

    def test_wave2a_seven_core_qsl_concept_wiki_posts(self) -> None:
        """Verify Wave 2A (#41) 7 core QSL Concept Wiki posts and auto-upgraded Notes glossary links."""
        wave2a_entries = (
            ("majorana-clifford", "majorana-fermions-and-clifford-algebras"),
            ("gutzwiller-projection", "gutzwiller-projection-and-gauge-redundancy"),
            ("z2-vison", "z2-vison-flux-and-wilson-loops"),
            ("projective-symmetry-group", "projective-symmetry-groups"),
            ("gamma8-quartet", "octahedral-gamma8-quartets-and-multipoles"),
            ("octupolar-kondo", "octupolar-kondo-and-odd-frequency-pairing"),
            ("mzm-cdgm", "majorana-zero-modes-and-cdgm-vortex-cores"),
        )
        forbidden_embargo_tokens = (
            "quadrupolar-ksl-sc",
            "KSL-SC-303",
            "KSL-SC-304",
            "KSL-SC-401",
            "KSL-SC-402",
            "KSL-SC-403",
        )
        for _term_id, slug in wave2a_entries:
            wiki_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(wiki_path.is_file(), f"Missing rendered Concept Wiki page: {wiki_path}")
            raw = wiki_path.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1, f"Expected single h1 in {slug}")
            self.assertEqual(raw.count("$$") % 2, 0, f"Unbalanced display math delimiters in {slug}")
            for bad in forbidden_embargo_tokens:
                self.assertNotIn(bad, raw, f"Embargoed token {bad!r} leaked into {slug}")
            main_el = soup.find("main")
            self.assertIsNotNone(main_el)
            for a in main_el.find_all("a", href=True):
                href = str(a["href"])
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_rel = href.split("#", 1)[0].split("?", 1)[0]
                if not target_rel:
                    continue
                resolved = (wiki_path.parent / target_rel).resolve()
                self.assertTrue(resolved.is_file(), f"Broken local link {href!r} in {slug}")

        upgraded_counts = {term_id: 0 for term_id, _slug in wave2a_entries}
        for html_file in _rendered_site_html_files(PUBLIC_OUT):
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            for term_id, slug in wave2a_entries:
                stale = soup.select(f'span.glossary-wiki-planned[data-wiki-slug="{slug}"]')
                self.assertEqual(
                    len(stale),
                    0,
                    f"Un-upgraded glossary placeholder for {slug!r} in {html_file.relative_to(PUBLIC_OUT)}",
                )
                live = soup.select(f'a.glossary-wiki-link[data-glossary-term="{term_id}"]')
                for a in live:
                    href = str(a.get("href", ""))
                    self.assertTrue(href.endswith(f"notes/feed/{slug}.html"), f"Unexpected href {href!r} for {term_id}")
                    self.assertTrue((html_file.parent / href).resolve().is_file(), href)
                upgraded_counts[term_id] += len(live)

        for term_id, _slug in wave2a_entries:
            self.assertGreaterEqual(
                upgraded_counts[term_id],
                1,
                f"Expected at least one upgraded .glossary-wiki-link sitewide for {term_id}",
            )

    def test_wave2b1_eleven_glossary_concept_wiki_posts(self) -> None:
        """Verify Wave 2B-1 (#57) 11 remaining glossary.yml Concept Wiki posts and auto-upgraded links."""
        wave2b1_slugs = (
            "kitaev-honeycomb-model",
            "hubbard-kanamori-multiplets",
            "tp-isomorphism-spin-orbit",
            "chern-topology-sixteenfold-way",
            "dynamical-structure-factor-sum-rules",
            "pauli-sos-sdp-bounds",
            "thermal-fractionalization",
            "krylov-kpm-ftlm",
            "2d-coherent-spectroscopy",
            "klein-duality",
            "feshbach-schur-resolvent",
        )
        forbidden_embargo_tokens = (
            "quadrupolar-ksl-sc",
            "KSL-SC-303",
            "KSL-SC-304",
            "KSL-SC-401",
            "KSL-SC-402",
            "KSL-SC-403",
        )
        for slug in wave2b1_slugs:
            wiki_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(wiki_path.is_file(), f"Missing rendered Concept Wiki page: {wiki_path}")
            raw = wiki_path.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1, f"Expected single h1 in {slug}")
            self.assertEqual(raw.count("$$") % 2, 0, f"Unbalanced display math delimiters in {slug}")
            for bad in forbidden_embargo_tokens:
                self.assertNotIn(bad, raw, f"Embargoed token {bad!r} leaked into {slug}")
            main_el = soup.find("main")
            self.assertIsNotNone(main_el)
            for a in main_el.find_all("a", href=True):
                href = str(a["href"])
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_rel = href.split("#", 1)[0].split("?", 1)[0]
                if not target_rel:
                    continue
                resolved = (wiki_path.parent / target_rel).resolve()
                self.assertTrue(resolved.is_file(), f"Broken local link {href!r} in {slug}")

        upgraded_counts = {slug: 0 for slug in wave2b1_slugs}
        for html_file in _rendered_site_html_files(PUBLIC_OUT):
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            for slug in wave2b1_slugs:
                stale = soup.select(f'span.glossary-wiki-planned[data-wiki-slug="{slug}"]')
                self.assertEqual(len(stale), 0, f"Un-upgraded placeholder for {slug!r} in {html_file.name}")
                upgraded_counts[slug] += len(soup.select(f'a.glossary-wiki-link[data-glossary-term="{slug}"]'))
        for slug in wave2b1_slugs:
            self.assertGreaterEqual(upgraded_counts[slug], 1, f"Expected upgraded link for {slug}")

    def test_wave2b2_seven_wave_c_atomic_concepts_and_zero_planned_sitewide(self) -> None:
        """Verify Wave 2B-2 (#57) 7 Wave C atomic concepts and 0 remaining glossary-wiki-planned placeholders."""
        wave2b2_entries = (
            ("orthogonal-grassmannian", "orthogonal-grassmannian-variational-manifold"),
            ("elitzur-gauge-redundancy", "elitzur-theorem-and-gauge-redundancy"),
            ("anyon-condensation-higgs", "anyon-condensation-and-higgs-confinement"),
            ("spin-three-halves-clifford-dynkin", "spin-three-halves-clifford-and-dynkin"),
            ("plucker-whitney-graphs", "plucker-simple-bivectors-and-whitney-graphs"),
            ("vison-aharonov-bohm", "vison-aharonov-bohm-scattering-and-hopping"),
            ("jackiw-rebbi-woodbury", "jackiw-rebbi-and-woodbury-defect-modes"),
        )
        forbidden_embargo_tokens = (
            "quadrupolar-ksl-sc",
            "KSL-SC-303",
            "KSL-SC-304",
            "KSL-SC-401",
            "KSL-SC-402",
            "KSL-SC-403",
        )
        for _term_id, slug in wave2b2_entries:
            wiki_path = PUBLIC_OUT / "notes" / "feed" / f"{slug}.html"
            self.assertTrue(wiki_path.is_file(), f"Missing rendered Concept Wiki page: {wiki_path}")
            raw = wiki_path.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1, f"Expected single h1 in {slug}")
            self.assertEqual(raw.count("$$") % 2, 0, f"Unbalanced display math delimiters in {slug}")
            for bad in forbidden_embargo_tokens:
                self.assertNotIn(bad, raw, f"Embargoed token {bad!r} leaked into {slug}")
            main_el = soup.find("main")
            self.assertIsNotNone(main_el)
            for a in main_el.find_all("a", href=True):
                href = str(a["href"])
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_rel = href.split("#", 1)[0].split("?", 1)[0]
                if not target_rel:
                    continue
                resolved = (wiki_path.parent / target_rel).resolve()
                self.assertTrue(resolved.is_file(), f"Broken local link {href!r} in {slug}")

        # Assert 0 unresolved glossary-wiki-planned placeholders across all of build/_site/seminars/
        for sem_html in sorted((PUBLIC_OUT / "seminars").rglob("*.html")):
            soup = BeautifulSoup(sem_html.read_text(encoding="utf-8"), "html.parser")
            planned = soup.select("span.glossary-wiki-planned[data-wiki-slug]")
            self.assertEqual(
                len(planned),
                0,
                f"Unresolved glossary-wiki-planned in {sem_html.relative_to(PUBLIC_OUT)}: "
                f"{[p.get('data-wiki-slug') for p in planned]}",
            )

        upgraded_counts = {term_id: 0 for term_id, _slug in wave2b2_entries}
        for html_file in _rendered_site_html_files(PUBLIC_OUT):
            soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
            for term_id, slug in wave2b2_entries:
                live = soup.select(f'a.glossary-wiki-link[data-glossary-term="{term_id}"]')
                for a in live:
                    href = str(a.get("href", ""))
                    self.assertTrue(href.endswith(f"notes/feed/{slug}.html"), href)
                    self.assertTrue((html_file.parent / href).resolve().is_file(), href)
                upgraded_counts[term_id] += len(live)
        for term_id, _slug in wave2b2_entries:
            self.assertGreaterEqual(upgraded_counts[term_id], 1, f"Expected upgraded link for {term_id}")

    def test_glossary_hovercard_index_and_browser_behavior(self) -> None:
        import functools
        import http.server
        import importlib.util
        import shutil
        import subprocess
        import tempfile
        import threading
        import time

        # 1) glossary-index.json is emitted with valid schema, HTML-safe math delimiters, and live wiki paths
        idx_path = PUBLIC_OUT / "glossary-index.json"
        self.assertTrue(idx_path.is_file(), f"Missing {idx_path}")
        payload = json.loads(idx_path.read_text(encoding="utf-8"))
        self.assertEqual(payload.get("schema_version"), 1)
        terms = payload.get("terms", {})
        self.assertGreaterEqual(len(terms), 16)
        self.assertIn("gaussian-wick", terms)
        gw = terms["gaussian-wick"]
        self.assertTrue(gw["definition_html"].strip())
        self.assertEqual(gw["wiki_slug"], "gaussian-wick-energy")
        self.assertEqual(gw["wiki_path"], "notes/feed/gaussian-wick-energy.html")
        self.assertIn(r"\(", gw["symbol_html"])

        # 2) Script asset is emitted and loaded on pages with .glossary-wiki-link (and omitted on home)
        self.assertTrue((PUBLIC_OUT / "assets" / "js" / "glossary_hovercard.js").is_file())
        sem_rel = "seminars/algebraic-foundations/majorana-spin-representation-theory.html"
        sem_html = (PUBLIC_OUT / sem_rel).read_text(encoding="utf-8")
        self.assertIn('assets/js/glossary_hovercard.js', sem_html)
        home_html = (PUBLIC_OUT / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('assets/js/glossary_hovercard.js', home_html)

        # 3) Real headless Chrome CDP E2E: hover/focus rendering, body portal z-index: 200,
        #    right-edge desktop clamping/flipping, and two-stage Escape interception.
        qa_spec = importlib.util.spec_from_file_location("qa_visual_cdp", PKG_ROOT / "scripts" / "qa_visual_cdp.py")
        self.assertIsNotNone(qa_spec)
        assert qa_spec is not None and qa_spec.loader is not None
        qa = importlib.util.module_from_spec(qa_spec)
        qa_spec.loader.exec_module(qa)

        chrome = qa.find_chrome_binary()
        if chrome is None:
            self.skipTest("Headless Chrome/Chromium not available on PATH")

        handler = functools.partial(qa._QuietHandler, directory=str(PUBLIC_OUT))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        http_port = server.server_address[1]
        threading.Thread(target=server.serve_forever, daemon=True).start()
        cdp_port = qa._free_port()
        tmp_dir = Path(tempfile.mkdtemp(prefix="test_glossary_hovercard_"))
        proc: subprocess.Popen[str] | None = None
        cdp = None
        try:
            proc = subprocess.Popen(
                [
                    chrome,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    f"--remote-debugging-port={cdp_port}",
                    f"--user-data-dir={tmp_dir}",
                    "about:blank",
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                text=True,
            )
            ws_url = qa._wait_cdp_ws_url(cdp_port)
            cdp = qa.CdpClient(ws_url, timeout=20.0)
            cdp.call("Page.enable")
            cdp.call("Runtime.enable")
            cdp.call("Emulation.setFocusEmulationEnabled", {"enabled": True})
            cdp.call(
                "Emulation.setDeviceMetricsOverride",
                {"width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False},
            )
            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/{sem_rel}"})
            deadline = time.monotonic() + 12.0
            while time.monotonic() < deadline:
                if qa._eval_js(cdp, "document.readyState") == "complete":
                    break
                time.sleep(0.1)

            # Open the first Tufte sidenote containing a .glossary-wiki-link and trigger hover + focus
            hover_state = qa._eval_js(
                cdp,
                """(async () => {
                    const link = document.querySelector('details.tufte-sidenote a.glossary-wiki-link');
                    if (!link) return { error: 'no-link' };
                    const sidenote = link.closest('details.tufte-sidenote');
                    sidenote.open = true;
                    link.scrollIntoView({ block: 'center', behavior: 'instant' });
                    link.dispatchEvent(new MouseEvent('mouseover', { bubbles: true, cancelable: true }));
                    const t0 = performance.now();
                    let card = null;
                    while (performance.now() - t0 < 3000) {
                        card = document.getElementById('glossary-hovercard');
                        if (card && !card.hidden) break;
                        await new Promise(r => setTimeout(r, 40));
                    }
                    if (!card || card.hidden) return { error: 'card-did-not-open' };
                    const rect = card.getBoundingClientRect();
                    const style = window.getComputedStyle(card);
                    const defEl = card.querySelector('.glossary-hovercard-def');
                    return {
                        inBody: card.parentElement === document.body,
                        zIndex: style.zIndex,
                        termId: card.getAttribute('data-term-id') || '',
                        placement: card.getAttribute('data-placement') || '',
                        defText: defEl ? defEl.textContent.trim() : '',
                        left: rect.left,
                        right: rect.right,
                        top: rect.top,
                        bottom: rect.bottom,
                        innerWidth: window.innerWidth,
                        innerHeight: window.innerHeight,
                        scrollWidth: document.documentElement.scrollWidth,
                        sidenoteOpen: sidenote.open
                    };
                })()""",
            )
            self.assertNotIn("error", hover_state, hover_state)
            self.assertTrue(hover_state["inBody"], "Hover-card must be appended directly to document.body")
            self.assertEqual(hover_state["zIndex"], "200")
            self.assertTrue(hover_state["defText"], "Hover-card must render non-empty definition text")
            self.assertGreaterEqual(hover_state["left"], 0.0)
            self.assertLessEqual(hover_state["right"], hover_state["innerWidth"])
            self.assertGreaterEqual(hover_state["top"], 0.0)
            self.assertLessEqual(hover_state["bottom"], hover_state["innerHeight"])
            self.assertLessEqual(hover_state["scrollWidth"], hover_state["innerWidth"])
            self.assertTrue(hover_state["sidenoteOpen"])

            # (a) Mouse-hover Escape (without pre-focusing link): closes hover-card without hijacking focus
            #     or re-opening, leaves enclosing .tufte-sidenote open; second Escape closes sidenote.
            hover_escape = qa._eval_js(
                cdp,
                """(async () => {
                    const link = document.querySelector('details.tufte-sidenote a.glossary-wiki-link');
                    const sidenote = link.closest('details.tufte-sidenote');
                    const card = document.getElementById('glossary-hovercard');
                    const openBefore = Boolean(card && !card.hidden);
                    const focusOnLinkBefore = document.activeElement === link;
                    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
                    await new Promise(r => setTimeout(r, 40));
                    const cardHiddenAfterEsc1 = Boolean(card && card.hidden);
                    const sidenoteOpenAfterEsc1 = Boolean(sidenote.open);
                    const focusHijackedToLink = document.activeElement === link;
                    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
                    await new Promise(r => setTimeout(r, 40));
                    const sidenoteOpenAfterEsc2 = Boolean(sidenote.open);
                    return {
                        openBefore,
                        focusOnLinkBefore,
                        cardHiddenAfterEsc1,
                        sidenoteOpenAfterEsc1,
                        focusHijackedToLink,
                        sidenoteOpenAfterEsc2
                    };
                })()""",
            )
            self.assertTrue(hover_escape["openBefore"], hover_escape)
            self.assertFalse(hover_escape["focusOnLinkBefore"], hover_escape)
            self.assertTrue(hover_escape["cardHiddenAfterEsc1"], hover_escape)
            self.assertTrue(hover_escape["sidenoteOpenAfterEsc1"], hover_escape)
            self.assertFalse(hover_escape["focusHijackedToLink"], hover_escape)
            self.assertFalse(hover_escape["sidenoteOpenAfterEsc2"], hover_escape)

            # (b) Card-CTA-focus Escape: focusing .glossary-hovercard-link inside card and pressing Escape
            #     restores focus to trigger link WITHOUT re-opening card, keeps sidenote open until 2nd Escape.
            cta_escape = qa._eval_js(
                cdp,
                """(async () => {
                    const link = document.querySelector('details.tufte-sidenote a.glossary-wiki-link');
                    const sidenote = link.closest('details.tufte-sidenote');
                    sidenote.open = true;
                    link.dispatchEvent(new MouseEvent('mouseover', { bubbles: true, cancelable: true }));
                    const t0 = performance.now();
                    let card = null;
                    while (performance.now() - t0 < 3000) {
                        card = document.getElementById('glossary-hovercard');
                        if (card && !card.hidden) break;
                        await new Promise(r => setTimeout(r, 30));
                    }
                    const cta = card ? card.querySelector('.glossary-hovercard-link') : null;
                    if (!card || !cta) return { error: 'missing-card-or-cta' };
                    cta.focus();
                    await new Promise(r => setTimeout(r, 40));
                    const focusInCardBefore = card.contains(document.activeElement);
                    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
                    await new Promise(r => setTimeout(r, 40));
                    const cardHiddenAfterEsc1 = Boolean(card.hidden);
                    const focusRestoredToLink = document.activeElement === link;
                    const sidenoteOpenAfterEsc1 = Boolean(sidenote.open);
                    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
                    await new Promise(r => setTimeout(r, 40));
                    const sidenoteOpenAfterEsc2 = Boolean(sidenote.open);
                    return {
                        focusInCardBefore,
                        cardHiddenAfterEsc1,
                        focusRestoredToLink,
                        sidenoteOpenAfterEsc1,
                        sidenoteOpenAfterEsc2
                    };
                })()""",
            )
            self.assertNotIn("error", cta_escape, cta_escape)
            self.assertTrue(cta_escape["focusInCardBefore"], cta_escape)
            self.assertTrue(cta_escape["cardHiddenAfterEsc1"], cta_escape)
            self.assertTrue(cta_escape["focusRestoredToLink"], cta_escape)
            self.assertTrue(cta_escape["sidenoteOpenAfterEsc1"], cta_escape)
            self.assertFalse(cta_escape["sidenoteOpenAfterEsc2"], cta_escape)

            # (c) Explicit right-edge flipping on 1440px desktop viewport: link near right edge flips "-right"
            #     and clamps strictly within [12, innerWidth - 12].
            right_edge = qa._eval_js(
                cdp,
                """(async () => {
                    const probe = document.createElement('a');
                    probe.className = 'glossary-wiki-link';
                    probe.setAttribute('data-glossary-term', 'gaussian-wick');
                    probe.setAttribute('href', '../../notes/feed/gaussian-wick-energy.html');
                    probe.textContent = 'Right-edge probe';
                    probe.style.cssText = 'position:fixed; right:16px; top:200px; z-index:50;';
                    document.body.appendChild(probe);
                    try {
                        probe.dispatchEvent(new MouseEvent('mouseover', { bubbles: true, cancelable: true }));
                        const t0 = performance.now();
                        let card = null;
                        while (performance.now() - t0 < 3000) {
                            card = document.getElementById('glossary-hovercard');
                            if (card && !card.hidden && card.getAttribute('data-term-id') === 'gaussian-wick') break;
                            await new Promise(r => setTimeout(r, 30));
                        }
                        if (!card || card.hidden) return { error: 'right-edge-card-did-not-open' };
                        const rect = card.getBoundingClientRect();
                        return {
                            placement: card.getAttribute('data-placement') || '',
                            left: rect.left,
                            right: rect.right,
                            innerWidth: window.innerWidth,
                            scrollWidth: document.documentElement.scrollWidth
                        };
                    } finally {
                        probe.remove();
                    }
                })()""",
            )
            self.assertNotIn("error", right_edge, right_edge)
            self.assertTrue(right_edge["placement"].endswith("-right"), right_edge)
            self.assertLessEqual(right_edge["right"], right_edge["innerWidth"] - 12)
            self.assertGreaterEqual(right_edge["left"], 12)
            self.assertLessEqual(right_edge["scrollWidth"], right_edge["innerWidth"])
        finally:
            if cdp is not None:
                cdp.close()
            if proc is not None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
            server.shutdown()
            server.server_close()
            shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
