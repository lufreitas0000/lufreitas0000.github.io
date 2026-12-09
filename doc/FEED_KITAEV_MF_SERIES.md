# kitaev-mf: Feed series

The published page [kitaev-mf: Majorana mean-field theory](../site/content/feed/06-kitaev-mf.md) is the standalone hub. This is an editorial backlog, not a set of published URLs.

## Editorial contract

- Every note is readable independently: define the physical problem, conventions, mathematical objects, approximations, and what is established.
- Prefer a small number of informative headings; suppress repeated subtitles, tag badges, and introduction-by-enumeration.
- Use $...$ and $$...$$ for Markdown math. Explain nontrivial symbols at first use.
- Each new file must remain `visible: false` until its sources, equations, internal links and scientific claims have been reviewed and its public build has passed `make verify`.
- Add live hyperlinks in the hub only after a new note's actual route exists. Never ship a link to a future placeholder.
- Cite relevant original literature and point readers to the actual source files, but do not make the note dependent on opening the external PDF.

## Queue (one note at a time)

| ID | Working title | Primary source files | Scientific gate |
| --- | --- | --- | --- |
| KM-01 | Exact Kitaev spectra, physical parity, and perturbative resolvents | `doc/rnd/exact-perturbation-theory/notes/01_flux_sectors_and_spectrum.md`, `03_low_energy_projector_and_feshbach.md`, `04_numerical_validation.md`, `05_finite_torus_conventions.md` | **LIVE (`visible: true`)** at `site/content/feed/08b-kitaev-mf-exact-spectra-parity-and-resolvents.md`; finite-torus Wilson loops, physical parity projection, and Feshbach–Schur resolvent bounds settled |
| KM-02 | Dirac matter, field-induced masses, and vortex excitations | `doc/labbook/chapters/ch_m1_6_solvers_and_basins.tex`, `ch_m1_10_vortices_real_lattice.tex` | Separate perturbative order, fitted coefficients and finite-size effects |
| KM-03 | Anisotropic chains, dimers, and polarized limits | `doc/labbook/chapters/ch_m1_4_5_invariants_dualities.tex`, `test/unit/test_solvable_limits.py`, `test/integration/test_dualities_and_asymptotics.py` | **LIVE (`visible: true`)** at `site/content/feed/09-kitaev-mf-solvable-limits.md`; explicitly separates exact limits/dualities from asymptotic high-field polarization |
| KM-04 | When a converged Majorana mean field can be trusted | `doc/labbook/chapters/ch_m1_4_5_invariants_dualities.tex`, `ch_m1_11_hypothesis_contracts.tex`, `data/processed/benchmarks/` | Distinguish convergence, kinematic admissibility, physical accuracy and true error bounds |
| KM-05 | Fixed-point iteration and the map `Phi` | `doc/labbook/chapters/ch_m1_3_spectral_projector_diis.tex`, `ch_m1_6_solvers_and_basins.tex`, `src/kitaev_mf/services/hamiltonian.py`, `correlators.py`, `solver.py` | **LIVE (`visible: true`)** at `site/content/feed/10-kitaev-mf-fixed-point-map.md`; pure mathematical anatomy of $\Phi$ separating Banach contraction, Ostrowski stability, $\rho = 1$ indeterminacy, gapless discontinuities, and damped-Picard stability regions |
| KM-06 | DIIS, Anderson, Broyden, and Newton–Krylov methods | `doc/labbook/chapters/ch_m1_6_solvers_and_basins.tex`, `data/processed/benchmarks/m1_6/wave4_paired_scorecard.dat` | **LIVE (`visible: true`)** at `site/content/feed/10b-kitaev-mf-solver-acceleration-and-wave4.md`; compares all 5 solvers across `5,250` reviewed paired runs (`max_map_evaluations = 200`) and held-out interpolation checks via `meta/visual-studio/scenes/wave4_solvers` |
| KM-07 | Matrix-sign purification and large real-space lattices | `doc/labbook/chapters/ch_m1_9_real_space_and_purification.tex`, `src/kitaev_mf/services/purification.py` | Verify finite-size spectra and zero-mode safeguards |
| KM-08 | Spin correlations, gauge quenches, and tunneling spectroscopy | `doc/rnd/phase_3_dynamical_spin_correlations/blueprint.md`, `doc/MILESTONE_ROADMAP.md` | Separate reproducible exact results from the unimplemented dynamical program |

