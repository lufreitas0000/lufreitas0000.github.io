"""Unit and regression tests for media provenance linter and CDP visual QA helpers."""

from __future__ import annotations

import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
for p in (REPO_ROOT / "src", REPO_ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import check_media_provenance as cmp_mod  # noqa: E402
import qa_visual_cdp as cdp_mod  # noqa: E402


def _write_solid_rgb_png(path: Path, width: int, height: int, rgb: tuple[int, int, int]) -> None:
    """Write a minimal valid 8-bit non-interlaced RGB PNG using pure stdlib."""

    def chunk(ctype: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack(">I4s", len(data), ctype) + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    row = b"\x00" + (bytes(rgb) * width)
    idat = zlib.compress(row * height)
    png_bytes = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png_bytes)


class TestMediaProvenanceChecks(unittest.TestCase):
    def test_live_repo_passes_all_media_provenance_checks(self) -> None:
        results = cmp_mod.run_all_checks(REPO_ROOT)
        for name, issues in results.items():
            self.assertEqual(issues, [], f"Live check {name!r} failed: {issues}")

    def test_synthetic_negative_cases_are_caught(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "site" / "assets" / "img" / "seminars").mkdir(parents=True)
            (root / "site" / "assets" / "video").mkdir(parents=True)
            (root / "site" / "content" / "feed").mkdir(parents=True)

            # 1. SVG with private repo slug and U+22A0 tofu glyph
            bad_svg = root / "site" / "assets" / "img" / "bad.svg"
            bad_svg.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg"><text>kitaev-walk-geometry ⊠</text></svg>',
                encoding="utf-8",
            )
            svg_issues = cmp_mod.check_svgs(root)
            self.assertEqual(len(svg_issues), 2)

            # 2. PNG with off-parchment corner (#000000) vs clean parchment (#FAF6EE)
            good_png = root / "site" / "assets" / "img" / "seminars" / "good.png"
            bad_png = root / "site" / "assets" / "img" / "seminars" / "bad.png"
            _write_solid_rgb_png(good_png, 8, 8, (250, 246, 238))
            _write_solid_rgb_png(bad_png, 8, 8, (10, 20, 30))
            png_issues = cmp_mod.check_parchment_png_corners(root)
            self.assertEqual(len(png_issues), 1)
            self.assertIn("bad.png", png_issues[0])

            # 3. Raw HTML <figcaption> with bare underscore outside $...$
            md = root / "site" / "content" / "feed" / "01-good.md"
            md.write_text(
                "---\n"
                'title: "Valid note"\n'
                'slug: "note-1"\n'
                'date: "2026-12-01"\n'
                "order: 50\n"
                "visible: true\n"
                "---\n\n"
                "<figcaption>Safe $E_{var}$ but unsafe chi_b here.</figcaption>\n",
                encoding="utf-8",
            )
            fig_issues = cmp_mod.check_raw_html_figcaptions(root)
            self.assertEqual(len(fig_issues), 1)

            # 4. Duplicate visible non-daily-log order vs allowed shared daily-log order=100
            md2 = root / "site" / "content" / "feed" / "02-collide.md"
            md2.write_text(
                "---\n"
                'title: "Colliding order"\n'
                'slug: "note-2"\n'
                'date: "2026-12-02"\n'
                "order: 50\n"
                "visible: true\n"
                "---\n\n"
                "Clean prose.\n",
                encoding="utf-8",
            )
            log1 = root / "site" / "content" / "feed" / "log-2026-12-01-a.md"
            log2 = root / "site" / "content" / "feed" / "log-2026-12-02-b.md"
            for idx, lp in enumerate((log1, log2)):
                lp.write_text(
                    "---\n"
                    f'title: "Log {idx}"\n'
                    f'slug: "log-2026-12-0{idx+1}-test"\n'
                    'kind: "daily-log"\n'
                    f'event_date: "2026-12-0{idx+1}"\n'
                    "order: 100\n"
                    "visible: true\n"
                    "---\n\nLog.\n",
                    encoding="utf-8",
                )
            feed_issues = cmp_mod.check_feed_uniqueness(root)
            self.assertEqual(len(feed_issues), 1)
            self.assertIn("order=50", feed_issues[0])

            # 5. MEDIA_MANIFEST.yaml missing asset on disk
            (root / "site" / "assets" / "MEDIA_MANIFEST.yaml").write_text(
                "schema_version: 1\n"
                "assets:\n"
                "  - asset_path: img/seminars/missing.png\n"
                "    origin_repo: inline-legacy\n"
                "    epistemic_class: exact_data_plot\n"
                '    alt: "missing"\n',
                encoding="utf-8",
            )
            manifest_issues = cmp_mod.check_media_manifest(root)
            self.assertEqual(len(manifest_issues), 1)
            self.assertIn("missing.png", manifest_issues[0])


class TestQaVisualCdpHelpers(unittest.TestCase):
    def test_split_route_and_fragment(self) -> None:
        self.assertEqual(
            cdp_mod.split_route_and_fragment("seminars/track/page.html#fig-7"),
            ("/seminars/track/page.html", "fig-7"),
        )
        self.assertEqual(
            cdp_mod.split_route_and_fragment("/index.html"),
            ("/index.html", None),
        )

    def test_encode_ws_frame_short_and_extended(self) -> None:
        mask = b"\x01\x02\x03\x04"
        short_payload = b"hello"
        short_frame = cdp_mod.encode_ws_frame(short_payload, opcode=0x1, mask_key=mask)
        self.assertEqual(short_frame[0], 0x81)
        self.assertEqual(short_frame[1], 0x80 | len(short_payload))
        decoded = bytes(b ^ mask[i % 4] for i, b in enumerate(short_frame[6:]))
        self.assertEqual(decoded, short_payload)

        long_payload = b"x" * 200
        long_frame = cdp_mod.encode_ws_frame(long_payload, opcode=0x1, mask_key=mask)
        self.assertEqual(long_frame[1], 0x80 | 126)
        self.assertEqual(int.from_bytes(long_frame[2:4], "big"), 200)
        decoded_long = bytes(b ^ mask[i % 4] for i, b in enumerate(long_frame[8:]))
        self.assertEqual(decoded_long, long_payload)


if __name__ == "__main__":
    unittest.main()
