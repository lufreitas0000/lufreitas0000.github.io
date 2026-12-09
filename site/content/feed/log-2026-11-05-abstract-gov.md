---
id: "log-2026-11-05-abstract-gov"
title: "Why Research Repositories Need Epistemology"
subtitle: "Why standard software linters and tests miss scientific overclaiming—and how philosophy of science shapes practical safeguards"
date: "2026-11-05"
revised_at: "2026-12-08"
event_date: "2026-11-05"
publish_after: "2026-11-05"
embargo_days: 0
embargo_status: "published"
order: 100
visible: true
kind: "daily-log"
domain: "abstract-gov"
thread_id: "abstract-governance"
lang: "en"
evidence_status: "expository-synthesis"
tags:
  - "daily-log"
  - "abstract-gov"
  - "epistemology"
  - "scientific-method"
keywords:
  - "scientific verification"
  - "explicit idealization"
  - "independent review"
  - "mathematical understanding"
  - "research methodology"
figures:
  - src: "../../assets/img/daily-log/2026-11-05-abstract-gov-epistemology-to-mechanics.svg"
    alt: "Diagram mapping four principles from philosophy of science—explicit idealization, transformative criticism, human understanding, and anomaly logging—to practical computational research safeguards."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Translating four epistemological principles into everyday computational and formal-verification safeguards."
summary: "Software linters and unit tests check syntax, not whether a finite-lattice check actually proves a physical claim. Four ideas from philosophy of science turn scientific honesty into concrete repository habits."
---

When using fast AI coding assistants in theoretical physics, a subtle failure mode appears: **ordinary software engineering checks—linters, type checkers, and unit tests—verify code syntax, not scientific truth.**

A Python solver can pass every test while quietly promoting a finite-lattice calculation into an unqualified thermodynamic claim. A Lean 4 proof can compile cleanly while proving a slightly weakened surrogate of the intended physical statement. And a single session asked both to derive a result and declare it finished can easily certify its own blind spots.

Four ideas from philosophy of science and mathematics translate directly into practical safeguards across projects like [kitaev-mf](kitaev-mf.html) and [bosonize-lean](bosonize-lean.html):

- **Explicit idealization:** State upfront which physical effects are neglected and justify numerical tolerances from matrix conditioning or truncation order, never from ad-hoc constants.
- **Independent review:** Never let the author session act as final referee; pair deterministic reference checks with an independent adversarial review.
- **Separation of notes:** Keep machine-dense derivations, a working lab notebook of false starts, and polished external manuscripts in separate layers so intuition is not buried in logs.
- **Anomaly journaling:** When an identity breaks or a solver diverges, stop and record the obstruction before changing sign conventions or definitions.

Software tools keep code running; explicit epistemological habits keep the science honest.

*Next in this series:* [Pre-Registering Refutation in Numerical Science](log-2026-11-07-abstract-gov.html).
