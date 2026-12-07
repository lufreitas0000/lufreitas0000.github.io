---
trigger: always_on
description: Personal website public identity, privacy token exclusions, and anti-fabrication policy.
---
<!-- @LOCAL-OVERRIDE: repo-specific customization -->
# Rule 03: Website Editorial & Privacy Hygiene

1. **Identity & Contact:** Display name is **Lu Freitas**; earlier peer-reviewed articles are cited as **L. R. D. Freitas** / **Lucas R. D. Freitas** with discreet continuity note on `About Me` only. Public email is `lu.rdf@icloud.com` (footer only).
2. **Forbidden Private Tokens (Prose, HTML & Vector SVGs):** Never emit `physics.freitas@gmail.com`, retired `@fisica.ufrn.br` emails, `CPF`, `RG:`, `IMPA_ENROLMENT_HISTORY_PRIVATE`, `MASTER_PROFILE_PRIVATE`, or private/local-only repository slugs anywhere in `site/`, `build/`, or SVG `<text>` elements.
3. **Anti-Fabrication:** Never invent DOIs, arXiv IDs, citations, or unpublished claims.
4. **Single-Source Edits vs. Generated Files:** Edit canonical Markdown sources under `site/content/**` rather than hand-editing generated `.qmd` outputs (e.g., `site/about.qmd`), which rebuild scripts overwrite.
5. **Visual Palette, Typography & Raw HTML Math:** Preserve the Warm Parchment ground (`#FAF6EE` / RGB `(250, 246, 238)`, zero corner drift on rasters), `--pdf-*` CSS tokens, `Bitstream Charter` display/figure typography (never hardcode `Georgia, serif`), and ASCII `×` glyphs inside SVGs (never `⊠` `U+22A0`). Inside raw HTML `<figcaption>` blocks, wrap math in explicit `$...$` MathJax delimiters. Keep `Home` zero-scroll and captionless, and avoid mid-sentence links in running prose.
6. **Source-First Media Provenance:** Never introduce baked PNG/SVG/MP4 assets without linking them to an editable upstream scene in `meta/visual-studio` (or a sibling repo's source generator) when edited or newly created.
7. **Feed vs. Seminars Boundary & Numbering:** Reserve `Feed` strictly for *Context of Discovery* (`YYYY-MM-DD` logs, announcements, atomic milestones) and `Seminars & Courses` for *Context of Justification* (curated pedagogical tracks). Archive superseded Feed drafts cleanly under `doc/archive/superseded_feed_drafts/` and assign unique `order` slots without collisions before merging.
