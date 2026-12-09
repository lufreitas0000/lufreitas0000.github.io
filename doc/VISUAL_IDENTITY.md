# Lu Freitas Personal Research Website — Visual Identity & Content Architecture (`VISUAL_IDENTITY.md`)

Date: 8 December 2026. Approved visual identity and content grounding specification (v6 — Unboxed Notes & 4-Hue Mineral Archival Palette).

---

## 1. Core Message & Structural Principles

The website serves as a personal research home, living open CV, and scientific notebook for **Lu Freitas** (PhD in Physics, UFRN, 2024). Its architecture follows four guiding decisions:

1. **`Home` as a Single-Screen (`100vh`) Entrance / README Page (Zero Equations, Zero Scroll):**
   - Fits on a single standard desktop screen without scrolling.
   - Introduces Lu's scientific approach—connecting concrete lattice models to emergent low-energy descriptions and mathematical principles that constrain which phases, excitations, and responses nature can support, while viewing science as social knowledge—followed by a compact page directory and a clean, text-free, caption-free native vector honeycomb illustration in the right margin.
2. **Hyperlink & Visual Restraint (Distraction-Free Prose):**
   - Direct prose paragraphs across `Home`, `Research`, `Notes`, and `About Me` contain **zero mid-sentence hyperlinks**, eliminating visual clutter and supporting reading retention.
   - Hyperlinks appear only where structurally expected: the top navigation bar, the colophon strip, publication metadata lines (`Journal · DOI · arXiv`), collapsible Tufte Wiki sidenotes (`<details class="tufte-sidenote">`), glossary drawers, and reference or navigation blocks.
3. **Native Vector `.svg` Graphics, Unique Figure IDs & Epistemic Separation of Figures:**
   - All TikZ and arXiv figures are converted from vector PDFs to **native `.svg` vector graphics** via `pdftocairo -svg` or compiled `dvisvgm`.
   - On `Home` and `Research`, textual labels (`BT ... ET` blocks) and coordinate axes are stripped from flagship figures and **no captions are shown**, so the figures act purely as clean geometric visual identity alongside the prose.
   - On `Notes`, every module opens with a lightweight Mental-Image Plate (`placement: "fullwidth"`) and every captioned figure and video receives a deterministic, sitewide-unique Figure/Video ID (`<TOPIC-CODE>-F01`, `<TOPIC-CODE>-V01`) with a clickable anchor badge (`.figure-id-badge`).
4. **Epistemic Grounding Across Pages (Aligned with Research Statement V10):**
   - `Research` gives primary prominence to the doctoral core (**Electric polarization near vortices in the extended Kitaev model**, *npj Quantum Mater.* 2024), followed by the diagnostic spectroscopic contrast (**STS of Majorana zero modes**, *PRB* 2023 vs. **Magnetic quantum impurities in 2D magnets**, *PRB* 2024) and the operator-content obstruction along **Line defects in Kitaev spin liquids** (*PRB* 2022); the earlier undergraduate thermodynamics article (*RBEF* 2019) is retained in the bibliography and hidden drafts.
   - `Notes` holds structured, evergreen lecture notes, modular derivations, and interactive explorers grouped by physical system.
   - `About Me` discusses broader intellectual horizons (joining formal AQFT / von Neumann algebras to QIQM, Lean 4 formalization, and social and feminist epistemology including Helen E. Longino's *Science as Social Knowledge* and William P. Thurston's *On proof and progress in mathematics*) in natural biographical prose.

---

## 2. Color Palette Specification (Refined Warm Vellum — Strictly No Dark Mode)

### 2.1 Surface, Ink & Legacy Compatibility Tokens

