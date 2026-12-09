---
id: "log-2026-11-07-abstract-gov"
title: "Pre-Registering Refutation in Numerical Science"
subtitle: "Locking falsification thresholds before running parameter sweeps so automated solvers cannot tune tolerances until tests turn green"
date: "2026-11-07"
revised_at: "2026-12-08"
event_date: "2026-11-07"
publish_after: "2026-11-07"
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
  - "bayesian-selection"
  - "metrology"
keywords:
  - "falsification"
  - "pre-registration"
  - "BIC model selection"
  - "effective sample size"
  - "finite-size scaling"
figures:
  - src: "../../assets/img/daily-log/2026-11-07-abstract-gov-hypothesis-metrology.svg"
    alt: "Schematic of pre-registered falsification contracts paired with Bayesian model comparison, bootstrap uncertainty intervals, and finite-size scaling holdouts."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Pre-registered falsification criteria keep automated parameter sweeps honest by separating human-owned scientific thresholds from execution."
summary: "Left unchecked, coding agents testing a scaling law will loosen tolerances or add fitting parameters until tests pass. Pre-registered thresholds, Bayesian Occam penalties, and two-sided lattice holdouts keep numerical sweeps falsifiable."
---

Code hygiene and peer review catch algebraic slips, yet they do not settle how an automated numerical sweep decides whether a conjectured scaling law holds or fails. Left unchecked, an autonomous worker testing a power law can slip into **computational $p$-hacking**: loosening tolerances, adding unconstrained parameters, or treating correlated lattice points as independent samples.

To prevent that drift—drawing on lessons from [kitaev-mf](kitaev-mf.html) and [bosonize-lean](bosonize-lean.html)—each numerical conjecture begins with a **pre-registered hypothesis record** whose acceptance and refutation criteria remain fixed by the human researcher. Refuting a conjecture counts as a positive scientific finding, never a test failure to be patched away. Before running large sweeps, two baseline checks apply: formal statements must match the physical identity under study, and an exact limiting case must verify non-triviality.

Model selection pairs linear-algebra conditioning checks with Jeffreys-style Bayesian comparison using the autocorrelation-corrected effective sample size $n_{\mathrm{eff}}$:

$$\begin{aligned}
\mathrm{BIC}(\mathcal{M}_k)
&= n_{\mathrm{eff}} \ln\!\left(\frac{\mathrm{RSS}_k}{n_{\mathrm{eff}}}\right)
   + k \ln n_{\mathrm{eff}},
\qquad
n_{\mathrm{eff}} = \frac{n}{1 + 2\sum_{j=1}^{\infty}\rho(j)}, \\
\Delta\mathrm{BIC}_{01} &= \mathrm{BIC}(\mathcal{M}_0) - \mathrm{BIC}(\mathcal{M}_1) > 10.
\end{aligned}$$

Here $\mathrm{RSS}_k$ is the residual sum of squares, $k$ is the number of free parameters, and $\rho(j)$ is the sample autocorrelation at lag $j$. Requiring $\Delta\mathrm{BIC} > 10$ along with non-parametric bootstrap intervals, two-sided finite-size holdouts (dropping both smallest and largest lattice sizes), and atomic benchmark headers keeps fast computation falsifiable.

*Previous:* [Why Research Repositories Need Epistemology](log-2026-11-05-abstract-gov.html) · *Next:* [Scientific Risk Is Not Diff Size](log-2026-11-09-abstract-gov.html).
