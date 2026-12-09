"""Regression tests enforcing single-source Warm Parchment visual identity and cross-page consistency."""

from __future__ import annotations

import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from bs4 import BeautifulSoup

PKG_ROOT = Path(__file__).resolve().parent.parent.parent
CSS_PATH = PKG_ROOT / "site" / "styles" / "custom.css"
IDENTITY_DOC = PKG_ROOT / "doc" / "VISUAL_IDENTITY.md"
PUBLIC_OUT = PKG_ROOT / "build" / "_site"

_REQUIRED_ROOT_TOKENS: dict[str, str] = {
    "--bg-paper": "#F4EFE3",
    "--bg-subtle": "#ECE4D3",
    "--ink-primary": "#26231F",
    "--ink-secondary": "#433E38",
    "--ink-muted": "#5C554C",
    "--ink-quiet": "#5C554C",
    "--rule-stone": "#CFC4AE",
    "--rule-soft": "#DFD6C3",
    "--bond-x-red": "#E41A1C",
    "--bond-y-green": "#3B8E38",
    "--bond-z-blue": "#005A8D",
    "--focus-ring": "#005A8D",
    "--pdf-navy": "#1A365D",
    "--pdf-teal": "#1B6B5A",
    "--pdf-ochre": "#9A5A00",
    "--pdf-crimson": "#A81C3E",
    "--hue-sage-ink": "#266153",
    "--hue-sky-ink": "#0E5E8C",
    "--hue-indigo-ink": "#35507D",
    "--hue-ochre-ink": "#6B467A",
    "--hue-rose-ink": "#9A3B54",
}