| Token | Value | Role & Origin |
| :--- | :--- | :--- |
| `--bg-paper` | `#F4EFE3` | **Refined Warm Vellum** (matches `PWA_AND_PERSONAL_HUB_SPEC.md` §1; lowers OLED glare vs legacy `#FAF6EE` / `#FFFFFF`) |
| `--bg-subtle` | `#ECE4D3` | **Soft Archival Tint** (row hover wash, mobile bottom bar & PWA drawer) |
| `--ink-primary` | `#26231F` | **Warm Espresso Ink** (`> 13:1` AAA contrast on `#F4EFE3`; primary text and calm track/section headings) |
| `--ink-secondary` | `#433E38` | **Secondary Prose Ink** (`> 8.5:1` AAA contrast on `#F4EFE3` for subtitles & captions) |
| `--ink-muted` / `--ink-quiet` | `#5C554C` | **Muted Archival Slate** (`> 6.0:1` AA+ contrast on `#F4EFE3` for dates, metadata & labels) |
| `--rule-stone` | `#CFC4AE` | **Warm Stone Hairline** (`1px` horizontal section dividers and colophon rules) |
| `--rule-soft` | `#DFD6C3` | **Subtle Card Hairline** (soft sequence and table dividers) |
| `--bond-x-red` | `#E41A1C` | **Kitaev $x$-bond Scarlet Red** (reserved strictly for physical honeycomb $x$-bonds in diagrams) |
| `--bond-y-green` | `#3B8E38` | **Kitaev $y$-bond Leaf Green** (reserved strictly for physical honeycomb $y$-bonds in diagrams) |
| `--bond-z-blue` | `#005A8D` | **Kitaev $z$-bond Cobalt Blue & Link Color** (`> 6.3:1` AA+ contrast on `#F4EFE3`; vertical bonds & links) |
| `--normal-slate` | `#374151` | **Neutral Dark Slate** (replaces magenta for normal vectors $\mathbf{N}_x, \mathbf{N}_y, \mathbf{N}_z$) |
| `--accent-pink` | `#F3D3DA` | **Soft Petal Pink** (warmer Warm-Vellum-harmonized wash for `About Me` margin pills & vortex plaquettes) |
| `--accent-blue` | `rgba(91, 184, 232, 0.22)` | **Soft Mist Blue** (translucent wash harmonizing link blue with `About Me` margin pills & equation left borders) |
| `--pdf-navy` / `--pdf-teal` / `--pdf-ochre` / `--pdf-crimson` | `#1A365D` / `#1B6B5A` / `#9A5A00` / `#A81C3E` | Legacy LaTeX ink tokens preserved for backward compatibility (`>= 4.5:1` AA on `#F4EFE3`) |

### 2.2 Unified 4-Hue × 3-Intensity Mineral Archival Palette (Many-to-One Topic Map)

Across `Notes`, `Research`, `Feed`, and `About Me`, four desaturated mineral hue families (with the Blue family split into light **Sky-Slate** and deep **Steel-Indigo**) encode the **physical layer / intellectual domain** in three calibrated intensities:

| Hue Family | Ink Shade *(AA $\ge 4.5:1$ on `#F4EFE3`)* | Muted Structural Rule *(calm `2.5px` side bars)* | Soft Wash *(pills & tints)* | Many-to-One Domain Mapping (`Notes` · `Research` · `Feed` · `About Me`) |
| :--- | :--- | :--- | :--- | :--- |
| **Sage Green** | `--hue-sage-ink: #266153` (`6.4:1`) | `--hue-sage-rule` (`#5E9E8F` mixed with vellum) | `--hue-sage-wash` | `[FND]` Spin & Parton Foundations · `qmb` / Lean / `concept` Wiki notes · formal/stack pills |
| **Sky-Slate Blue** | `--hue-sky-ink: #0E5E8C` (`6.3:1`) | `--hue-sky-rule` (`#549EC8` mixed with vellum) | `--hue-sky-wash` | `[KSL]` Kitaev & Multipolar Spin Liquids · solvable KSL `Research` papers · bulk exact `qsl` posts |
| **Steel-Indigo Blue** | `--hue-indigo-ink: #35507D` (`6.9:1`) | `--hue-indigo-rule` (`#6E88B5` mixed with vellum) | `--hue-indigo-wash` | `[KMF]` Non-Integrable Kitaev Layers · extended-Kitaev `Research` papers · sc-MFT `qsl` posts |
| **Soft Lavender-Plum** | `--hue-ochre-ink: #6B467A` (`6.7:1`) | `--hue-ochre-rule` (`#9B78AB` mixed with vellum) | `--hue-ochre-wash` | `[KSL-SC]` Spin Liquid–Superconductor Hybrids · hybrid/interface & discovery logs |
| **Dusty Clay-Rose** | `--hue-rose-ink: #9A3B54` (`6.3:1`) | `--hue-rose-rule` (`#CF7D91` mixed with vellum) | `--hue-rose-wash` (`#F3D3DA`) | `[MIC]` Microscopic Models & Materials · 2D impurity `Research` paper · outreach/scope pills |

