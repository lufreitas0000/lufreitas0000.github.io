---
id: "qsl-sc-bilayer-with-vortices"
sequence_total: 5
sequence_index: 5
sequence_title: "QSL–SC Research Deep-Dives"
sequence_group: "qsl-sc-research-deep-dives"
topic_code: "KSL-SC-205"
track_id: "qsl-superconductor"
title: "Kitaev–Superconductor Bilayers with Vortices: Spin-Bundle EFT and Protected Tunneling Doublets"
subtitle: "Spin-bundle-twisted $\\mathbb{Z}_2$ gauge EFT on excised spacetime $\\mathcal{M}\\setminus\\mathcal{L}$, perturbative vison imprints and the exact $\\kappa = 0$ zero-$\\pi$-flux obstruction, anticommuting $C_{2x}, C_{2y}$ odd-parity doublet protection, and finite-cluster ED vs. large-torus vortex–vison trapping"
order: 100
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; $AA$-stacked honeycomb bilayer in ferromagnetic Pauli units $K_0 = |K_{\\mathrm{Pauli}}| = 1$ ($K_{\\mathrm{spin}} = -4$), electron hopping $t = 1$, chiral coupling $\\kappa_{\\mathrm{spin}} = 8\\kappa_{\\mathrm{Pauli}}$, and antiferromagnetic Kondo coupling $H_K = J_K\\sum_j\\boldsymbol{\\sigma}_j \\cdot \\mathbf{s}_j$ ($J_K > 0$). Topological defects carry index $(n_v, m_v)$ where $n_v \\in \\{0, 1\\}$ counts a Kitaev $\\mathbb{Z}_2$ vison ($W_p = -1$) and $m_v \\in \\mathbb{Z}$ counts superconducting $\\pi$-vortex winding $\\Delta_j = |\\Delta_j|e^{i m_v \\theta_j}$."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "superconductivity"
  - "effective-field-theory"
  - "vortices"
  - "spectroscopy"
keywords:
  - "spin-bundle-twisted Z2 gauge EFT"
  - "meridional holonomy"
  - "anyon condensation"
  - "zero-pi-flux obstruction"
  - "anticommuting C_2x C_2y doublets"
  - "Block Excitation-Krylov Lehmann spectroscopy"
  - "vison-vortex composite"
  - "Caroli-de Gennes-Matricon states"
related_modules:
  - "qsl-sc-problem-statement-and-geometries"
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-side-by-side-layers"
  - "qsl-sc-bilayer-bulk-phases"
