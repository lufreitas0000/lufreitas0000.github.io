#!/usr/bin/env python3
"""Zero-LLM media provenance & website hygiene linter (`make check-media-provenance`)."""

from __future__ import annotations

import argparse
import importlib.util
import re
import struct
import sys
import zlib
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from web_engine.domain.contracts import FORBIDDEN_PRIVATE_TOKENS  # noqa: E402
from web_engine.infra.markdown_repo import FileSystemContentRepository  # noqa: E402

PRIVATE_REPO_SLUGS: tuple[str, ...] = (
    "kitaev-walk-geometry",
    "kitaev-disordered",
    "kitaev-superconductor-interface",
    "kitaev-non-integrable",
    "quadrupolar-ksl-sc",
    "kitaev-derivation-spin32",
    "qsl-microscopic-models",
    "website-embargo-vault",
    "personal-secretary",
)

PARCHMENT_RGB: tuple[int, int, int] = (0xF4, 0xEF, 0xE3)
PARCHMENT_RGB_TARGETS: tuple[tuple[int, int, int], ...] = (
    (0xF4, 0xEF, 0xE3),  # Refined Warm Vellum (#F4EFE3)
    (0xFA, 0xF6, 0xEE),  # Legacy Warm Parchment (#FAF6EE)
)
PARCHMENT_TOLERANCE = 8
VALID_EPISTEMIC_CLASSES: frozenset[str] = frozenset(
    {
        "exact_data_plot",
        "symbolic_diagram",
        "programmatic_animation",
        "ai_conceptual_art",
    }
)

_FIGCAP_RE = re.compile(r"<figcaption\b[^>]*>(.*?)</figcaption>", re.DOTALL | re.IGNORECASE)
_MATH_SPAN_RE = re.compile(r"\$\$[^$]*\$\$|\$[^$]*\$|\\\([^)]*\\\)|\\\[[^\]]*\\\]", re.DOTALL)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_BARE_SUB_SUP_RE = re.compile(r"[A-Za-z0-9]_[A-Za-z0-9{]|[A-Za-z0-9]\^[A-Za-z0-9{-]")
_DATA_URI_BASE64_RE = re.compile(r"data:[a-z0-9/+.-]+;base64,[A-Za-z0-9+/=]+", re.IGNORECASE)


def _paeth_predictor(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def read_png_rgb_pixel(png_path: Path, x: int = 2, y: int = 2) -> tuple[int, int, int]:
    """Decode an RGB pixel at (x, y) using pure stdlib (fallback to PIL for exotic modes)."""
    data = png_path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a PNG file: {png_path}")

    pos = 8
    width = height = bit_depth = color_type = interlace = 0
    idat_parts: list[bytes] = []
    saw_ihdr = False
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos : pos + 8])
        chunk_data = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, _comp, _filt, interlace = struct.unpack(
                ">IIBBBBB", chunk_data
            )
            saw_ihdr = True
        elif ctype == b"IDAT":
            idat_parts.append(chunk_data)
        elif ctype == b"IEND":
            break

    if not saw_ihdr:
        raise ValueError(f"PNG missing IHDR: {png_path}")
    if x < 0 or y < 0 or x >= width or y >= height:
        raise ValueError(f"Pixel ({x}, {y}) out of bounds ({width}x{height}) in {png_path}")

    # Pure-stdlib fast path for 8-bit non-interlaced RGB (2) or RGBA (6)
    if bit_depth == 8 and interlace == 0 and color_type in (2, 6):
        bpp = 3 if color_type == 2 else 4
        stride = width * bpp
        raw = zlib.decompress(b"".join(idat_parts))
        prev = bytearray(stride)
        offset = 0
        for row_idx in range(y + 1):
            filt = raw[offset]
            offset += 1
            scan = raw[offset : offset + stride]
            offset += stride
            recon = bytearray(stride)
            if filt == 0:
                recon[:] = scan
            elif filt == 1:
                for i in range(stride):
                    left = recon[i - bpp] if i >= bpp else 0
                    recon[i] = (scan[i] + left) & 0xFF
            elif filt == 2:
                for i in range(stride):
                    recon[i] = (scan[i] + prev[i]) & 0xFF
            elif filt == 3:
                for i in range(stride):
                    left = recon[i - bpp] if i >= bpp else 0
                    recon[i] = (scan[i] + ((left + prev[i]) >> 1)) & 0xFF
            elif filt == 4:
                for i in range(stride):
                    left = recon[i - bpp] if i >= bpp else 0
                    up = prev[i]
                    up_left = prev[i - bpp] if i >= bpp else 0
                    recon[i] = (scan[i] + _paeth_predictor(left, up, up_left)) & 0xFF
            else:
                raise ValueError(f"Unsupported PNG filter {filt} in {png_path}")
            if row_idx == y:
                idx = x * bpp
                return (recon[idx], recon[idx + 1], recon[idx + 2])
            prev = recon

    if importlib.util.find_spec("PIL") is not None:
        from PIL import Image

        with Image.open(png_path) as im:
            r, g, b = im.convert("RGB").getpixel((x, y))
            return (int(r), int(g), int(b))

    raise ValueError(
        f"Unsupported PNG format (bit_depth={bit_depth}, color_type={color_type}, interlace={interlace}) in {png_path}"
    )


