# Precomputed Kitaev solver data — unpublished validation contract

**Status:** engineering infrastructure only. No physical dataset or trajectory has been published.

## Research and publication boundary

The website uses a three-part, interconnected research workflow:
literature/hypotheses; laboratory numerical experiments; and self-contained
published notes. An exported laboratory run is not automatically a publishable
result. The public kitaev-mf hub remains correct without solver widgets.

The user has selected and reviewed (locked & signed off 2026-12-07 for Gate M3.4, `publication_status: "reviewed"`): ferromagnetic isotropic Kitaev honeycomb model ($K = -1.0$), componentwise $[111]$ field $\mathbf{h} = (h, h, h)$ in units of $|K| = 1$, 21-point primary grid $h \in [0.00, 1.00]$ (step $0.05$) partitioned into `qsl_ground_state` ($[0.00, 0.15]$), `transition_spinodal_excluded` ($0.20, 0.25$), and `polarized_ground_state` ($[0.30, 1.00]$), plus 5 interior held-out midpoints ($0.025, 0.075, 0.125, 0.425, 0.725$). Cohort: 50 paired seeds (`0..49`, $\delta = 0.15$ Gaussian perturbation around segment reference seed via `PairedCase`), $16\times 16$ BZ mesh, 5 solvers (`fp`, `picard`, `diis`, `broyden`, `jfnk`), stopping rule $\max(\|\Delta U\|_\infty, \|\Delta V\|_\infty) < 10^{-10}$ and $\|g\|_\infty < 10^{-10}$ within `max_map_evaluations = 200`, and 95% Wilson CIs. Approved held-out thresholds (`max_abs_err_energy_qsl = 1e-3`, `max_abs_err_magnetization_qsl = 5e-3`, `max_abs_err_energy_polarized = 1e-12`) are satisfied with offline Bloch reconstruction scope preserved.

## Dataset contract (proposed schema_version=1)

One versioned JSON file per fully declared experimental campaign:

- `publication_status`: `draft` or `reviewed`; the validator does not
  certify physical correctness. Only `reviewed` data are candidates
  for a public article and require a scientific-review reference.
- `provenance`: exact 40-character upstream solver `source_commit`,
  experimental `protocol_commit`, executable `reproduction_command`,
  `h_units`, initial-state distribution, residual definition and
  method-specific frozen `solver_configs`.
- `h_grid`: ascending grid within user-declared [0,1] field domain;
  `seeds`: a precommitted list of distinct integers.
- `runs`: exactly one run for every (field, seed, solver). For each:
  `initial_state_id` shared across methods at fixed (field, seed),
  `branch_id`, `segment_id`, `converged`, categorized
  `failure_reason` (if not converged), `map_evaluations`, *raw*
  unpadded `residual_history`. Future observables may carry named
  units and independent validation metadata.
- `scientific_review` for reviewed data: review reference, held-out
  interpolation-error report, and explicit Lu-approved thresholds.
  Validation checks *presence*, never infers approval from CI.

The validator `scripts/validate_kmf_solver_grid.py` enforces syntactic,
paired-design and provenance consistency. It cannot check whether a
claimed source commit actually generated the data, whether a raw history
was fabricated, or whether a mean-field solution is physically correct.
Scientific audit and independent reproduction remain necessary.

## Interpolation — candidate only

`test/support/kitaev_grid_interpolation.mjs` exports a pure
segment-filtered candidate linear interpolator. It requires explicit
`branch_id` and `segment_id`, prohibits extrapolation and
cross-segment evaluation, and reports source grid nodes. This is **not
loaded by the website**.

Before publishing an interpolation widget:
1. Lu supplies h units, grid, branch semantics, observable and initial ensemble.
2. Run the actual solver locally with paired, recorded seeds and identical
   residual/stopping rules and precommitted solver hyperparameters.
3. Compare held-out actual solver observations against interpolation;
   report maximum/quantiles of errors by physical branch and phase segment.
4. Lu chooses acceptance thresholds and reviews the results; never
   interpolate over unresolved transitions or between stationary branches.