source_links:
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Bauer, Freitas, Pereira & Egger, Phys. Rev. B 107, 054432 (2023)"
    url: "https://arxiv.org/abs/2209.12930"
  - label: "Pereira & Egger, Phys. Rev. Lett. 125, 227202 (2020)"
    url: "https://arxiv.org/abs/2008.05334"
  - label: "Lin, Phys. Rev. Research 6, 023224 (2024)"
    url: "https://arxiv.org/abs/2210.06550"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-fig4-lehmann-doublets.svg"
    alt: "Level transition diagram showing an even ground state with commuting C_2x and C_2y connected via physical electron tunneling to an exact odd-parity doublet protected by anticommuting C_2x and C_2y even at nonzero kappa, contrasting single-state ansatz failure against symmetry-closed block excitation success"
    caption: "Exact physical tunneling spectroscopy beyond mean-field theory: anticommuting joint $\\pi$-spin rotations $C_{2x}, C_{2y}$ enforce exact odd-parity Lehmann doublets even when $\\kappa \\neq 0$ and complex superconducting vortices break time-reversal symmetry, enabling symmetry-closed Block Excitation-Krylov to achieve $\\le 0.00024\\%$ gap error and $\\le 0.00234\\%$ $Z_{\\mathrm{phys}}$ error inside $0.082\\%\\text{–}0.101\\%$ of the six-site physical Hilbert space."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m5-bilayer-vortex-eft-and-spectroscopy.png"
    alt: "Three-panel warm-parchment figure showing (a) perturbative vison imprint on a six-site SC hexagon at O(J_K^2) and O(J_K^3 kappa) alongside the kappa = 0 exact zero-pi-flux theorem, (b) continuum Jackiw-Rossi Majorana zero-mode radial amplitude and (n_v, m_v) monodromy cancellation, and (c) exact N = 6 four-defect full-flux ED parity gaps and open L >= 20 thermodynamic test"
    caption: "Vortex–vison physics across perturbation theory, EFT, and exact finite-cluster diagonalization: (a) perturbative Schrieffer–Wolff vison imprint lowers the $O(J_K^2)$ Kitaev bond correlator ($0.5249 \\to 0.4839$) and $O(J_K^3\\kappa)$ chiral corner ($0.1119 \\to 0.0412$ at $\\kappa_{\\mathrm{Pauli}} = 0.10$), while at $\\kappa = 0$ exact symmetry locks $\\Phi_{\\mathrm{eff}} \\equiv 0 \\pmod{2\\pi}$ to all finite orders; (b) core-regulated Jackiw–Rossi MZM envelope $u_{\\mathrm{reg}}(r)$ (core radius $r_c = 0.6a$) with localization length $\\xi_{\\mathrm{MZM}} = |K_{\\mathrm{Pauli}}|/(6|\\kappa_{\\mathrm{Pauli}}|)$ and double-cover monodromy $(-1)^{n_v + m_v}$ canceling cleanly for $(1,1)$ composites; (c) exact $N = 6$ full-flux ED four-sector parity gaps at $J_K = 1.0, h_W = \\pm 0.3$ ($0.3344, 0.1646, 0.0973, 0.0731\\,K_0$) showing a $124\\times\\text{–}493\\times$ jump in $Z_{\\mathrm{phys}}$ over pinned $(0,0)$ bulk, framing the open $L \\ge 20$ projected test separating $(1,1)$ from bare $(0,1)$ CdGM states."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "What happens when a superconducting vortex pierces a Kitaev–superconductor bilayer: formulating the spin-bundle-twisted $\\mathbb{Z}_2$ gauge EFT on excised spacetime $\\mathcal{M}\\setminus\\mathcal{L}$, deriving the exact $\\kappa = 0$ zero-$\\pi$-flux obstruction, proving odd-parity tunneling doublet protection via anticommuting $C_{2x}, C_{2y}$ spin rotations, and reconciling exact finite-cluster spectroscopy with large-torus vortex–vison trapping."
glossary_terms:
  - "mzm-cdgm"
  - "z2-vison"
  - "octupolar-kondo"
---

The dream of wiring a Kitaev spin liquid directly beneath a conventional $s$-wave superconductor is **vortex–vison transmutation**: binding a neutral $\mathbb{Z}_2$ vison ($n_v = 1$) to an Abrikosov $\pi$-vortex ($m_v = 1$) so that the spin liquid's non-Abelian Majorana zero mode becomes electronically visible in scanning tunneling spectroscopy (Bauer, Freitas, Pereira & Egger 2023; Lin 2024; cf. Pereira & Egger 2020 for local STM access to bare visons). Yet topological defects in a 2D bilayer sit right at the crossroads of continuum topological field theory, exact lattice symmetries, and strong correlations. This standalone module separates cleanly what infrared field theory and exact operator theorems guarantee from what remains a conditional mean-field prediction or an open thermodynamic conjecture.

## 1. The spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT on $M \setminus L$ {#spin-bundle-eft}

A recurring pitfall is attempting to describe a chiral spin-$\tfrac{1}{2}$ Kitaev layer coupled to a superconductor with a purely Abelian $K$-matrix Chern–Simons–Higgs theory. **That description fails structurally** (`[Exact TQFT obstruction]`):

