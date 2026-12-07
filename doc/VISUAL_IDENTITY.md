# Lu Freitas Personal Research Website — Visual Identity & Content Architecture (`VISUAL_IDENTITY.md`)

Date: 11 November 2026. Approved visual identity and content grounding specification (v3).

---

## 1. Core Message & Structural Principles

The website serves as a personal research home, living open CV, and scientific notebook for **Lu Freitas** (PhD in Physics, UFRN, 2024). Its architecture follows four guiding decisions:

1. **`Home` as a Single-Screen (`100vh`) Entrance / README Page (Zero Equations, Zero Scroll):**
   - Fits on a single standard desktop screen without scrolling.
   - Introduces Lu's scientific approach—connecting concrete lattice models to emergent low-energy descriptions and mathematical principles that constrain which phases, excitations, and responses nature can support, while viewing science as social knowledge—followed by a three-line directory (`Research`, `Notes`, `About`) and a clean, text-free, caption-free native vector honeycomb illustration in the right margin.
2. **Hyperlink & Visual Restraint (Distraction-Free Prose):**
   - Prose paragraphs across `Home`, `Research`, `Notes`, and `About` contain **zero mid-sentence hyperlinks**, eliminating visual clutter and supporting reading retention.
   - Hyperlinks appear only where structurally expected: the top navigation bar, the single contact/profile colophon strip, the single metadata line (`Journal · DOI · arXiv`) beneath each paper title, and the reference list or subpage links.
3. **Native Vector `.svg` Graphics & Epistemic Separation of Figures:**
   - All TikZ and arXiv figures are converted from vector PDFs to **native `.svg` vector graphics** via `pdftocairo -svg`.
   - On `Home` and `Research`, textual labels (`BT ... ET` blocks) and coordinate axes are stripped from the figures and **no captions are shown**, so the figures act purely as clean geometric visual identity alongside the prose.
   - On `Notes`, dedicated **PhD Thesis & MSc Dissertation Expository Chapter Notes** preserve and update the **labeled native `.svg` vector TikZ figures** alongside multi-line equations (`\begin{aligned} ... \end{aligned}`) that never require horizontal scrolling.
4. **Epistemic Grounding Across Pages (Aligned with Research Statement V10):**
   - `Research` gives primary prominence to the doctoral core (**Electric polarization near vortices in the extended Kitaev model**, *npj Quantum Mater.* 2024), followed by the diagnostic spectroscopic contrast (**STS of Majorana zero modes**, *PRB* 2023 vs. **Magnetic quantum impurities in 2D magnets**, *PRB* 2024), the operator-content obstruction along **Line defects in Kitaev spin liquids** (*PRB* 2022), and **Thermodynamic reversibility** (*RBEF* 2019).
   - `Notes` holds unpublished follow-up questions, incomplete calculations, modular thesis chapters, and the *Papers worth understanding* reading series.
   - `About` discusses broader intellectual horizons (joining formal AQFT / von Neumann algebras to QIQM, Lean 4 formalization, and social and feminist epistemology including Helen E. Longino's *Science as Social Knowledge* and William P. Thurston's *On proof and progress in mathematics*) in natural biographical prose.

---

## 2. Color Palette Specification

| Token | Value | Role & Origin |
| :--- | :--- | :--- |
| `--bg-paper` | `#F4EFE3` | **Refined Warm Vellum** (matches `PWA_AND_PERSONAL_HUB_SPEC.md` §1; lowers OLED glare vs `#FAF6EE` / `#FFFFFF`) |
| `--bg-subtle` | `#ECE4D3` | **Soft Archival Tint** (card hover wash, multi-line equation blocks, mobile bottom bar & PWA drawer) |
| `--ink-primary` | `#26231F` | **Warm Espresso Ink** (`> 13:1` AAA contrast on `#F4EFE3`; avoids harsh `#000000` black) |
| `--ink-secondary` | `#433E38` | **Secondary Prose Ink** (`> 8.5:1` AAA contrast on `#F4EFE3` for subtitles & captions) |
| `--ink-muted` / `--ink-quiet` | `#5C554C` | **Muted Archival Slate** (`> 6.0:1` AA+ contrast on `#F4EFE3` for card dates, metadata & labels) |
| `--rule-stone` | `#CFC4AE` | **Warm Stone Hairline** (`1px` horizontal section dividers and colophon rules) |
| `--rule-soft` | `#DFD6C3` | **Subtle Card Hairline** (soft card and table dividers) |
| `--bond-x-red` | `#E41A1C` | **Kitaev $x$-bond Scarlet Red** (`\bm{\delta}_x` down-left honeycomb bonds in thesis TikZ figures) |
| `--bond-y-green` | `#4DAF4A` / `#3B8E38` | **Kitaev $y$-bond Leaf Green** (`\bm{\delta}_y` down-right honeycomb bonds in thesis TikZ figures) |
| `--bond-z-blue` | `#005A8D` | **Kitaev $z$-bond Cobalt Blue & Link Color** (`> 6.3:1` AA+ contrast on `#F4EFE3`; vertical bonds & links) |
| `--normal-slate` | `#374151` | **Neutral Dark Slate** (replaces magenta for normal vectors $\mathbf{N}_x, \mathbf{N}_y, \mathbf{N}_z$) |
| `--accent-pink` | `#FFCCD7` | **Soft Light Pink** ($\mathbb{Z}_2$ vortex plaquette fill $W_p = -1$ and `Open question` margin pills) |
| `--accent-blue` | `rgba(91, 206, 250, 0.34)` / `#8FDDF9` | **Softened Translucent Light Blue** (less opaque than raw `#5BCEFA`, harmonizing with `#FFCCD7` for flipped-bond strings, equation left borders, and margin pills) |
| `--pdf-navy` | `#1A365D` | **Deep Ink Navy** (harmonized with compiled LaTeX PDF headers; used strictly for thin `3px` left accent rules and `Seminars & Courses` track borders/hairline pills) |
| `--pdf-teal` | `#1B6B5A` | **QSL Emerald Teal** (harmonized with LaTeX QSL diagrams; `Self-contained module` pill & positive theorem accents) |
| `--pdf-ochre` | `#9A5A00` | **Burnt Ochre** (harmonized with constructive lecture-note PDFs; `Sequence k of N` pill & collapsible proof toggles) |
| `--pdf-crimson` | `#A81C3E` | **Crimson** (harmonized with PDF warning/trap accents; obstruction callouts and staged-draft badges) |