def check_svgs(repo_root: Path) -> list[str]:
    """Scan all SVGs under site/assets/ for forbidden tokens, private slugs, and tofu '⊠'."""
    issues: list[str] = []
    assets_dir = repo_root / "site" / "assets"
    if not assets_dir.is_dir():
        return [f"Missing assets directory: {assets_dir}"]

    forbidden_lower = [(tok, tok.lower()) for tok in (*FORBIDDEN_PRIVATE_TOKENS, *PRIVATE_REPO_SLUGS)]
    for svg_path in sorted(assets_dir.rglob("*.svg")):
        rel = svg_path.relative_to(repo_root)
        text = svg_path.read_text(encoding="utf-8", errors="replace")
        if "\u22a0" in text:
            issues.append(f"SVG contains tofu glyph U+22A0 ('⊠'): {rel}")
        # Strip base64 raster payloads inside <image xlink:href="data:...;base64,..."> so random bytes never mimic short tokens
        low = _DATA_URI_BASE64_RE.sub("", text).lower()
        for raw_tok, tok_low in forbidden_lower:
            if tok_low in low:
                issues.append(f"SVG contains forbidden token {raw_tok!r}: {rel}")
    return issues


def check_parchment_png_corners(repo_root: Path) -> list[str]:
    """Assert outer border pixels of seminar PNGs and video posters match Warm Parchment (#FAF6EE)."""
    issues: list[str] = []
    targets = sorted((repo_root / "site" / "assets" / "img" / "seminars").glob("*.png")) + sorted(
        (repo_root / "site" / "assets" / "video").glob("*_poster.png")
    )
    for png_path in targets:
        rel = png_path.relative_to(repo_root)
        try:
            rgb = read_png_rgb_pixel(png_path, x=2, y=2)
        except Exception as exc:  # noqa: BLE001
            issues.append(f"PNG corner read failed for {rel}: {exc}")
            continue
        matches_any = any(
            all(abs(ch - target) <= PARCHMENT_TOLERANCE for ch, target in zip(rgb, ref, strict=True))
            for ref in PARCHMENT_RGB_TARGETS
        )
        if not matches_any:
            issues.append(f"Non-parchment outer corner {rgb} (expected ~{PARCHMENT_RGB}) in {rel}")
    return issues


def check_raw_html_figcaptions(repo_root: Path) -> list[str]:
    """Flag bare '_' or '^' inside raw HTML <figcaption> blocks outside TeX math delimiters."""
    issues: list[str] = []
    content_dir = repo_root / "site" / "content"
    if not content_dir.is_dir():
        return [f"Missing content directory: {content_dir}"]
    for md_path in sorted(content_dir.rglob("*.md")):
        rel = md_path.relative_to(repo_root)
        text = md_path.read_text(encoding="utf-8")
        for match in _FIGCAP_RE.finditer(text):
            cleaned = _MATH_SPAN_RE.sub("", match.group(1))
            cleaned = _HTML_TAG_RE.sub("", cleaned)
            if _BARE_SUB_SUP_RE.search(cleaned):
                snippet = " ".join(cleaned.split())[:80]
                issues.append(f"Raw <figcaption> has unescaped '_' or '^' in {rel}: {snippet!r}")
    return issues