## Labbook extraction and auditing

The public hub adapts the following material from the source LaTeX:

- Ch. M1.1b: Wick factorization as a property of quasifree states, not an operator identity.
- Ch. M1.2: bond and site Majorana covariances and constrained quadratic Hamiltonians.
- Ch. M1.3: negative-energy projectors, the exact `K-006` Brillouin integral and the DIIS residual.
- Ch. M1.4.5: semidefinite and kinematic checks and solvable 1D/dimer reductions.
- Ch. M1.6: the nonlinear fixed-point problem, Picard damping, quasi-Newton methods, critical basins and spinodal caution.
- Ch. M1.9: real-space matrix-sign purification.
- Ch. M1.10: vortex pairs and finite-size Majorana modes.

## Source Discrepancy Reconciliation Audit (`WEB-04`, 26 November 2026)

Audited read-only against `research/qsl/kitaev-mf` (`HEAD` `2971ad2`). Each of the four logged editorial risks has now been traced to exact source lines and assigned a binding website editorial contract; upstream LaTeX/script repairs remain inside `kitaev-mf` rather than being altered from this website repository.

1. **Picard convergence phrasing ("if and only if" vs. Banach contraction / Ostrowski stability):**
   - **Primary source finding:** `kitaev-mf/doc/labbook/chapters/ch_m1_6_solvers_and_basins.tex:67` still writes that plain fixed-point iteration *"converges locally if and only if $\Phi$ is contractive in a neighborhood of $x^*$, which requires $\rho(\nabla\Phi(x^*)) < 1$. When $\rho(\nabla\Phi) \ge 1$, the iteration diverges geometrically."*
   - **Mathematical resolution:** For a $C^1$ map $\Phi$, $\rho(\nabla\Phi(x^*)) < 1$ implies local contractivity in an adapted norm and is **sufficient** for local linear convergence (Ostrowski's theorem), while $\rho(\nabla\Phi(x^*)) > 1$ implies linear instability. It is **not** necessary at the non-hyperbolic boundary $\rho(\nabla\Phi(x^*)) = 1$, where nonlinear terms can still yield sublinear convergence (e.g., $x_{k+1} = x_k - x_k^3$ has $\Phi'(0) = 1$ yet converges locally to $0$), nor does $\rho = 1$ force geometric divergence. Moreover, contractivity in a fixed Euclidean norm ($\|\nabla\Phi(x^*)\|_2 < 1$) is strictly stronger than $\rho(\nabla\Phi(x^*)) < 1$.
   - **Binding website rule (`RECONCILED`):** `06-kitaev-mf.md` already uses only the defensible local-linear stability statement. Upcoming KM-05 and KM-06 must state sufficiency ($\rho < 1$), instability ($\rho > 1$), and non-hyperbolic indeterminacy ($\rho = 1$, relevant near spinodal points where $\mu_k \to 1^-$), and must never import the `"if and only if"` phrasing.