### 2.3 Primary Navigation, Unboxed Notes & Surface Harmonization

- **Five Primary Tabs:** `Home`, `Research`, `Notes`, `About Me`, and `Feed`. `Research` and `Notes` serve the evergreen *context of justification* (zero card boxes, zero card-top pill clutter, zero ALL CAPS), while `Feed` serves the chronological *context of discovery* (dispatches, project cards, atomic `concept` Wiki notes, and embargo-cleared `daily-log` entries).
- **Unboxed `Notes` Flow & Shared Whitespace Tokens:** On `/seminars/index.html`, sequence groups render cleanly as borderless Tufte blocks separated by subtle horizontal hairlines (zero outer card rectangles and zero nested ochre vertical bars). Track titles stay in calm Warm Espresso Ink (`#26231F`) while the thin left bar and monospace topic code carry the track's mineral hue. Shared spacing tokens (`--measure-page`, `--measure-prose`, `--space-track-y`, `--space-card-pad-y`, `--space-card-gap`, `--space-row-y`, `--space-section-y`, `--leading-body`, `--accent-bar-width`, `--accent-chroma`) govern sitewide rhythm and can be tuned live on localhost via `?tune=1` (`local_tuner.js`, completely inactive on public hosts).
- **Warm Vellum Media & Canvases:** Static PNG plots, SVGs, video posters, and interactive HTML5 `<canvas>` islands standardize on `#F4EFE3` Refined Warm Vellum with `"Bitstream Charter", "Charis SIL", Georgia, serif` typography.
- **Full-Width Zoomable Figures & Directional Navigation:** Technical diagrams support tap-to-zoom lightbox inspection (`lightbox.js`), displaying Figure IDs automatically; child pages provide top `← Back` and bottom `← Previous / Next →` controls for standalone iPhone/iPad PWA ergonomics (`PWA_AND_PERSONAL_HUB_SPEC.md`).
- **Editorial Constitution:** Content structure, Single Responsibility Principle (SRP), causal storytelling, and canonical sitewide notation ($\gamma_i^\mu$, $\eta_{\mathrm{mix}}$, static correlations) are governed by [`doc/EDITORIAL_PHILOSOPHY_AND_STYLE.md`](EDITORIAL_PHILOSOPHY_AND_STYLE.md).

---

## 3. Typography & Equation Layout (`Bitstream Charter`)

- **Primary Typeface:** **Bitstream Charter** (designed by Matthew Carter, 1987), loaded via **Charis SIL** (`font-family: "Bitstream Charter", "Charis SIL", "Charter", Georgia, serif`).
- **Heading Proportions:** Upright bold (`font-style: normal; font-weight: 700`), zero ALL CAPS, gentle `1.14x–1.20x` heading-to-body ratio, and `transform: scaleY(0.94–0.95)` vertical compactness.
- **No Horizontal-Scrolling Equations:** Zero equations appear on `Home`. On `Research` and `Notes`, multi-term display equations wrap cleanly inside `\begin{aligned} ... \end{aligned}` blocks (keeping individual lines compact) so full mathematical expressions stay legible without horizontal scrollbars across desktop and mobile viewports.