def check_feed_uniqueness(repo_root: Path) -> list[str]:
    """Verify Feed slugs are unique and visible non-daily-log Feed posts have unique `order`."""
    issues: list[str] = []
    site_root = repo_root / "site"
    if not (site_root / "content" / "feed").is_dir():
        return [f"Missing feed content directory: {site_root / 'content' / 'feed'}"]
    nodes = FileSystemContentRepository(site_root=site_root).load_feed_nodes()

    slugs: dict[str, list[str]] = {}
    orders: dict[int, list[str]] = {}
    for node in nodes:
        fname = Path(node.source_path).name
        slugs.setdefault(node.node_id, []).append(fname)
        if node.visible and node.kind != "daily-log":
            orders.setdefault(node.order, []).append(fname)

    for slug, files in sorted(slugs.items()):
        if len(files) > 1:
            issues.append(f"Duplicate Feed slug {slug!r} across {files}")
    for order_val, files in sorted(orders.items()):
        if len(files) > 1:
            issues.append(f"Duplicate visible Feed order={order_val} across {files}")
    return issues


def check_media_manifest(repo_root: Path) -> list[str]:
    """Validate site/assets/MEDIA_MANIFEST.yaml paths, fields, and optional sibling scene links."""
    manifest_path = repo_root / "site" / "assets" / "MEDIA_MANIFEST.yaml"
    if not manifest_path.is_file():
        return [f"Missing media manifest: {manifest_path.relative_to(repo_root)}"]

    try:
        data = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return [f"Invalid YAML in MEDIA_MANIFEST.yaml: {exc}"]

    if not isinstance(data, dict):
        return ["MEDIA_MANIFEST.yaml root must be a mapping"]

    issues: list[str] = []
    if data.get("schema_version") != 1:
        issues.append("MEDIA_MANIFEST.yaml `schema_version` must equal 1")

    assets = data.get("assets")
    if not isinstance(assets, list) or len(assets) == 0:
        issues.append("MEDIA_MANIFEST.yaml `assets` must be a non-empty list")
        return issues

    assets_dir = repo_root / "site" / "assets"
    sibling_vs = repo_root.parents[1] / "meta" / "visual-studio" if len(repo_root.parents) >= 2 else None
    seen_paths: set[str] = set()

    for idx, entry in enumerate(assets):
        if not isinstance(entry, dict):
            issues.append(f"MEDIA_MANIFEST.yaml `assets[{idx}]` must be a mapping")
            continue
        for req in ("asset_path", "origin_repo", "epistemic_class", "alt"):
            val = entry.get(req)
            if not isinstance(val, str) or not val.strip():
                issues.append(f"MEDIA_MANIFEST.yaml `assets[{idx}].{req}` is required")

        asset_path = entry.get("asset_path")
        if isinstance(asset_path, str) and asset_path.strip():
            if asset_path in seen_paths:
                issues.append(f"MEDIA_MANIFEST.yaml duplicate asset_path: {asset_path}")
            seen_paths.add(asset_path)
            if not (assets_dir / asset_path).is_file():
                issues.append(f"MEDIA_MANIFEST.yaml missing asset on disk: site/assets/{asset_path}")

        ep_class = entry.get("epistemic_class")
        if isinstance(ep_class, str) and ep_class not in VALID_EPISTEMIC_CLASSES:
            issues.append(f"MEDIA_MANIFEST.yaml `assets[{idx}].epistemic_class` invalid: {ep_class!r}")

        scene_manifest = entry.get("scene_manifest")
        if (
            isinstance(scene_manifest, str)
            and scene_manifest.strip()
            and sibling_vs is not None
            and sibling_vs.is_dir()
            and entry.get("origin_repo") == "meta/visual-studio"
            and not (sibling_vs / scene_manifest).is_file()
        ):
            issues.append(
                f"MEDIA_MANIFEST.yaml missing upstream scene_manifest: meta/visual-studio/{scene_manifest}"
            )

    return issues


def run_all_checks(repo_root: Path) -> dict[str, list[str]]:
    """Run all deterministic media provenance and hygiene checks."""
    return {
        "svgs": check_svgs(repo_root),
        "parchment_png_corners": check_parchment_png_corners(repo_root),
        "raw_html_figcaptions": check_raw_html_figcaptions(repo_root),
        "feed_uniqueness": check_feed_uniqueness(repo_root),
        "media_manifest": check_media_manifest(repo_root),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify website media provenance and hygiene")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    args = parser.parse_args(argv)

    results = run_all_checks(args.repo_root.resolve())
    total_issues = 0
    for name, issues in results.items():
        if issues:
            total_issues += len(issues)
            print(f"FAIL [{name}] ({len(issues)} issue(s)):")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print(f"PASS [{name}]")
    return 1 if total_issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