2. **Solver convergence figure caption vs. `solver_convergence.dat`:**
   - **Primary source finding:** `kitaev-mf/doc/labbook/figures/fig_f2_solver_convergence.tex:9-10,29` plots iterations `1..25` (`ymin=1e-5`) of `data/processed/benchmarks/solver_convergence.dat` (generated at commit `37595ea` by `scripts/generate_benchmarks.py:182-250` on a $12\times 12$ BZ mesh with `max_iterations=30`, `tol_correlator=1e-12`, and an asymmetric random perturbation `0.05 * rng(42)` on `U`) with a caption claiming DIIS *"eliminates oscillatory stall and restores linear geometric contraction down to machine precision."*
   - **Data reality verified in `solver_convergence.dat`:** At $h = 0$ (where the $12\times 12$ mesh directly samples the gapless Dirac points $K, K'$), `res_picard` (`diis_history_depth=1`) decreases monotonically to $1.26 \times 10^{-3}$ at iter 25 ($7.56 \times 10^{-4}$ at iter 30), whereas `res_diis3` drops to $4.37 \times 10^{-4}$ (iter 12) then spikes and oscillates in $[1.4 \times 10^{-2}, 2.8 \times 10^{-2}]$, and `res_diis6` drops to $1.53 \times 10^{-4}$ (iter 14) then spikes up to $9.08 \times 10^{-2}$ (iter 26) and ends at $3.38 \times 10^{-3}$ (iter 30). Even under the gapped field $\mathbf{h}=(0.1,0.1,0.1)$, `res_field` reaches $4.76 \times 10^{-5}$ at iter 25 and $3.79 \times 10^{-6}$ at iter 30—six orders of magnitude short of `1e-12` / machine precision.
   - **Binding website rule (`RECONCILED`):** Never reproduce `fig_f2_solver_convergence.tex`'s caption as a validated claim. In KM-06, cite `solver_convergence.dat` (if at all) only as a dated exploratory $12\times 12$ counterexample showing gapless zero-mode DIIS oscillation at $h=0$; any published solver convergence plot awaits owner-approved Wave 4 runs with raw unpadded histories (`m1_6_t11_wave4_paired_solver_protocol_draft.md`).

3. **30 vs. 40 trials in the statistical solver scorecard:**
   - **Primary source finding:** In `kitaev-mf/scripts/m1_6/statistical_solver_benchmark.py`, the actual loop variable at `line 55` is `n_trials = 30`, whereas the module docstring (`line 3`) and hardcoded `.dat` header string (`line 170`) erroneously print `N_trials = 40` (copied verbatim to `data/processed/benchmarks/m1_6/statistical_solver_scorecard.dat:1`).
   - **Independent arithmetic verification:** Every tabulated fraction and 95% Wilson CI ($z=1.95996$) in `statistical_solver_scorecard.dat` matches $N_{\mathrm{trials}} = 30$ identically (e.g., $30/30 \Rightarrow w^- = 0.886$ vs. $0.912$ for $40/40$; $29/30 = 0.967$, $[0.833, 0.994]$; $25/30 = 0.833$, $[0.664, 0.927]$; $26/30 = 0.867$, $[0.703, 0.947]$; $14/30 = 0.467$, $[0.302, 0.639]$; $1/30 = 0.033$, $[0.006, 0.167]$; $0/30 = 0.000$, $[0.000, 0.114]$), agreeing with `m1_6_t10_statistical_benchmark_evaluation.md`, `ch_m1_6_solvers_and_basins.tex` Table `tab:m1_6_solver_scorecard`, and `m1_6_t11_wave4_paired_solver_protocol_draft.md` §1. As further documented in `m1_6_t11` §1, the legacy run is also confounded by an unpaired single RNG stream across methods, a synthetic failure cost of `60` appended to `k_eval_list` despite Picard's `max_iterations=120` and JFNK's inner GMRES map evaluations, `0.00` printed for undefined conditional time/FLOPs at zero successes, grid-max `R90` instead of a logistic fit, identical DIIS loops in `ArmA`/`ArmB`, and `jfnk` `P_same < 1` at $\delta \in \{0.20, 0.50\}$.
   - **Binding website rule (`RECONCILED`):** Record the true legacy sample count as $N_{\mathrm{trials}} = 30$ (not 40), and gate all public solver-ranking tables behind a freshly executed, owner-approved paired Wave 4 cohort.

4. **Spin–Majorana bilinear, local parity, covariance, and Bloch normalization conventions:**
   - **Primary source findings:** Four distinct convention differences (plus two internal labbook sign typos) were identified across `kitaev-mf`:
     1. *Canonical `kitaev-mf` production convention* (`src/kitaev_mf/domain/constants.py`, `observables.py`, `correlators.py`, `doc/rnd/phase_1/m1_1_t0..t3`, `ch_m1_1_foundations_algebra.tex:69,365`, `ch_m1_4_5_invariants_dualities.tex:38`, `m1_4_5_t2:40,43`): tuple $(c_i^0, c_i^1, c_i^2, c_i^3)$ with $\{c_i^\mu, c_j^\nu\}=2\delta_{ij}\delta^{\mu\nu}$, $\sigma_i^\gamma = +i c_i^0 c_i^\gamma = \frac{i}{2}c_i^T N^\gamma c_i$, local parity $\mathcal{D}_i = +c_i^0 c_i^1 c_i^2 c_i^3 = +1$ on $\mathcal{F}_+$ ($\sigma_i^x\sigma_i^y\sigma_i^z = +i\mathcal{D}_i$), ferromagnetic exchange $H_K = \sum_{\langle ij\rangle_\gamma} K_\gamma \sigma_i^\gamma \sigma_j^\gamma$ ($K_\gamma < 0$), and Gaussian covariances $U_b^{\mu\nu} = +i\langle c_i^\mu c_j^\nu\rangle_{\mathrm{G}}$, $V_s^{\mu\nu} = +i\langle c_s^\mu c_s^\nu\rangle_{\mathrm{G}}$ ($\mu\neq\nu$, so $\langle\sigma_s^\gamma\rangle_{\mathrm{G}} = +V_s^{0\gamma}$ and $U_b^{00} = -\bar U$ at $K<0, u_b=+1$).
     2. *Kitaev (2006) / exact-perturbation-theory track* (`doc/rnd/exact-perturbation-theory/notes/00_model_and_conventions.md:24-25`, `02_normalization_and_bloch_conventions.md:9-21`): tuple $(b_i^x, b_i^y, b_i^z, c_i)$ with $\sigma_i^\alpha = +i b_i^\alpha c_i$, $D_i^{\mathrm{Kitaev}} = b_i^x b_i^y b_i^z c_i = +1$, and $H_K^{\mathrm{R}} = -K_{\mathrm{R}}\sum\sigma_i^\gamma\sigma_j^\gamma$ ($K_{\mathrm{R}} = -K_{\mathrm{P}} > 0$). Because moving $c_i$ past three anticommuting $b_i^\alpha$ flips sign, the exact isomorphism preserving both $\sigma_i^\gamma$ and $D_i$ is the odd-parity map $(c_i^0, c_i^1, c_i^2, c_i^3) = (-c_i, b_i^x, b_i^y, b_i^z)$ (`ch_m1_1:72,369`; `ch_m1_6:293`).
     3. *Internal labbook typos caught in audit:* `ch_m1_1_foundations_algebra.tex:435` writes $\sigma_i^\alpha = -\ii c_i^0 c_i^\alpha$ (contradicting Eq. `eq:m1_1_pauli_def` 70 lines above; innocuous in the quartic bond product but sign-flipping in Zeeman terms), and `ch_m1_2_bloch_and_folding.tex:24,34` defines $U_b^{\mu\nu} = -\ii\langle c_i^\mu c_j^\nu\rangle_{\mathrm{G}}$ and $V_s^{\mu\nu} = -\ii\langle c_s^\mu c_s^\nu\rangle_{\mathrm{G}}$ (contradicting `correlators.py`, `observables.py`, `ch_m1_4_5:38`, and the ferromagnetic sign $U_b^{00} = -\bar U$). The published hub `06-kitaev-mf.md` had inherited the `-i` sign from `ch_m1_2` while quoting $U_b^{00} = -\bar U$ below it; `06-kitaev-mf.md` is now aligned with the verified `+i` production convention.
     4. *Bloch vs. Bogoliubov factor of 4:* The code's Bloch matrix $\mathcal{H}(\mathbf{k}) = \frac{i}{4}\mathcal{M}(\mathbf{k})$ has eigenvalues $\mathcal{E}_n(\mathbf{k}) = \frac{1}{4}\varepsilon_n(\mathbf{k})$ relative to canonical fermionic quasiparticle energies (`02_normalization_and_bloch_conventions.md:247`; `ch_m1_6:283`).
   - **Binding website rule (`RECONCILED`):** Every series note (starting with KM-03) must declare the canonical `kitaev-mf` production convention above explicitly at first use, state the odd-parity map to Kitaev (2006) whenever comparing with exact perturbation theory, and keep the factor-of-4 distinction between $\mathcal{E}_n(\mathbf{k})$ and canonical excitation energies $\varepsilon_n(\mathbf{k})$ explicit.

These reconciliations govern all website drafts and do not silently modify upstream `kitaev-mf` labbook files or promote exploratory artifacts into published theorems.

## Progressive Foundations Extension (Parts 5–7, `visible: false`)

Continuing seamlessly after the four-part zero-temperature theoretical review (`11-scmft-part1-so4-spin-representations.md` through `14-scmft-part4-solvers-and-certificates.md`, `order: 91..94`, all `visible: false`), Parts 5–7 document the projection gate, multi-cell phase diagnostics, and exact weak-field Brillouin integrals in `conventions-v3.0` (canonical spin-$1/2$ bridged explicitly to internal Pauli units):

| Order | File & ID | Bespoke SVG Figure | Scope & Scientific Gate (`visible: false`) |
| :---: | --- | --- | --- |
| `95` | `site/content/feed/15-kmf-foundations-part5-projection-and-ghosts.md` (`kmf-foundations-part5-projection-and-ghosts`) | `site/assets/img/gallery/feed/kmf-projection-leakage-and-ghosts.svg` | Exact local parity leakage identity ($\ell_j = \frac{1}{2} - 2\|\mathbf{m}_j\|^2 + 2\|\mathbf{q}_j\|^2$), $50\%$ QSL ceiling, triple-oracle exact weight equivalence (Fock/Pfaffian/Thouless), FM dimer & 6-site Kekulé-O $w = 0$ ghosts, and positive-weight $N = 8$ PAV ordering reversal |
| `96` | `site/content/feed/16-kmf-foundations-part6-symmetry-rpa-and-multicell.md` (`kmf-foundations-part6-symmetry-rpa-and-multicell`) | `site/assets/img/gallery/feed/kmf-klein-rpa-and-multicell-phases.svg` | Exact 4-sublattice Klein duality ($\le 6.7\times 10^{-16}$ across 40 angles; $\mathbf{O}_Z$ twist vs. $2\times 2$), $-\mathbb{J} \succ 0$ vs. $\det\mathbb{J} < 0$, static RPA $\chi_{\mathrm{MF}}(\mathbf{q})$ supercell selection and first-order preemptions, and $\alpha$-$\mathrm{RuCl}_3$ ray & directional-field projection reversals |
| `97` | `site/content/feed/17-kmf-foundations-part7-weak-field-gap-and-limits.md` (`kmf-foundations-part7-weak-field-gap-and-limits`) | `site/assets/img/gallery/feed/kmf-weak-field-cubic-gap-paradox.svg` | Exact 15-digit closed-form weak-field Brillouin integrals ($W_3(1)$, $\chi_{\mathrm{MF}}^{\mathrm{Pauli}}$, $\|\boldsymbol{\lambda}^*\|_2/h \neq \sqrt{5}$, $c_{\mathrm{MF}}^{\mathrm{cont}} = 10.6418$), factor-of-4 Bloch vs. canonical Bogoliubov bridge, and the $>100\times$ weak-field paradox bridging to the spectral-geometry series |

Every post in Parts 1–7 remains strictly `visible: false` pending owner review and promotion; zero links from `06-kitaev-mf.md` or any published public page point to these drafts.

## Interactive publishing pilot (14 November 2026)

**Published within the main `kitaev-mf` note:**
- Dimensionless $r=|f|$ at $J_x=J_y=J$, sweeping $0\le J_z/J\le2$; the $J_z=0$ nodal line and $J_z=2J$ merger are identified, with an isotropic static SVG fallback.
- Deterministic midpoint quadrature for the exact-limit $\bar U$ integral, a static table and downloadable CSV.
- Two-dimensional linear fixed-point Jacobian toy showing damping as $\lambda\mapsto1-\alpha+\alpha\lambda$; explicitly *not* a Kitaev solver result.
- Optional claim ledger and immutable source links. All mathematical UI elements are optional to understand the article.

**Implemented but not published:**
- [Paired solver data schema and validator](KITAEV_MF_SOLVER_DATA_CONTRACT.md).
- Independent, branch/segment-aware interpolation candidate in `test/support/`.
- [Local isolated WSL worktree preview](WEBSITE_PREVIEW_WORKTREE.md).

**Blocked by human-owned scientific decisions:** field units and sampling;
initial-state ensemble/seed list; solver fairness and residual contracts;
branches/transition exclusions; benchmark observables; exact-reference
orders; held-out interpolation tolerances. No trajectories or physical
phase-diagram curves should go public before those decisions and
reproduction evidence exist.

The broader fixed-point lab remains a distinct prospective series:
methods and maps should be independent; the Kitaev mean-field map
will be one scientifically audited case study.
