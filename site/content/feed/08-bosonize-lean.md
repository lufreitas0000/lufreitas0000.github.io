---
id: "bosonize-lean"
title: "bosonize-lean: A finite-lattice playground for bosonization"
subtitle: ""
date: "2026-11"
revised_at: "2026-11"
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
summary: "Standalone Version 1 finite-lattice bosonization in Lean 4: 44 frozen V1 Core modules plus 10 Mathlib4-pinned coupled-wire duality Core modules (54 locked total), Phase B spinful-model proofs, and a companion LaTeX monograph."
---

`bosonize-lean` is my ongoing theoretical playground for understanding one-dimensional bosonization **first on a finite, discrete lattice with a finite energy cutoff**. I am interested in making the operator algebra, charge sectors, and projection remainders explicit before asking what survives a limit. Lean 4 helps me formulate and check statements across families of finite regulators. The project strictly distinguishes finite fermionic CAR algebras from uncompressed polynomial CCR carriers and coefficientwise formal power series; results at finite cutoff do not automatically establish continuum bosonization.

**Current standalone Version 1 state:** The lock-verified Lean 4 core (`Bosonize/Core/`) preserves **44 frozen V1 modules** (`A01`–`A10`, `Ch01`–`Ch20`, and `V1S1`–`V1S6`) intact on `main`, and expands to **54 lock-verified Core modules** in `docs/spec/core_locks.json` on the public `refactor/qmb-p1b-04b-coupled-wire-port` consolidation branch (`QMB-P1B-04b`) by adding **10 Mathlib4-pinned $(2+1)\mathrm{D}$ coupled-wire duality modules** (`Bosonize/Core/CoupledWire/`, `3,303` LOC, `214` public theorems/lemmas, and `100` definitions/structures) alongside a quarantined concrete witness library (`BosonizeLab/`, `205` LOC, `20` finite-$N_y$ witnesses)—all compiling with zero `sorry`s, zero warnings, and standard Lean axioms only, paired with a CI-compiled LaTeX monograph covering Chapters 1–21 and appendices. In staging (`BosonizeStubs/`), five Chapter 21 spinful-model modules (`383` exported declarations with mirrored companion audits) have completed Phase B formalization—covering finite-CAR spin/charge currents, $\mathbb{Z}^4$ Klein 2-cocycles, graded energy-budget versus product-cutoff counterexamples, spinful hyperbolic blocks, and finite-carrier analytic Schrieffer–Wolff remainder bounds—and await final human Phase C review and lock promotion. Distributional continuum charge–spin decoupling, Luttinger-parameter pinning, and continuum RG scaling dimensions remain explicitly outside finite-carrier Version 1 scope, and any Version 2 refactor onto the companion `finite-QMB` library is deferred until Version 1 release audits close.

The longer-term question is how to construct and control the **continuum and infinite-volume limits**. Libraries such as [Mathlib](https://github.com/leanprover-community/mathlib4), [Physlib](https://github.com/leanprover-community/physlib), and [physicslib4](https://github.com/physicslib/physicslib4) already formalize relevant mathematical and quantum structures, but do not supply a ready-made limit construction for this particular system. I am following their development, Tadeusz Bałaban's multiscale renormalization-group methods, and the recent [OpenAI Yang–Mills Lean submission and its independent assessment](https://github.com/yang-mills-group/YM) as possible methodological references. Importing such ideas into this finite model is **future work**, not a result claimed here.

[GitHub repository](https://github.com/lufreitas0000/bosonize-lean) · [Compiled monograph PDF (latest release)](https://github.com/lufreitas0000/bosonize-lean/releases/download/latest/bosonize-monograph.pdf)
