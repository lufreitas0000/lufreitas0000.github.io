---
id: "qsl-sc-seminar-09-next-steps-and-storytelling"
title: "Seminar Narrative, Epistemic Discipline, and Open Frontiers in QSL--SC Physics"
subtitle: "Connecting QIQM principles to 90-minute blackboard pedagogy, methodological safeguards, and next-step theoretical calculations"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 129
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "Overview of topological phases, Kitaev spin liquids, and hybrid superconductor interfaces."
conventions: "Natural units $\hbar = k_B = 1$ and canonical site Majorana operators $\gamma_i^\mu$."
tags:
  - "kitaev-model"
  - "superconductivity"
  - "pedagogy"
  - "scientific-methodology"
keywords:
  - "blackboard derivation"
  - "epistemic discipline"
  - "open problems"
  - "core susceptibility"
  - "projected spectroscopy"
summary: "Pedagogical arc, epistemic guardrails, and prioritized theoretical next steps linking quantum information and quantum matter foundations to open experimental discrimination questions."
---
## 1. Overarching Narrative Arc: From QIQM to Electrical Transducers of Neutral Anyons

Designed for **first-year PhD students**, the 90-minute seminar follows a single, disciplined conceptual arc connecting **Quantum Information and Quantum Matter (QIQM)** to concrete microscopic calculations:

1. **The QIQM Big Picture (`0--14 min`):** Why do strongly correlated quantum phases---superconductors, integer and fractional quantum Hall states, and quantum spin liquids---matter for quantum information? Because nonlocal topological degrees of freedom (such as Ising anyons with quantum dimension $d_\sigma = \sqrt{2}$ and unpaired Majorana zero modes) encode quantum information nonlocally, protecting it from local perturbations.
2. **The Experimental Bottleneck (`14--42 min`):** Kitaev's honeycomb spin liquid realizes an exact $\mathbb{Z}_2$ gauge theory with itinerant Majorana fermions ($\gamma_j^0$) and static $\mathbb{Z}_2$ vison fluxes ($W_p = \pm 1$), opening a non-Abelian chiral Ising phase ($\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$, $c_- = \pm 1/2$) in a Zeeman field. Yet because real Kitaev candidates are Mott insulators, their excitations carry **zero electric charge**. Thermal Hall conductance ($\kappa_{xy}/T = c_- \pi^2 k_B^2 / 3h$) is delicate and phonon-contaminated, leaving a central challenge: **how can we probe and manipulate neutral Ising anyons electrically?**
3. **The QSL--SC Transducer Strategy (`42--86 min`):** Coupling a Kitaev spin liquid to a superconductor---either face-to-face in a **2D stacked bilayer** or edge-to-edge along a **1D lateral $z$-cut junction**---turns the superconductor into an electrical and phase-winding transducer. A conventional $s$-wave Abrikosov vortex acts as an ordinary Caroli--de Gennes--Matricon (CdGM) control ($\epsilon_0 \sim \Delta_0^2 / E_F > 0$) that can lend electronic spectral weight to a vison Majorana via odd-dimensional skew-symmetric mixing ($\det A \equiv 0$), while a lateral counterpropagating topological junction avoids bulk linear confinement ($\sigma_{\mathrm{str}} L$).
4. **Honest Scientific Discipline (`76--90 min`):** Rather than overselling a unified miracle, the seminar teaches students **how theoretical physicists separate universal topology from model-specific artifacts**---contrasting unprojected spin-$1/2$ mean-field theory (the spin-$1/2$ bilayer model), exact $j_{\mathrm{eff}} = 3/2$ quadrupolar--octupolar benchmarks (the quadrupolar spin-$3/2$ bilayer model), lateral interface scaling (the lateral junction model), and real materials context ($\mathrm{Ba_2MgReO_6}$, $4\mathrm{Hb\text{-}TaS_2}$), and closing with three sharp open questions.