- The chiral Kitaev spin liquid carries non-Abelian Ising topological order $\mathcal{C}_{\mathrm{KSL}} = \{1, \psi, \sigma\}$ with quantum dimension $d_\sigma = \sqrt{2} \notin \mathbb{Z}$, fusion $\sigma \times \sigma = 1 + \psi$, and half-integer chiral central charge $c_- = \pm\frac{1}{2}$—none of which can arise from an Abelian $K$-matrix action.
- A single real $(2+1)\mathrm{D}$ two-component Majorana fermion $\chi$ **cannot couple minimally to a $U(1)$ gauge field** via a vector current because $C\gamma^\mu$ is symmetric and $\bar{\chi}\gamma^\mu\chi \equiv 0$ identically.

Instead, the dynamical $\mathbb{Z}_2$ gauge field $a$ couples to $\chi$ exclusively as a **discrete $\mathbb{Z}_2$ sign-twist of the real Majorana spin bundle**, shifting the background spin structure $\eta \mapsto \eta + a$. Inserting a vison worldline $L \subset M$ through the dual Wilson line $\exp(\mathrm{i}\oint_L b)$ inside the level-2 BF term $\frac{2}{2\pi} a \wedge \mathrm{d}b$ enforces a flat $\mathbb{Z}_2$ connection $a \in H^1(M \setminus L, \mathbb{Z}_2)$ on the **excised spacetime** $M \setminus L$ with prescribed meridional holonomy $\exp(\mathrm{i}\oint_{\mu_L} a) = -1$:

$$
\begin{aligned}
Z_{\mathrm{EFT}}[M, L; \eta, g] &= \int \mathcal{D}a\,\mathcal{D}b\,\mathcal{D}\chi\;
  \exp\!\Bigl(\mathrm{i} S_{\mathrm{EFT}}[\chi, a, b, \omega; \eta] + \mathrm{i}\oint_L b\Bigr), \\
S_{\mathrm{EFT}} &= \int_M \left[
  \frac{\mathrm{i}}{2}\bar{\chi}\bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
  + \frac{2}{2\pi} a \wedge \mathrm{d}b
  + \frac{c_-^{\mathrm{UV}}}{96\pi}\operatorname{Tr}\!\left(\omega \wedge \mathrm{d}\omega + \frac{2}{3}\omega^3\right)
\right].
\end{aligned}
$$

Three ultraviolet lattice inputs must be kept strictly distinct inside this EFT (`[Exact EFT / TQFT framework]`):

1. **Continuum Dirac mass $m_\chi$:** Determines only the *jump* in topological response across a gap closing $m_\chi = 0$.
2. **Gravitational Chern–Simons framing $c_-^{\mathrm{UV}}$:** Encodes the absolute thermal Hall conductance $c_- = \frac{1}{2}\nu_{\mathrm{BdG}}$ $= \frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{solver}})$ $= -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ (with zero background from the conventional $s$-wave SC).
3. **Odd lattice Majorana Chern number ($\nu_{\mathrm{BdG}} \in \{\pm 1\}$):** Produces the *unpaired* Majorana zero mode bound to the vison worldline $L$ (Jackiw & Rossi 1981; Read & Green 2000; Kitaev 2006). Around a point vison, antiperiodic angular boundary conditions ($l = -\frac{1}{2}$) give the continuum localization length $\xi_{\mathrm{MZM}} = |K_{\mathrm{Pauli}}|/(6|\kappa_{\mathrm{Pauli}}|)$ and core-regulated envelope $u_{\mathrm{reg}}(r) \propto \mathrm{e}^{-r/\xi_{\mathrm{MZM}}}/(r^2 + r_c^2)^{1/4}$ (Figure 2b), matching open-disk diagonalization within $\sim 20\%$ once $\xi_{\mathrm{MZM}} \gtrsim a$.

### Anyon condensation and its two explicit physical hypotheses

