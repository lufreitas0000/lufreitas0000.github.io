---
id: "bosonize-lean"
title: "bosonize-lean: A finite-lattice playground for bosonization"
subtitle: ""
date: "2026-11-13"
revised_at: "2026-12-07"
order: 70
visible: true
kind: "project"
evidence_status: "expository-synthesis"
external_url: "https://github.com/lufreitas0000/bosonize-lean"
tags:
  - "bosonization"
  - "lean4"
  - "operator-algebras"
  - "finite-lattice"
keywords:
  - "fermionic CAR"
  - "polynomial CCR"
  - "finite energy cutoff"
  - "formal verification"
  - "renormalization group"
  - "continuum limit"
  - "spinful models"
summary: "Understanding one-dimensional bosonization on a finite discrete lattice with a finite energy cutoff using Lean 4 machine-checked proofs: 54 lock-verified Core modules on main (44 frozen Version 1 modules plus 10 Mathlib4-pinned coupled-wire duality modules), 5 locked Chapter 21 staging stubs, and a companion LaTeX monograph."
---

In one spatial dimension, a remarkable dictionary called **bosonization** rewrites interacting electrons—fermions obeying the Pauli exclusion principle—as collective wave-like excitations that behave like bosons. Textbook derivations of bosonization are powerful and intuitive, yet they routinely manipulate infinite sums, normal-ordered products, and ultraviolet cutoffs formally, making it hard to see which algebraic identities are exact on a finite system and which emerge only in an infinite-volume continuum limit.

[**bosonize-lean**](https://github.com/lufreitas0000/bosonize-lean) is my theoretical playground for studying bosonization **first on a finite, discrete lattice with a finite energy cutoff**, using **Lean 4**—an interactive theorem prover in which a small software kernel checks every logical step against explicit axioms. Keeping the system finite forces every operator algebra, charge sector, and cutoff projection remainder out into the open before asking what survives when the lattice spacing shrinks to zero. In particular, the library strictly separates finite fermionic canonical anticommutation relation (CAR) algebras from uncompressed polynomial bosonic (CCR) carriers and formal power series; proving an identity at finite cutoff does not automatically establish continuum bosonization.

## Current scope and formalization status {#status}

To guard against silent drift in mathematical definitions, the repository locks verified theorem statements cryptographically once they pass review, pairing the Lean 4 codebase with a continuously compiled LaTeX monograph covering Chapters 1–21 and appendices:

- **Locked Version 1 and Coupled-Wire core (`main`):** The verified Lean 4 core on `main` holds **54 lock-verified Core modules**—**44 frozen V1 modules** (covering finite fermionic Fock/CAR foundations, charge sectors, Klein factors, and finite-cutoff current commutators) plus **10 Mathlib4-pinned $(2+1)\mathrm{D}$ coupled-wire duality (`CoupledWire`) modules** (`3,303` LOC, `214` public theorems, and `100` definitions)—alongside a quarantined concrete finite-size witness library (`BosonizeLab/`, `20` explicit finite-$N_y$ witnesses verifying non-vacuity). Every locked module compiles with zero `sorry` placeholders, zero warnings, and standard Lean axioms only.
- **Spinful models in staging (Chapter 21):** Five additional modules formalizing finite-CAR spin and charge currents, $\mathbb{Z}^4$ Klein 2-cocycles, counterexamples comparing energy-budget versus product cutoffs, spinful hyperbolic blocks, and finite-carrier analytic Schrieffer–Wolff remainder bounds are frozen in `stub_locks.v2.json` (bringing the lock manifest to `59` files total, accompanied by a `12/12` `concrete_bogoliubov_witness` source-coverage audit) and await final human Phase C review before Core promotion.
- **Explicit boundary of Version 1:** Distributional continuum spin–charge separation, Luttinger-parameter pinning, and continuum renormalization-group scaling dimensions lie strictly outside this finite-cutoff Version 1 scope. Any future Version 2 refactor onto my companion `finite-QMB` library (a separate Lean 4 repository formalizing finite-volume quantum many-body spin and fermion algebras following Hal Tasaki's textbook framework) is deferred until Version 1 audits close.

## Toward continuum and infinite-volume limits {#continuum-outlook}

The longer-term mathematical question is how to control the **continuum and infinite-volume limits** rigorously rather than heuristically. Community Lean 4 libraries such as [Mathlib](https://github.com/leanprover-community/mathlib4) (general mathematics), [Physlib](https://github.com/leanprover-community/physlib), and [physicslib4](https://github.com/physicslib/physicslib4) (physics formalizations) provide valuable building blocks, though none yet supplies a ready-made limit construction for this lattice bosonization system. I am following their progress alongside Tadeusz Bałaban's multiscale renormalization-group methods and the recent [OpenAI Yang–Mills Lean submission and its independent assessment](https://github.com/yang-mills-group/YM) as methodological references. Bringing multiscale limit constructions into this finite model is **future work**, not a result claimed here.

---

**Further reading:** [GitHub repository](https://github.com/lufreitas0000/bosonize-lean) · [Compiled monograph PDF (latest release)](https://github.com/lufreitas0000/bosonize-lean/releases/download/latest/bosonize-monograph.pdf) · [Why Research Repositories Need Epistemology, Not Just Linters](log-2026-11-05-abstract-gov.html).