### 2.1 Primary Navigation & Epistemic Separation (v4 — December 2026)

Top-level navigation exposes **five** tabs: `Home`, `Research`, `Seminars & Courses`, `About Me`, and `Feed`. `Research` and `Seminars & Courses` serve the evergreen *context of justification* (curated public storytelling grouped by underlying physics, zero beige boxes, zero ALL CAPS), while `Feed` serves the chronological *context of discovery* (short dispatches, project cards, and embargo-cleared research logs).

### 2.2 Editorial & Media Surface Harmonization

- **Unified Lead Strip Grammar:** Both `Seminars & Courses` (`.seminar-lead-strip`) and `Feed` posts (`.feed-lead-strip`) share a hairline badge strip, thin `3px` semantic left rule (`navy` / `teal` / `ochre` / `crimson`), collapsible prerequisites & conventions drawer, optional 2-column anchored TOC, and unified footer back-link—with zero inline hex styles in HTML templates.
- **Tufte Fullwidth, Side Figures & Sidenotes:** Long essays support interleaved `.tufte-fullwidth-figure` blocks and desktop right-margin `.tufte-side-figure` / `.tufte-sidenote` blocks without beige fills.
- **Warm Parchment Media & Canvases:** Static PNG plots, video posters, and interactive HTML5 `<canvas>` islands render on `#FAF6EE` Warm Parchment with `"Bitstream Charter", "Charis SIL", Georgia, serif` typography and `--pdf-*` / `--bond-*` color accents.

### 2.3 Refined Warm Parchment, No Dark Mode, and iPhone/iPad PWA Target (v5 Roadmap — December 2026)

- **Single Refined Warm-Parchment Palette (No Dark Mode):** Per owner direction (December 6, 2026), the website will **not** introduce a dark mode. Instead, the upcoming visual pass specified in [`doc/PWA_AND_PERSONAL_HUB_SPEC.md`](PWA_AND_PERSONAL_HUB_SPEC.md) refines the single warm-parchment palette (`#F4EFE3` archival vellum synced with iOS `theme-color`, `#ECE4D3` subtle wash, `#26231F` ink, `#5C554C` WCAG AA+ metadata, `#005A8D` links) to reduce OLED glare in dim light while preserving Kitaev RGB and LaTeX PDF harmony.
- **Full-Width Zoomable Figures & Directional Navigation:** Diagrams default to full reading-column width with tap-to-zoom lightbox inspection on touch screens; redundant `Home / Feed` breadcrumbs give way to top `← Back` and bottom `← Previous / Next →` controls for standalone iPhone/iPad PWA ergonomics.
- **Editorial Constitution:** Content structure, Single Responsibility Principle (SRP), causal storytelling, and canonical sitewide notation ($\gamma_i^\mu$, static correlations) are governed by [`doc/EDITORIAL_PHILOSOPHY_AND_STYLE.md`](EDITORIAL_PHILOSOPHY_AND_STYLE.md).

---

## 3. Typography & Equation Layout (`Bitstream Charter`)

- **Primary Typeface:** **Bitstream Charter** (designed by Matthew Carter, 1987), loaded via **Charis SIL** (`font-family: "Bitstream Charter", "Charis SIL", "Charter", Georgia, serif`).
- **Heading Proportions:** Upright bold (`font-style: normal; font-weight: 700`), zero ALL CAPS, gentle `1.14x–1.20x` heading-to-body ratio, and `transform: scaleY(0.94–0.95)` vertical compactness.
- **No Horizontal-Scrolling Equations:** Zero equations appear on `Home`. On `Research` and `Notes`, equations use multi-line `\begin{aligned} ... \end{aligned}` blocks so the full mathematical expression is visible at once without horizontal scrollbars.
