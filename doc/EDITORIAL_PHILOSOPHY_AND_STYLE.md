# Editorial Philosophy, Single-Responsibility Storytelling, and Canonical Notation (`EDITORIAL_PHILOSOPHY_AND_STYLE.md`)

**Status:** Owner-approved editorial constitution (December 6, 2026), distilled from the December 2026 interactive preview review (30 owner comments across Seminars & Courses, Feed posts, and draft notes) and [GitHub Issue #24](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/24) / [Issue #26](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26).

**Purpose:** Every agent and human author writing or refactoring pages in `site/content/` MUST follow this standard so the website reads as a **calm, physics-first personal research book and pocket wiki**—never as a software changelog, a Git repository mirror, or a collection of half-finished placeholders.

---

## 1. Five Core Editorial Pillars

### Pillar 1 — Physics First; Never Repository or Run-Number First
- **No repository prefixes in titles or prose:** Never prefix an article title with a Git repository name (e.g., use *"Majorana Mean-Field Theory for Kitaev Magnets"*, never *"kitaev-mf: Majorana mean-field theory"*). Do not scatter internal Git repository names, branch names, milestone codes, or commit hashes through scientific prose. Place public code links quietly in a closing **"Code & further reading"** footer.
- **No run-specific telemetry on catalogue cards or conceptual leads:** Strip sample counts, seed counts, and rendering rates (`115,200 exact trajectories`, `24 fps`, grid sizes) from index cards and narrative openings. Emphasize exact analytical results and universal physical/methodological insights in main text; move solver grids, tolerances, and run-specific statistics to compact captions or linked technical appendices.

### Pillar 2 — Single Responsibility Principle (SRP) and Causal Storytelling
- **One coherent physical question per note or module:** Every Feed post, Concept wiki entry, and Seminar module owns **one** clear responsibility. Do not mix conceptual physics exposition with heavy numerical solver benchmarks or quadrature demos on the same page; move extended numerics to dedicated numerical modules or linked technical appendices.
- **Cut throat-clearing filler:** Never open with generic textbook clichés (*"Every condensed-matter curriculum introduces..."*). Start directly with the live physical puzzle or question.
- **Causal implication, not lists of facts:** Connect statements with explicit *why / therefore* causal arrows. When citing an example (such as the line-defect operator $\mathcal{O}_g(x)$), explicitly derive *why* the microscopic constraint implies the physical consequence rather than stating both facts side by side.
- **Hilbert-space big picture before formalism:** Before writing decoupling equations, explain the state-space structure clearly—for instance, in Kitaev spin liquids, contrast the exact zero-field factorization (matter $\times$ static $\mathbb{Z}_2$ gauge tensor product) against integrability-breaking perturbations where gauge and plaquette operators fail to commute with $H$ and hybridize the sectors; write the variational quasi-free ket explicitly and show how Bogoliubov diagonalization acts on it.
- **Honest conjectures and deeper unifying roots:** Keep epistemic status explicit (proved theorem, exact numerics, controlled approximation, conjecture), and *include* clearly labeled motivating hypotheses, physical handwaving arguments, and deeper unifying conceptual connections (such as spin, topology, Möbius strips, twisted boundary conditions, and whether lattice fermions intrinsically require gauge fields) so open questions feel alive.

### Pillar 3 — One Canonical Notation and Vocabulary Across the Entire Site
Every Feed note, Concept wiki article, and Seminar module must adhere to one living notation standard:

| Concept | Canonical Sitewide Form | Avoid / Retire |
| :--- | :--- | :--- |
| **Site Majorana operators** | $\gamma_i^\mu$ ($\mu \in \{0, x, y, z\}$), $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$ | Legacy $c_i^\mu$ (mention only when explicitly translating Kitaev 2006 once) |
| **Spin / bond indices** | $\alpha, \beta \in \{x, y, z\}$ (or $a, b \in \{x, y, z\}$ in multi-index blocks) | Reusing $\alpha$ simultaneously for bond index and solver mixing |
| **Solver linear mixing parameter** | $\eta_{\mathrm{mix}} \in (0, 1]$ in prose/equations (note code API alias $\alpha$ once if needed) | Bare $\alpha$ colliding with bond index $\alpha \in \{x,y,z\}$ |
| **Two-point expectations** | **"Static correlations"** (introduce covariance matrix $\Omega$ explicitly as the matrix of static two-point correlations) | Unexplained "covariances" or ad-hoc superscripts like $\langle\cdots\rangle_{\mathrm{G}}$ |
| **Pure-Kitaev reduced map** | Column vector $\mathbf{x} = (\chi_b, \chi_0)^T$, $\mathbf{x}_{n+1} = \Phi_\beta(\mathbf{x}_n)$ | Implying $\Phi_\beta$ is a $2\times 2$ matrix (its Jacobian $J_\Phi$ is) |
| **Self-consistency & projectors** | State spectral projectors, correlation flow, and the fact that **a self-consistent fixed point is a critical point of the constrained energy functional** in general Hilbert-space / real-space form first; specialize to $\mathbf{k}$-space only when translation invariance is used | Restricting definitions prematurely to momentum space |
| **RG relevance / irrelevance** | State scaling dimension $\Delta$ and relevance/irrelevance in plain words | Unconventional ad-hoc symbols like $y_g$ |
| **YAML titles, summaries & prerequisites** | Plain English or properly delimited `$...$` LaTeX verified in rendered HTML | Bare ASCII math (`V_i`, `U_ij`, `I=(i,a)`, `Lhat^a - Rhat^a`, `Ohat`) that MathJax ignores |

### Pillar 4 — Ruthless Curation, Clear Titles, and Linked Prerequisites
- **Delete weak or obsolete stubs; do not hoard hidden drafts:** Remove outdated draft stubs from `site/content/` rather than hiding them with `visible: false`. Track unbuilt ideas (reading series, video scripts) strictly in `BACKLOG.md` or GitHub Issues.
- **General, immediate titles (5–9 words):** Card titles must immediately tell an outside reader *what* the article is about and *why* to read it. Keep technical machinery (RPA, LDOS, Gutzwiller projection, Borwein moments, topological sum rules) in the summary or body, not packed into a keyword-soup headline.
- **One multi-part course = one catalogue element:** On `/seminars/index.html`, render modules sharing a `sequence_group` as a **single unified course-collection card** with an embedded chapter/part list, rather than four separate top-level cards.
- **Prerequisites must be real links (or omitted):** Never write vague prose prerequisites (*"Standard spin-1/2 Majorana mean-field setup..."*). Either render clickable links to actual prerequisite Seminar modules or atomic Concept wiki notes, or omit the line when self-contained.
- **Complete dates everywhere:** Every Feed source file declares a complete ISO `YYYY-MM-DD` `date` (and `revised_at` when updated), enforced by E2E tests.

### Pillar 5 — Novelty-Only Embargo Discipline
- Reserve competitive embargo quarantine strictly for **genuine unpublished scientific novelties** (unreleased derivations, numerical phase diagrams, or manuscript claims prior to arXiv submission).
- Pedagogical and conceptual essays on established physics (for example, lattice framing vectors, spin-statistics, and gauge structure) do not require 90-day embargo quarantine and should be reviewed strictly for clarity, mathematical accuracy, and depth before promotion.

---

## 2. File-by-File Refactor Manifest (Baseline: `origin/main` @ `d39424e`)

Downstream agents executing the Feed and Seminars cleanup issues should apply this exact checklist:

### A. Feed Cleanup, Deletions, and Conceptual Refocus
| File(s) | Required Action |
| :--- | :--- |
| `site/content/feed/03-exact-kitaev-solution-and-majorana-torus.md`, `04-papers-worth-understanding-entry.md`, `05-video-lu-scientist-template.md`, `site/content/thesis_chapters/` | **Delete** outdated/low-value stubs and legacy `thesis-chapters.html` page (ideas moved cleanly to `BACKLOG.md`: `IDEA-004`, `IDEA-005`). Clean any dead test/DAG references accordingly. |
| `site/content/feed/02-microscopic-superexchange-and-polarization.md` | **Replace** verbose draft prose with a concise, factual, equation-verified extract anchored directly to published PhD thesis / *npj Quantum Materials* (2024) equations. |
| `site/content/feed/01-open-followups-kitaev.md` | **Deepen storytelling:** remove unconventional symbol `y_g` (state irrelevance in words); make the causal implication in Section 1 explicit; add clearly labeled motivating hypotheses and physical handwaving conjectures for BCFT endpoints, $T$-matrix scattering, and finite seam density. |
| `site/content/feed/06-kitaev-mf.md` | **Refocus & modernize:** strip `kitaev-mf:` prefix from title and repo chatter from prose; migrate all Majorana notation from $c_i^\mu$ to canonical $\gamma_i^\mu$ and retire superscript `G`; use "static correlations"; explain the Hilbert-space factorization (matter $\times$ static gauge) vs. hybridization under integrability-breaking terms, write the variational quasi-free ket explicitly, add a concise Bogoliubov diagonalization section, state the spectral projector and self-consistency correlation flow / energy-criticality generally (not only in $\mathbf{k}$-space), and relocate the numerical solver widgets/quadrature tables to a linked technical/course appendix. |
| `site/content/feed/07-kitaev-derivation-jl.md`, `08-bosonize-lean.md`, `log-*.md`, `30`–`38-concept-*.md` | **Audit for consistency:** strip repo-name prefixes from project titles (keeping URL slugs/redirects stable so external links never break), ensure zero repo-centric chatter in prose, verify canonical $\gamma_i^\mu$ / static-correlation / general-projector terminology across all Concept wiki articles, and confirm all diagrams render full-width where legible. |

### B. Seminars & Courses Catalogue UX & Content (All 4 Tracks Live on `d39424e`)
| Target | Required Action |
| :--- | :--- |
| `src/web_engine/infra/seminar_renderer.py` + `site/styles/custom.css` | Group `sequence_group` modules (e.g., *Majorana sc-MFT Foundations*, Parts 1–4) into **one unified course-collection card** on `/seminars/index.html`; add unmistakable card click/open affordances (hover border/elevation + explicit `Open module →` action cue); convert `prerequisites` into optional structured links to existing Seminar/Concept pages (omitting vague prose). |
| `site/data/seminars_tracks.yml` + all `site/content/seminars/*/*.md` frontmatter | Audit **every** track and module title, summary, and prerequisite: replace dense keyword lists with general, immediate physics-first titles; rewrite the *Pure-Kitaev Fixed-Point Dynamics* summary to be physical and universal (removing `115,200` and `24 fps`); fix all uncompiled ASCII math (`V_i`, `U_ij`, `I=(i,a)`, `A(Omega, lambda)`, `Lhat^a - Rhat^a`) into plain prose or verified `$...$` LaTeX; improve titles/descriptions across *Pure Kitaev Layer*, *Kitaev QSL + Superconductor*, and Non-Integrable Modules 06–09. |
| `site/content/seminars/microscopic-derivations/` | Spin-$3/2$ is now live (`03-spin-three-halves-quartets-and-materials.md`); add a new planned/staged module (`04-microscopic-qsl-sc-kondo-coupling.md`) deriving the **microscopic origin of the interlayer Kondo coupling between a Kitaev spin liquid and a superconductor**, and update `seminars_tracks.yml` accordingly. |

---

## 3. Verification Standard for Editorial Changes

Every PR implementing editorial changes must verify:
1. `make verify` passes cleanly (all Python unit/integration/E2E tests + all Node.js tests).
2. Zero uncompiled raw TeX / ASCII math identifiers (`V_i`, `U_ij`, `Lhat`, `Ohat`, `y_g`) in rendered `/seminars/index.html`, `/notes/index.html`, or card summaries.
3. Zero legacy $c_i^\mu$ Majorana notation leaks in updated Kitaev notes (outside explicit Kitaev-2006 translation notes).
4. Zero private tokens, absolute workstation paths, or embargoed content in public `build/_site/` outputs.