When interlayer hybridization condenses the composite boson $b_{\mathrm{comp}} = \psi \boxtimes f$ (topological spin $h = \frac{1}{2} + \frac{1}{2} \equiv 0 \pmod{1}$), the topological line content collapses from $\mathrm{Ising} \boxtimes \mathbf{sVec}$ to the trivial fermionic sector $\mathbf{sVec}$ (Fradkin & Shenker 1979; Burnell 2018; Kishony & Berg 2021). Bare isolated visons $\sigma$ braid nontrivially with $b_{\mathrm{comp}}$ and confine ($\gamma_{\mathrm{TEE}}: \ln 2 \to 0$). Two explicit hypotheses govern what happens next:

- **Line content does not fix $c_-$:** Reducing lines to $\mathbf{sVec}$ leaves the invertible phase $c_- \in \frac{1}{2}\mathbb{Z}$ unfixed. Inside a bulk-gapped $\nu_{\mathrm{tot}} = \pm 1$ condensed window, Kitaev's framing anomaly preserves $c_-^{\mathrm{tot}} = \pm\frac{1}{2}$ and enforces an odd Class-D parity of Ramond zero modes on an excised disk with odd flux; by contrast, the uniform strong-Kondo singlet insulator closes and reopens the bulk gap into trivial $c_- = 0$.
- **Flux locking requires finite superconducting stiffness:** Locking the $\mathbb{Z}_2$ gauge field to the superconducting phase ($a \leftrightarrow A^{\mathrm{EM}} \pmod{\mathbb{Z}_2}$; Lin 2024) confines bare superconducting $\pi$-vortices $(0,1)$ and bare visons $(1,0)$ while deconfining co-centered $(1,1)$ vison–vortex composites whose double-cover spinor monodromy cancels, $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\mathbf{1}_4$ (Figure 2b). In an ungauged static BCS background, an isolated finite-energy composite still requires an extrinsic $\pi$-vortex; dynamical flux locking operates only when superconducting phase stiffness remains finite inside a gapped $\nu_{\mathrm{tot}} = \pm 1$ window.

## 2. Perturbative vison imprint and the exact $\kappa = 0$ zero-$\pi$-flux obstruction {#perturbative-vison}

Before invoking Higgs condensation at strong $J_K$, consider the cleanest controlled setting: place a six-site $s$-wave superconducting hexagon ($\Phi_{\mathrm{ext}} = 0$, real hopping $t > 0$, gap $\Delta > 0$) atop an isolated vison ($W_{p_0} = -1$) in an infinite 2D Kitaev spin liquid at weak $J_K \ll \Delta_{2v}$. Exact Schrieffer–Wolff perturbation theory (Bravyi, DiVincenzo & Loss 2011) reveals how the superconductor feels the vison order by order (Figure 2a, `[Exact perturbative regime]`):

1. **$O(J_K^1)$ — Strictly zero:** Every $\sigma_m^\alpha$ creates two visons, so $\langle\sigma_m^\alpha\rangle_{\mathrm{KSL}} = 0$.
2. **$O(J_K^2)$ — Vison-modulated Kitaev spin exchange:** Because the KSL dynamical spin correlator is strictly nearest-neighbor and bond-diagonal (Baskaran, Mandal & Shankar 2007), virtual two-vison pairs imprint a real, time-reversal-even exchange $H_{\mathrm{eff}}^{(2)} =$ $-\sum_{\langle mn\rangle_\alpha \subset p_0} J_{\mathrm{eff},\alpha}(W_{p_0})\, s_m^\alpha s_n^\alpha$ $+ \delta\mu^{(2)}(W_{p_0})\sum_m \mathbf{s}_m^2$. The vison weakens the local bond correlator from $+0.52487$ to $+0.48387$ at $\kappa = 0$.
3. **$O(J_K^3)$ — Zero at $\kappa = 0$; chiral Haldane flux at $\kappa \neq 0$:** Three spins return to the same flux sector only on a connected corner $(i \stackrel{\alpha}{-} j \stackrel{\beta}{-} k)$ with middle spin $\gamma$. Time-reversal kills this term at $\kappa = 0$; turning on $\kappa_{\mathrm{Pauli}} = +0.10$ activates $\langle\sigma_i^\alpha\sigma_j^\gamma\sigma_k^\beta\rangle$ (`+0.11186` flux-free vs. `+0.04121` at a vison), imprinting an $O(J_K^3\kappa)$ chiral flux.
4. **$O(J_K^6)$ — Direct six-spin ring coupling to $W_{p_0}$:** Selecting the outward spin sequence $(x,y,z,x,y,z)$ around the hexagon reproduces $\sigma_0^x\sigma_1^y\sigma_2^z\sigma_3^x\sigma_4^y\sigma_5^z = W_{p_0}$ directly, generating $H_{\mathrm{eff}}^{(6,\mathrm{ring})} =$ $J_6 W_{p_0} s_0^x s_1^y s_2^z s_3^x s_4^y s_5^z$ ($J_6 \sim J_K^6/\Delta_{2v}^5$).