We adopt $\hbar = k_B = 1$, canonical site Majoranas $\gamma_i^\mu$ ($\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$; noting Kitaev 2006's $c_i, b_i^\alpha$ once if translating), $K_{\mathrm{Pauli}} = -1$ ($K_0 = 1$), $\kappa_{\mathrm{spin}} = 8\kappa_{\mathrm{Pauli}}$, and $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$.

---

## 2. Minute-by-Minute 90-Minute Blackboard and Slide Execution Plan

The presentation pairs **two anchored blackboard derivations** (plus one optional reserve derivation) with the 55-slide maximalist storyboard (`50` active, `4` skipped WIP/reserve, `1` presenter reference; compact `v0.2` 17-slide backup and local `lecture-notes/QSL-SC-lecture-notes.pdf` on standby). Keep slides visual (phase maps, vortex animation, 4-frame keyframe strip, labelled spectrum crops, and 1-message data figures) while keeping algebra on the board.

| Minutes | Core Pedagogical Question | Blackboard Derivation / Argument | Slide & Media Cues (`media/` + WIP Reserve) |
| :--- | :--- | :--- | :--- |
| **`0--14`** | What are quantum many-body physics, quantum matter, and strong correlation? | Contrast symmetry, gaps, topology, and response across SC, IQH, FQH, and QSL; write chiral central charge ladder $c_- \in \frac{1}{2}\mathbb{Z}$ and $\kappa_{xy}/T$. | Phase comparison table; microscopic-to-phase map; historical credit line. |
| **`14--29`** | How do microscopic electrons produce bond-directional Kitaev & multipolar exchange? | **Board Derivation 1:** Virtual hopping $-P T Q(Q H_0 Q - E_0)^{-1} Q T P$; $t_{2g}$ projection and Jackeli--Khaliullin destructive interference on edge-sharing bonds; Kitaev flux $W_p$; doublet ($4=1+3$) vs. quartet ($16=1+3+5+7$) multipole rank count. | Edge-sharing bond schematic; level diagram; brief $\mathrm{Ba_2MgReO_6}$ context slide (explicitly marked fcc comparator). |
| **`29--42`** | What does superconducting proximity add, and what is the conventional control? | Sketch neutral vison $\gamma_v$ + flux $W_p = -1$ vs. Abrikosov vortex ($\nabla\theta - 2e\mathbf{A}$, $\Phi_0 = h/2e$) and half-integer CdGM levels $E_\mu \sim \mu\Delta_0^2/E_F$. Contrast **2D stacked bilayer** ($\sigma_{\mathrm{str}} L$) vs. **1D lateral $z$-cut junction** ($\bar{v}$ vs. $\sqrt{v_R v_L}$). | Conventional isolated-vortex animation + 4-frame keyframe strip + labelled CdGM crop; **WIP cue:** the lateral junction model (`127x` $\chi=-1$ protection, 4-gate $U_{\mathrm{sec}}=0$ conversion ratchet). |
| **`42--59`** | What happens in spin-$1/2$ dipolar bilayers, and why can attraction coexist with positive creation cost? | Write $H_{\mathrm{KSL}} + H_{\mathrm{SC}} + 2 J_K \mathbf{S}_j \cdot \mathbf{s}_j$ ($[H_K, \hat{u}] \neq 0$). **Board Derivation 2:** Four matched energies $E_{00}, E_{10}, E_{01}, E_{11}$ $\implies$ $\Delta E_{\mathrm{int}} = E_{11} + E_{00} - E_{10} - E_{01}$ vs. $\Delta E_{m|v} = E_{11} - E_{01}$. Explain static MF (`HS+lambda`) vs. exact $D_j=+1$ projection. *(Optional reserve: $3 \times 3$ skew matrix $A$.)* | Spin-$1/2$ 39-torus panel (`-0.085..-0.033 K` binding vs. `+0.547..+0.600 K` creation, `[UNPROJECTED-MF]`); **WIP cue:** the spin-$1/2$ bilayer model (the projection verification gate VAP+Jastrow, Gate P6 Lehmann, the projection verification gate $U_{\mathrm{K4}}$, the projection verification gate Cycle-2 hosts). |
| **`59--76`** | What does the spin-$3/2$ quartet teach us cleanly, and where do discrete vs. smooth vortices diverge? | Introduce de Farias *et al.* (2020) $(\eta_j^\gamma, \theta_j^\gamma)$ and octupolar $H_K \propto \zeta_j^1\zeta_j^2 \theta_j^x\theta_j^z$; show $[H, \hat{u}_{jk}] = 0$ and $\hat{v}_j(\varphi_j) = \pm 1$ on the board, then point out the $-\rho^y$ term that breaks $[H, \hat{v}_j] = 0$ under smooth $U(1)$ winding (`Regime C`). | Quartet level diagram; discrete sign-cut vs. smooth-winding visual; **WIP cue:** the quadrupolar spin-$3/2$ bilayer model Track A v2 ($r_0 \in [0.45, 0.75]a_{\mathrm{QSL}}$, $y/x=0.855$ compression, $\omega=0$ Fano ultra-locality). |
| **`76--86`** | Which results survive cross-model scrutiny, and what does an STM tip actually measure? | Contrast bulk Chern protection ($c_- = 1/2$) against model-dependent defect binding ($\varphi = 0$ vs. $\pi/2$ sign flip at matched $C = +1$ and gap). Write the physical opposite-parity Lehmann spectral weight $A_\sigma(\mathbf{r}, \omega)$ and bare $(0,1)$ CdGM subtraction. | Matched-gap sign-reversal panel; bare-vortex $(0,1)$, bare-vison $(1,0)$, and composite $(1,1)$ controls (`srp_fig11`). |
| **`86--90`** | What remains open for the next research cycle? | State three sharp open questions (below) and invite student questions on derivations, numerics, and materials. | Three open questions slide + link to live [`Seminars & Courses`](https://Seminars & Courses). |

### Optional Reserve Derivation (Board Timing Contingency)
If the room reaches `55 min` ahead of schedule, spend 5 minutes on the $3 \times 3$ real skew-symmetric matrix $A = \left(\begin{smallmatrix} 0 & a & b \\ -a & 0 & \epsilon \\ -b & -\epsilon & 0 \end{smallmatrix}\right)$ in basis $(\gamma_v, \eta_1, \eta_2)$: compute $\det(\lambda \mathbf{1}_3 - \mathrm{i}A) = \lambda[\lambda^2 - (\epsilon^2 + a^2 + b^2)] = 0$, read off $\mathbf{z}_0 \propto (\epsilon, -b, a)^T$, $w_{\mathrm{core}} = (a^2+b^2)/(\epsilon^2+a^2+b^2)$, and $\delta E_{\mathrm{core}} = -\frac{1}{2}(\sqrt{\epsilon^2+a^2+b^2}-\epsilon)$, and contrast it against the $2 \times 2$ $p+\mathrm{i}p$ splitting $\pm|m|$. If time is tight, state the result qualitatively and leave the algebra to `the three-mode core model` and `the core-coupling analysis`.

---

## 3. Eight Epistemic Traps to Avoid Verbally

During live discussion and Q&A, adhere strictly to these eight factual guardrails:

1. **Unprojected $w_{\mathrm{core}}$ Is NOT Physical STM Conductance:** Never equate an auxiliary BdG Majorana weight $w_{\mathrm{core}}$ with an experimentally measurable zero-bias peak. Physical STM measures opposite-parity Lehmann transitions $\langle n | \psi_\sigma^\dagger(\mathbf{r}) | 0 \rangle$ in $D_j = +1$ (`Gate P6`), which are strongly renormalized by projection $P_G$ and sit atop a large conventional $(0,1)$ CdGM background at finite broadening.
2. **`Class I / Class II-A / Class II-B` Are Internal Labels:** Never refer to `Class I`, `Class II-A`, or `Class II-B` as standard published physics nomenclature. Always introduce them explicitly as **internal project shorthand** sorting dipolar spin-$1/2$ (the spin-$1/2$ bilayer model), 3D Yao--Lee--Kondo (`Coleman2026`), and $j_{\mathrm{eff}} = 3/2$ quadrupolar--octupolar (the quadrupolar spin-$3/2$ bilayer model) models.
3. **Smooth $U(1)$ Winding (`Regime C`) Is NOT Strictly Quadratic in $8N$ Majoranas:** While static QSL fluxes $\hat{u}_{\langle jl\rangle_\gamma}$ remain $100\%$ exact for *any* superconducting vortex, the charge-$2e$ component $\rho^y$ in $-\mathrm{i}\zeta_j^1\zeta_j^2 = \frac{1}{2}\Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j$ mixes $(\zeta^1, \zeta^2) \leftrightarrow (\zeta^3, \zeta^4)$ everywhere $\sin\phi(\mathbf{r}) \neq 0$, breaking $[H, \hat{v}_j] = 0$ globally and keeping `Regime C` quartic (unlike `Regime A` discrete $\pi$ cuts).
4. **$\mathrm{Ba_2MgReO_6}$ Is Material Context, Not an Exact Realization of de Farias (2020):** Never imply that $\mathrm{Ba_2MgReO_6}$ realizes the fine-tuned honeycomb Hamiltonian of de Farias *et al.* (2020). Its fcc crystal structure, strong rival $F_{zz}F_{zz}$ exchange, and spin-vibronic couplings make it an independent $d^1$ comparator constraining quartet scales (`0.50(1) eV` spin--orbit feature at $6\,K$) and multipole competition.
5. **Do Not Conflate Snapshot Run Receipts:** The early local run receipt (the execution log) started at `00:00:16` Fortaleza time, ended at `00:23:57` (`23m 41s`, well short of its `12h` cap), and validated `23` literature records. Keep it strictly separate from the `178`-record/`57`-material the microscopic materials survey branch (`f418f91`) and from the Dec 5--6 synchronized Track A v2 (`141` points), `M3.1` (`L_x <= 48`), `M3.2` (`dim <= 34,816`), and the projection verification gate (`70`-row VAP+Jastrow/Gate P6) campaigns.
6. **Perturbative $\mathcal{O}(J_K^2)$ Continuum-SC Coupling Is Repulsive, Not Attractive:** In Track A v2 (`TA-2 v2`), bare $\mathcal{O}(J_K^2)$ $U_{\mathrm{vort\text{-}vis}}^{(2)}$ is strictly positive (`36/36` repulsive) at certified $r_0 = 0.65\,a_{\mathrm{QSL}}$. Never claim Track A already proves $(1,1)$ binding in the continuum-SC model---non-perturbative binding belongs to Track B (`ddbef3d`). Likewise, never cite the refuted wide-$r_0$ ($r_0 \ge 0.85$) non-orthogonal bulk odd-$\omega$ instability as a core-pairing phase.
7. **Kramers Time Reversal and Local $\mathrm{SU}(2)$ Factorization in the Quartet:** Do not state $\mathcal{T}\hat{v}_j \mathcal{T}^{-1} = -\hat{v}_j$; because $(\zeta^1, \zeta^2)$ is a Kramers doublet, $\mathcal{T}\hat{v}_j(\varphi_j)\mathcal{T}^{-1} = \hat{v}_j(\varphi_j - \pi/2)$ maps between uniform chiral sectors $\mathrm{F}_1$ ($C=-1$) and $\mathrm{F}_2$ ($C=+1$) at $\langle \mathbf{J}_j\rangle \equiv 0$. Also note that bare $H_s + H_K$ has $E_v \equiv 0$ local $\mathrm{SU}(2)$ degeneracy (`the corresponding hypothesis check`/`05` require stabilizing NN $\delta w$ or $\delta t$ against $\hat{\tau}^z$-FM Ising ordering below $\lambda_c^{\mathrm{Ising}} \approx 1.60\,K$).
8. **Finite-$N$ Pinned $N=6$ ED Does Not Certify Thermodynamic Binding:** On the $N=6$ open hexagon (the projection verification gate), explicit opposite flux pinning ($h_W = \pm 0.3$) yields $E_{\mathrm{bind}}^{\mathrm{pinned, even}} = -0.15571\,K$, yet subtracting $-h_W\langle W_p\rangle$ flips the odd four-energy difference to $+0.01821\,K$, and all 6 sites sit inside one vortex core with zero far-field plaquettes.

---

## 4. Three Seminar-Closing Open Questions and Post-Seminar Scientific Roadmap

The seminar closes (`86--90 min`) on three tightly posed scientific questions that define our immediate post-December-9 research queue:

1. **Smooth Winding and Physical Projection:** Which composite $(1,1)$ signatures survive smooth superconducting phase winding (`Regime C`), local $\hat{v}_j$ sector mixing, and full $D_j = +1$ physical Gutzwiller projection at thermodynamic sizes ($L \ge 20$)?
2. **Core Susceptibility Hierarchy:** In an isolated continuum superconducting vortex coupled to an anisotropic Kitaev layer, which channel softens first as $J_K$ grows---magnetic Hartree polarization, non-magnetic core Kondo wetting ($r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$), or odd-frequency triplet pairing---and how does bond anisotropy $r_z = K_z/K$ split them?
3. **Experimental Spectral Discrimination:** Which gauge-projected opposite-parity electronic observable cleanly separates a $(1,1)$ vison--vortex composite from a bare $(0,1)$ CdGM vortex core or trivial Yu--Shiba--Rusinov impurity, and how can interferometric or Josephson phase-slip circuits test non-Abelian fusion parity?

### Prioritized Post-Seminar Execution Queue (`research/qsl`)

| Repository / Track | Immediate Next Milestone | Gate / Dependency |
| :--- | :--- | :--- |
| **the spin-$1/2$ bilayer model** | Merge consolidated PR train (the projection verification gate, the projection verification gate, the projection verification gate, the projection verification gate, the projection verification gate) onto `main`, reconcile `phase-a`, scale `VAP+Jastrow+Krylov` to $L \ge 20$ (the projection verification gate Gate B / `the thermodynamic projection threshold`), remediate `competition_scmft.py` full HFB (the projection verification gate `V07`), and execute PI-ratified Cycle-2 SC hosts (`s_onsite`, `d+id`, `p+ip`, the projection verification gate). | Cross-Vendor `W5-Release` + PI merge/sign-off |
| **the quadrupolar spin-$3/2$ bilayer model** | Execute **Track B** (`ddbef3d`) non-perturbative self-consistent $(1,1)$ hybrid continuum-SC + honeycomb-QSL BdG solver across core-wetting sweet spot $r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$; test Hubbard $U > 0$ / $\delta J_H$ stabilization against Clogston collapse; compute smooth `Regime C` physical spectral functions. | Track A v2 (`internal verification updates) locked on `main @ b7059e5` |
| **the lateral junction model** | Merge `research/m3-0-scaling-and-conversion` (`M3.0` + `M3.1` + `M3.2`) into `main`, ratify `lateral hypothesis contracts` thresholds, and advance to a 2-plaquette inductive-free dynamical conversion model + wider $(L_x \ge 16, n_y \ge 8)$ scaling. | PI review, merge, and `Rule 08` threshold ratification |
| **the microscopic materials survey & the quartet microscopic derivation** | Complete second-order interlayer charge-transfer Schrieffer--Wolff multipole tensors for concrete $4d/5d$ stacks and verify $\mathrm{Ba_2MgReO_6}$ / $\alpha\text{-ZrCl}_3$ competing channels. | Independent `W5` review of stacked derivation PRs |
| **Draft Foundation PR Queue** | Clear `KCS#7` (`1966f53`), `KWG#18` (`98ac02c`), `KWG#20` (`28fe8af`), `KN#34` (`1f5544d`), `KD#12` (`9c446f2`), and `KWG#21` (`8338664`) held under Rule 09 `W5_red_team` / `quota_hold`. | OpenAI Codex workspace credits + `W5` audit |

---

## 5. Operational Ownership Closeout (`Agent vs. PI`)

| Action / Decision | Owner | Status |
| :--- | :--- | :--- |
| 
| Delivering 90-minute seminar, choosing live board pacing vs. optional $3\times 3$ derivation | PI | Scheduled Wednesday, 9 December 2026 |
| Merging `main` release PRs (the spin-$1/2$ bilayer model, the lateral junction model) and ratifying `HC-15`/`the thermodynamic projection threshold`/`lateral hypothesis contracts` thresholds | PI | Pending PI review |
| Unblocking OpenAI Codex `quota_hold` for the 6 held Draft foundation PRs | PI / Platform | Hold (`quota_hold`) pending credits |

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

