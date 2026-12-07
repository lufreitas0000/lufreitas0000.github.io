#!/usr/bin/env python3
"""Generate archival Warm Vellum (#F4EFE3) honeycomb PWA icons for iOS/iPadOS/Android."""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw

BG_PAPER_RGB = (0xF4, 0xEF, 0xE3)
BG_SUBTLE_RGB = (0xEC, 0xE4, 0xD3)
NAVY_RGB = (0x1A, 0x36, 0x5D)
INK_RGB = (0x26, 0x23, 0x1F)
RED_RGB = (0xE4, 0x1A, 0x1C)
GREEN_RGB = (0x3B, 0x8E, 0x38)
BLUE_RGB = (0x00, 0x5A, 0x8D)
RULE_RGB = (0xCF, 0xC4, 0xAE)


def render_kitaev_icon(size: int, *, maskable: bool = False) -> Image.Image:
    """Render one supersampled 4x antialiased Kitaev honeycomb emblem on #F4EFE3."""
    scale = 4
    w = size * scale
    img = Image.new("RGB", (w, w), BG_PAPER_RGB)
    draw = ImageDraw.Draw(img)

    cx = w / 2.0
    cy = w / 2.0
    # Maskable safe zone is central circle of diameter ~0.80w (radius ~0.40w); stay <= 0.31w.
    hex_r = w * (0.29 if maskable else 0.36)

    if not maskable:
        # Subtle archival border frame
        pad = round(w * 0.04)
        draw.rounded_rectangle(
            [pad, pad, w - pad, w - pad],
            radius=round(w * 0.14),
            outline=RULE_RGB,
            width=max(2, round(w * 0.012)),
        )

    # Outer hexagon fill + border
    hex_pts = []
    for k in range(6):
        ang = math.radians(30 + 60 * k)
        hex_pts.append((cx + hex_r * math.cos(ang), cy + hex_r * math.sin(ang)))

    draw.polygon(hex_pts, fill=BG_SUBTLE_RGB)
    stroke_w = max(3, round(w * 0.026))
    for i in range(6):
        p1 = hex_pts[i]
        p2 = hex_pts[(i + 1) % 6]
        draw.line([p1, p2], fill=NAVY_RGB, width=stroke_w, joint="curve")

    # Central sublattice A site radiating x (red), y (green), z (blue) Kitaev bonds to alternate vertices
    bond_w = max(4, round(w * 0.036))
    node_r = max(4, round(w * 0.044))
    # Symmetric Y-star radiating at -90 (z blue), +30 (y green), +150 (x red)
    bonds = [
        (hex_pts[4], BLUE_RGB),
        (hex_pts[0], GREEN_RGB),
        (hex_pts[2], RED_RGB),
    ]
    for target, color in bonds:
        tx = cx + (target[0] - cx) * 0.88
        ty = cy + (target[1] - cy) * 0.88
        draw.line([(cx, cy), (tx, ty)], fill=color, width=bond_w)
        nr = node_r * 0.72
        draw.ellipse([target[0] - nr, target[1] - nr, target[0] + nr, target[1] + nr], fill=NAVY_RGB)

    # Center site dot
    draw.ellipse([cx - node_r, cy - node_r, cx + node_r, cy + node_r], fill=INK_RGB)

    return img.resize((size, size), resample=Image.Resampling.LANCZOS)


def generate_all_icons(repo_root: Path) -> list[Path]:
    icons_dir = repo_root / "site" / "assets" / "img" / "icons"
    icons_dir.mkdir(parents=True, exist_ok=True)
    specs = [
        ("apple-touch-icon-180.png", 180, False),
        ("icon-192.png", 192, False),
        ("icon-512.png", 512, False),
        ("icon-maskable-512.png", 512, True),
    ]
    written: list[Path] = []
    for filename, sz, maskable in specs:
        out = icons_dir / filename
        render_kitaev_icon(sz, maskable=maskable).save(out, format="PNG", optimize=True)
        written.append(out)
    return written


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    for p in generate_all_icons(root):
        print(f"Generated {p.relative_to(root)}")