5. Publish data with a static figure/table, compressed size and reproducibility
   manifest. Record raw and compressed bytes and test on the local preview.
6. Do not extrapolate or interpret a solver branch as a physically proven phase.

## Reviewed M3.4 Run Receipt (2026-12-07, `publication_status: "reviewed"`)

- **Upstream repository & commits:** `research/qsl/kitaev-mf`, branch `main` @ `fa8e3a8` (merging `feat/m34-wave4-paired-solver` commits `57b9c26` runner, `1c7f81b` scorecard/manifest, `fa8e3a8` `"reviewed"` sign-off).
- **Structural validator receipt:** `scripts/validate_kmf_solver_grid.py` passed (`exit 0`, 5,250 paired runs, `"reviewed"` mode with `scientific_review` & `Lu_approved_thresholds`) on `data/raw/m1_6/wave4_paired_solver_grid_v1.json` (SHA-256 `5307303c3826572a7de19493287d186ece3633faffdf63df74c068dd92b3dc5a`, `9,835,650` bytes, git-ignored Layer 2); Layer 1 summary saved in `data/processed/benchmarks/m1_6/wave4_paired_scorecard.dat`.
- **Observed paired convergence & actual map evaluations (`max_map_evaluations = 200`):**
  - `qsl_ground_state` ($N=200$): `broyden` `1.0000` `[0.9812, 1.0000]` (med `50.0`), `diis` `1.0000` `[0.9812, 1.0000]` (med `62.0`), `picard` `1.0000` `[0.9812, 1.0000]` (med `174.0`), `fp` `0.9950` `[0.9722, 0.9991]` (med `93.0`), `jfnk` `0.9850` `[0.9568, 0.9949]` (med `71.0`).
  - `transition_spinodal_excluded` ($N=100$): `broyden` `1.0000` `[0.9630, 1.0000]` (med `59.0`), `diis` `0.9700` `[0.9155, 0.9897]` (med `69.5`), `fp` `0.7600` `[0.6677, 0.8331]` (med `123.5`), `picard` `0.4700` `[0.3751, 0.5671]` (med `200.0`), `jfnk` `0.4700` `[0.3751, 0.5671]` (med `200.0`).
  - `polarized_ground_state` ($N=750$): `broyden` `0.9987` `[0.9925, 0.9998]` (med `35.0`), `diis` `0.9973` `[0.9903, 0.9993]` (med `31.0`), `fp` `0.9720` `[0.9576, 0.9816]` (med `65.0`), `picard` `0.6773` `[0.6430, 0.7098]` (med `155.0`), `jfnk` `0.0053` `[0.0021, 0.0136]` (med `200.0` due to inner GMRES eval budget saturation).
- **Held-out segment-filtered linear interpolation errors (`5` interior midpoints):** QSL segment max $|dE| = 8.594\times 10^{-4}$ (`h=0.125`), max $|dm| = 1.983\times 10^{-3}$; Polarized segment max $|dE| = 5.107\times 10^{-15}$, max $|dm| = 2.887\times 10^{-15}$ (`h=0.425`).

## Gate Status (`⭐ PI` Sign-Off Complete, 2026-12-07)

- Held-out interpolation thresholds approved and Wave 4 dataset promoted to `"reviewed"`.
- **KM-01** (`08b-kitaev-mf-exact-spectra-parity-and-resolvents.md`), **KM-03** (`09-kitaev-mf-solvable-limits.md`), and **KM-05** (`10-kitaev-mf-fixed-point-map.md`) published live.
- Bloch Hamiltonian reconstruction scope remains offline.

## Browser execution and dependency policy

No Pyodide, native solver, or new numerical framework runs in the browser.
Experimental data must be precomputed offline. The browser may eventually
interpolate a **validated** scalar table using the candidate algorithm;
full mean-field band recomputation awaits a distinct mathematical specification.

No synthetic numerical results in the contract's tests are physical claims.
Nothing in this infrastructure is linked from the published article.