def _relative_luminance(hex_color: str) -> float:
    raw = hex_color.lstrip("#")
    chans = [int(raw[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in chans]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1, l2 = sorted((_relative_luminance(fg_hex), _relative_luminance(bg_hex)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


class TestVisualIdentityConsistency(unittest.TestCase):
    def test_css_root_tokens_and_visual_identity_doc_in_sync(self) -> None:
        css = CSS_PATH.read_text(encoding="utf-8")
        doc = IDENTITY_DOC.read_text(encoding="utf-8")
        for var_name, expected_hex in _REQUIRED_ROOT_TOKENS.items():
            pattern = rf"{re.escape(var_name)}\s*:\s*{re.escape(expected_hex)}\s*;"
            self.assertRegex(
                css,
                re.compile(pattern, re.IGNORECASE),
                f"Missing or drifted CSS :root token {var_name}: {expected_hex}",
            )
        self.assertIn("`--bg-paper` | `#F4EFE3`", doc)
        self.assertIn("`--bg-subtle` | `#ECE4D3`", doc)
        self.assertIn("`--rule-stone` | `#CFC4AE`", doc)
        self.assertIn(".seminar-video-figure video", css)
        self.assertNotIn("background:var(--pdf-navy)", css)
        self.assertNotIn("background:#eef2f7", css)

    def test_warm_vellum_wcag_contrast_ratios(self) -> None:
        bg = _REQUIRED_ROOT_TOKENS["--bg-paper"]
        subtle = _REQUIRED_ROOT_TOKENS["--bg-subtle"]
        self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS["--ink-primary"], bg), 13.0)
        self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS["--ink-secondary"], bg), 8.5)
        self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS["--ink-muted"], bg), 5.8)
        self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS["--bond-z-blue"], bg), 6.0)
        self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS["--ink-muted"], subtle), 4.5)
        self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS["--bond-z-blue"], subtle), 4.5)
        for token in (
            "--pdf-navy",
            "--pdf-teal",
            "--pdf-ochre",
            "--pdf-crimson",
            "--hue-sage-ink",
            "--hue-sky-ink",
            "--hue-indigo-ink",
            "--hue-ochre-ink",
            "--hue-rose-ink",
        ):
            self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS[token], bg), 4.5)
        for token in ("--hue-sage-ink", "--hue-sky-ink", "--hue-indigo-ink", "--hue-ochre-ink", "--hue-rose-ink"):
            self.assertGreaterEqual(_contrast_ratio(_REQUIRED_ROOT_TOKENS[token], subtle), 4.5)

    def test_notes_cards_remain_unboxed_and_spacing_tokens_exist(self) -> None:
        css = CSS_PATH.read_text(encoding="utf-8")
        for tok in ("--measure-page", "--measure-prose", "--space-track-y", "--space-card-pad-y", "--space-row-y"):
            self.assertIn(f"{tok}:", css, f"Missing whitespace token {tok}")
        self.assertIn(".seminar-module-card { padding:var(--space-card-pad-y) 0 0.25rem; border:none;", css)
        self.assertNotIn(".seminar-module-card.mode-sequence-collection { border-left:", css)

    def test_public_html_has_no_raw_inline_palette_overrides(self) -> None:
        self.assertTrue(PUBLIC_OUT.is_dir(), f"Expected built public site at {PUBLIC_OUT}")
        forbidden_inline = ("#fef3c7", "#b45309", "#9a5800", "background:#ffffff")
        for html_file in sorted(PUBLIC_OUT.rglob("*.html")):
            low = html_file.read_text(encoding="utf-8").lower()
            for token in forbidden_inline:
                self.assertNotIn(token, low, f"Raw inline style token {token!r} found in {html_file}")

    def test_home_and_research_flagship_svgs_remain_strictly_text_free(self) -> None:
        for folder in ("home", "research"):
            svg_dir = PUBLIC_OUT / "assets" / "img" / "gallery" / folder
            svgs = sorted(svg_dir.glob("*.svg"))
            self.assertGreater(len(svgs), 0, f"No SVGs found under {svg_dir}")
            for svg_path in svgs:
                root = ET.parse(svg_path).getroot()
                text_nodes = [
                    el.tag
                    for el in root.iter()
                    if el.tag.endswith("}text")
                    or el.tag == "text"
                    or el.tag.endswith("}tspan")
                    or el.tag == "tspan"
                ]
                self.assertEqual(
                    len(text_nodes),
                    0,
                    f"Flagship SVG under {folder}/ must stay text-free per VISUAL_IDENTITY §1.3: {svg_path.name}",
                )

        cover_svgs = [
            PUBLIC_OUT / "assets" / "img" / "seminars" / "majorana-spin-cover-art.svg",
            *sorted((PUBLIC_OUT / "assets" / "img" / "seminars").glob("cover-*.svg")),
        ]
        self.assertGreaterEqual(len(cover_svgs), 9, "Expected majorana-spin-cover-art.svg plus 8 bespoke track covers")
        for svg_path in cover_svgs:
            self.assertTrue(svg_path.is_file(), f"Missing seminar cover SVG: {svg_path}")
            root = ET.parse(svg_path).getroot()
            text_nodes = [
                el.tag
                for el in root.iter()
                if el.tag.endswith(("}text", "}tspan")) or el.tag in ("text", "tspan")
            ]
            self.assertEqual(
                len(text_nodes),
                0,
                f"Seminar cover art SVG must stay strictly text-free: {svg_path.name}",
            )

    def test_public_seminar_pngs_and_video_posters_use_warm_parchment_corners(self) -> None:
        if importlib.util.find_spec("PIL") is None:
            self.skipTest("Pillow is optional for pixel corner verification")
        from PIL import Image

        png_targets = list((PUBLIC_OUT / "assets" / "img" / "seminars").glob("*.png")) + list(
            (PUBLIC_OUT / "assets" / "video").glob("*_poster.png")
        )
        self.assertGreater(len(png_targets), 0)
        for png_path in sorted(png_targets):
            with Image.open(png_path) as im:
                rgb = im.convert("RGB")
                corner = rgb.getpixel((2, 2))
            matches_target = any(
                all(abs(ch - target) <= 8 for ch, target in zip(corner, ref, strict=True))
                for ref in ((0xF4, 0xEF, 0xE3), (0xFA, 0xF6, 0xEE))
            )
            self.assertTrue(matches_target, f"Non-parchment outer border {corner} in {png_path.name}")

    def test_published_feed_and_seminar_pages_share_lead_strip_and_back_navigation(self) -> None:
        feed_pages = sorted((PUBLIC_OUT / "notes" / "feed").glob("*.html"))
        self.assertGreaterEqual(len(feed_pages), 10)
        for feed_html in feed_pages:
            raw = feed_html.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            if soup.select_one('div.seminar-callout[role="status"]'):
                # Client-side redirect stub for moved sc-MFT modules
                self.assertIn("window.location.replace", raw)
                continue
            self.assertIsNotNone(
                soup.select_one(".feed-lead-strip"), f"Missing .feed-lead-strip in {feed_html.name}"
            )
            self.assertIsNotNone(
                soup.select_one(".note-provenance[hidden]"),
                f"Missing hidden provenance metadata in {feed_html.name}",
            )
            back = soup.select_one("p.seminar-back-link a")
            self.assertIsNotNone(back, f"Missing bottom back link in {feed_html.name}")
            self.assertEqual(back.get("href"), "../index.html")

        seminar_pages = [
            p
            for p in sorted((PUBLIC_OUT / "seminars").rglob("*.html"))
            if p.parent.name != "seminars"
        ]
        self.assertGreaterEqual(len(seminar_pages), 5)
        for sem_html in seminar_pages:
            raw = sem_html.read_text(encoding="utf-8")
            soup = BeautifulSoup(raw, "html.parser")
            if soup.select_one('div.seminar-callout[role="status"]'):
                # Client-side redirect stub for moved foundational modules
                self.assertIn("window.location.replace", raw)
                continue
            self.assertIsNotNone(
                soup.select_one(".seminar-lead-strip"),
                f"Missing .seminar-lead-strip in {sem_html.name}",
            )
            back = soup.select_one("p.seminar-back-link a")
            self.assertIsNotNone(back, f"Missing bottom back link in {sem_html.name}")

    def test_interactive_canvases_and_island_svgs_use_canonical_palette(self) -> None:
        forbidden_legacy_hexes = (
            "#fcf9f2",
            "#faf6ee",
            "#00639a",
            "#b91c1c",
            "#1d3557",
            "#216e5a",
            "#9e2a3b",
            "#9a6324",
            "#24211d",
            "#d9d2c5",
            "#fdfbf7",
            "#1e242b",
        )
        asset_paths = [
            *sorted((PKG_ROOT / "site" / "assets" / "js").glob("*.mjs")),
            *sorted((PKG_ROOT / "site" / "assets" / "img" / "islands").glob("*.svg")),
        ]
        self.assertGreaterEqual(len(asset_paths), 10)
        for path in asset_paths:
            lower_text = path.read_text(encoding="utf-8").lower()
            for hex_code in forbidden_legacy_hexes:
                self.assertNotIn(
                    hex_code,
                    lower_text,
                    f"Legacy off-token palette color {hex_code} found in {path.relative_to(PKG_ROOT)}",
                )

    def test_public_svgs_have_no_missing_deligne_product_glyph(self) -> None:
        for svg_path in sorted((PKG_ROOT / "site" / "assets" / "img").rglob("*.svg")):
            self.assertNotIn(
                "\u22a0",
                svg_path.read_text(encoding="utf-8"),
                f"Missing-font glyph U+22A0 (⊠) found in {svg_path.relative_to(PKG_ROOT)}",
            )


if __name__ == "__main__":
    unittest.main()