At $\kappa = 0$, **weak Kondo coupling never imprints a Peierls $\pi$-flux onto the SC electrons at any finite order in $J_K$** (`[Exact theorem]`). Every gauge-invariant spin correlator depends solely on $\{W_p\}$, preserving the spin–orbit six-fold rotation $C_6^{\mathrm{so}}$ around $p_0$. Combined with physical Kramers time reversal $\mathcal{T}_{\mathrm{phys}}$ ($\mathcal{T}_{\mathrm{phys}}^2 = -1$) and $\Delta > 0$, integrating out the vison bath produces strictly real, bond-uniform hopping $t_{m,m+1}^{\mathrm{eff}} = t + \delta t \in \mathbb{R}$, locking the loop product $(t + \delta t)^6 > 0$ and forcing $\Phi_{\mathrm{eff}} \equiv 0 \pmod{2\pi}$ identically (confirmed to $< 10^{-12}$ in $4{,}096$-state Fock ED). Bypassing this theorem in mean-field theory requires condensing a $\mathbb{Z}_2$-gauge-charged hybridization $\zeta \neq 0$, which fixes the gauge prior to projection and yields a $14.2\times$ zero-bias LDOS resonance at $\kappa \neq 0$ via the exact Schur complement $\Sigma_{\mathrm{KSL}}(\omega) =$ $W_{\mathrm{hyb}} G_{\mathrm{KSL}}^{(p_0,p_0)}(\omega) W_{\mathrm{hyb}}^\dagger$ (`[Conditional MF]`)—making physical projected spectroscopy essential.

## 3. Anticommuting $C_{2x}, C_{2y}$ doublets and Block Excitation-Krylov spectroscopy {#c2-doublets-and-krylov}

Scanning tunneling spectroscopy probes physical transitions between opposite fermion-parity ground manifolds inside $\mathcal{H}_{\mathrm{phys}}$, characterized by the physical parity gap $\Delta E_{\mathrm{phys}} = E_0^{\mathrm{odd}} - E_0^{\mathrm{even}}$ and the spin-averaged Lehmann spectral weight

$$
Z_{\mathrm{phys}}(j) = \frac{1}{2\,d_{\mathrm{GS}}} \sum_{m \in \mathrm{GS}} \sum_{\sigma \in \{\uparrow,\downarrow\}} \sum_{n \in \mathrm{opp\,GS}} \left( \bigl|\langle n | f_{j\sigma}^\dagger | m \rangle\bigr|^2 + \bigl|\langle n | f_{j\sigma} | m \rangle\bigr|^2 \right).
$$

Even when the chiral three-spin term $\kappa \neq 0$ and a complex superconducting vortex $\Delta_j = |\Delta_j|\mathrm{e}^{\mathrm{i} m_v \theta_j}$ both break time-reversal symmetry $\mathcal{T}$, every even-$N$ bilayer Hamiltonian commutes identically with **global joint $\pi$-spin rotations** $C_{2x}, C_{2y}$ acting simultaneously on all Kitaev spins and all electron spins (`[Exact symmetry theorem]`):

$$
\bigl[C_{2\alpha}, H_{\mathrm{phys}}\bigr] = 0 \qquad (\alpha \in \{x, y\}),
\qquad
C_{2x} C_{2y} = (-1)^{N + N_e}\, C_{2y} C_{2x}.
$$

For even $N$, $C_{2x}$ and $C_{2y}$ commute in even electron parity ($N_e$ even) yet **anticommute** in odd electron parity ($N_e$ odd), guaranteeing an exact Kramers-like odd-parity doublet ($d_{\mathrm{odd}} \ge 2$) with zero reliance on time-reversal symmetry (verified to `6.0e-15` in full-flux cluster algebra).

This immediately explains why naive single-state even/odd `VAP + Jastrow` fails physical spectroscopy: a single odd variational state locks onto one vector inside the degenerate doublet, causing `44.1%–79.1%` $Z_{\mathrm{phys}}$ errors across `15/17` finite-cluster benchmarks ($N = 2, 4, 6$). Closing a **Block Projected Excitation-Krylov** basis under $\{I, C_{2x}, C_{2y}, C_{2x} C_{2y}\}$ and launching physical excitations $\{f_{j\sigma}^\dagger|m\rangle, f_{j\sigma}|m\rangle\}$ from the full refined ground manifold resolves the obstruction completely (Figure 1b, `[Exact symmetry]` + `[Variational bound]`):

- Captures exact `(even, odd)` multiplet degeneracies (`(2,4)`, `(2,2)`, `(1,2)`), joint-$\pi$ symmetry closure `<= 8.3e-14`, odd-doublet splitting `<= 7.2e-14 K_0`, and canonical anticommutation sum rule `<= 1.6e-15`.
- Clears `17/17` benchmarks with worst-case errors `0.0336%` ($\Delta E_{\mathrm{phys}}$) and `0.0231%` ($Z_{\mathrm{phys}}$)—and on the $N = 6$ open hexagon ($\dim = 131{,}072$ per parity sector), achieves **`0.00024%`** gap error and **`0.00234%`** $Z_{\mathrm{phys}}$ error inside just **`108` / `132` basis states** (`0.082%–0.101%` of $\mathcal{H}_{\mathrm{phys}}$)!

## 4. Vortex–vison binding vs. spontaneous creation: finite ED vs. large-torus MF {#vortex-vison-comparison}

Comparing large-torus ($L = 20\text{–}33$) conditional mean-field simulations against exact $N = 6$ full-flux sparse ED clarifies both the physical promise and the exact finite-size boundary of vortex–vison composites (Figure 2c):

- **Large-torus conditional mean field (`L = 20..33`, `[Conditional MF]`):** Pre-existing visons bind attractively to superconducting vortices ($E_{\mathrm{bind}}$ extrapolated to `-0.033` to `-0.085 K_0`), whereas **spontaneous vison creation at a vortex stays strictly endothermic** across both $T = 0$ and all `88` converged finite-temperature solutions ($\Delta F_{\mathrm{create}\mid\mathrm{vortex}} \ge +0.4058\,K_0 > 0$).
- **Exact $N = 6$ full-flux sparse ED (`[Exact finite-N ED]`):** At unbiased $J_K = 0.8$ ($h_W = 0$), the even ground state keeps intact flux $\langle W_p\rangle = +0.9016$ and parity gap $+0.3853\,K_0$. Adding one electron pulls the plaquette flux down ($\Delta\langle W_p\rangle = -0.662$, a microscopic vison–quasiparticle polaron), while threading an $m_v = +1$ SC vortex collapses $\Delta E_{\mathrm{phys}}$ by **$5.7\times$** ($+0.3853 \to +0.0677\,K_0$) and drops $\langle W_p\rangle$ by `-0.468`. At $J_K = 1.0$ under opposite explicit plaquette pinning fields $h_W = \pm 0.3$ ($H(h_W) = H(0) - h_W W_p$), the pinned four-sector parity gaps shrink sequentially from `0.3344 K_0` at `(0,0)` through `0.1646 K_0` at `(1,0)` and `0.0973 K_0` at `(0,1)` down to `0.0731 K_0` at `(1,1)` (Figure 2c), while $Z_{\mathrm{phys}}$ jumps **`124x–493x`** above the pinned `(0,0)` baseline (`0.0001374` rising to `0.01703` for `(1,0)`, `0.02234` for `(1,1)`, and `0.06777` for `(0,1)`). Pinned four-energy binding differences are negative in both parity sectors (`-0.15571 K_0` even, `-0.01002 K_0` odd), yet the `(1,1)` state carries substantial flux mixing ($\langle W_p\rangle = -0.2395$): subtracting the explicit pin-field energy $-h_W\langle W_p\rangle$ leaves `-0.14507 K_0` in even parity while shifting odd parity to **`+0.01821 K_0`**.

<div class="seminar-callout callout-navy">
<p><strong>Central open thermodynamic question:</strong> On a single six-site hexagon, all six sites lie inside the vortex core with no distant bulk plaquettes, so <em>both</em> the $(1,1)$ composite and the bare vortex $(0,1)$ show small gaps and large $Z_{\mathrm{phys}}$. Certifying whether a macroscopic $(1,1)$ vison–vortex composite truly yields a zero-bias electronic Lehmann pole ($\Delta E_{\mathrm{phys}} \to 0$, $Z_{\mathrm{phys}}(\omega = 0) > 10^{-2}$) inside an intact topological bulk ($\langle W_p^{\mathrm{far}}\rangle > +0.90$) while the bare $(0,1)$ vortex remains gapped at the Caroli–de Gennes–Matricon level spacing (Caroli, de Gennes &amp; Matricon 1964) requires scaling the symmetry-closed VAP+Jastrow+Block-Krylov architecture onto $L \ge 20$ defect tori.</p>
</div>

| Defect Question | Quantitative Anchor | Epistemic Status |
| --- | --- | --- |
| **Correct infrared EFT for chiral KSL + SC** | Spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT on $M \setminus L$; $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v+m_v}\mathbf{1}_4$ | Exact EFT / TQFT framework |
| **Weak-$J_K$ vison imprint at $\kappa = 0$** | $\Phi_{\mathrm{eff}} \equiv 0 \pmod{2\pi}$ to all finite orders; bond drop `0.5249 -> 0.4839`; direct $W_{p_0}$ at $O(J_K^6)$ | Proved exact theorem & $4{,}096$-state ED |
| **Odd-parity STM doublets at $\kappa \neq 0$** | Exact $C_{2x} C_{2y} = (-1)^{N+N_e} C_{2y} C_{2x}$; Block Krylov `0.00024%` gap / `0.00234%` $Z_{\mathrm{phys}}$ error on $N=6$ | Proved symmetry theorem & `17/17` variational bound |
| **Vortex–vison binding vs. spontaneous creation** | $L = 20\text{–}33$ MF binding `-0.033` to `-0.085 K_0`, creation $\Delta F \ge +0.4058\,K_0$; $N=6$ ED $5.7\times$ vortex gap collapse | Conditional MF + exact $N=6$ ED |
| **Macroscopic $(1,1)$ zero-bias separation from $(0,1)$** | Requires $L \ge 20$ projected defect torus separating $(1,1)$ ZBP from bare $(0,1)$ CdGM gap | Open thermodynamic conjecture |

## 5. References {#references}

- Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309.
- Fradkin, E. and Shenker, S. H. (1979), *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697.
- Jackiw, R. and Rossi, P. (1981), *Zero modes of the vortex-fermion system*, Nucl. Phys. B **190**, 681–691.
- Read, N. and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Burnell, F. J. (2018), *Anyon condensation and its applications*, Annu. Rev. Condens. Matter Phys. **9**, 307–327.
- Pereira, R. G. and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432.
- Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224.
