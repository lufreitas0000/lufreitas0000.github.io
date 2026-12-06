---
id: "kslsc-projection-jastrow-and-wick-benchmarks"
title: "Exact Gutzwiller Projection, Jastrow Sign Repair, and Wick Breakdown in Small Kitaev–Superconductor Clusters"
subtitle: "Technical companion note: small-cluster diagnostic limits, Gaussian wrong-sign Kitaev bonds, two-parameter physical Jastrow repair, and Kondo–Mott breakdown of Wick factorization"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 110
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "The companion Kitaev–superconductor bilayer synthesis essay and the four-Majorana SO(4) parton representation."
conventions: "Natural units hbar = k_B = 1; ferromagnetic Kitaev Pauli exchange K_0 = |K_Pauli| = 1, electron hopping t = 1, and antiferromagnetic Kondo coupling J_K > 0."
tags:
  - "kitaev-model"
  - "gutzwiller-projection"
  - "jastrow-wavefunction"
  - "kondo-bilayer"
  - "quantum-spin-liquids"
keywords:
  - "Gutzwiller projection"
  - "Jastrow variation after projection"
  - "wrong-sign Kitaev bond"
  - "non-Gaussian Yang 2-RDM"
  - "Wick factorization breakdown"
  - "Elitzur theorem"
  - "parity projection zeros"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-fig3-projection-and-jastrow.svg"
    alt: "Four-stage projection ladder with visual indicators: unprojected mean field shows a 50/50 physical-to-mirror bar; fixed-parent PAV restores 100 percent physical weight; Gaussian VAP shows anti-aligned red spin arrows for the universal wrong-sign AFM Kitaev bond; and two-parameter physical Jastrow shows aligned green spin arrows restoring ferromagnetic order."
    caption: "Exact $D_j = +1$ projection hierarchy audited against full-flux exact diagonalization on small clusters ($N = 2, 4$, with fixed-flux benchmarks up to $N = 6$): optimizing fermionic Gaussian parents after projection still produces an unphysical antiferromagnetic Kitaev bond across the Kondo regime, which a minimal physical Jastrow factor repairs everywhere."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "A focused technical companion auditing exact D_j = +1 Gutzwiller projection, two-parameter physical Jastrow sign repair, and Kondo–Mott breakdown of Gaussian Wick factorization on small Kitaev–superconductor clusters (N <= 6), explicitly framing why exact subset-sum projection serves as a diagnostic oracle rather than a scalable thermodynamic solver."
---

<div class="seminar-callout callout-crimson" markdown="1">

**Method scope — diagnostic oracle, not a scalable bulk solver:** Exact subset-sum Gutzwiller projection and full-space exponential Jastrow evaluation are **not applicable as a general thermodynamic solver** for two-dimensional bilayers. Expanding $P_G = \prod_j \frac{1 + D_j}{2}$ generates $2^N$ parity terms prone to sign cancellation, while full physical Hilbert-space evaluation grows exponentially with system size ($N \le 6$ in practice). Its real scientific role is as a **rigorous small-cluster falsification oracle** that exposes structural flaws in Gaussian wavefunctions before investing in scalable variational Monte Carlo or tensor-network ansätze.

</div>

This technical companion collects the exact projection theorems, variational sign-repair mechanism, non-Gaussian pairing diagnostics, and finite-cluster benchmark tables summarized briefly in Section 4 of the main bilayer phenomenology essay.

## 1. Exact Structural Theorems of $D_j = +1$ Projection {#projection-theorems}

<details class="tufte-sidenote" id="sn-part5-ghosts" markdown="1">
<summary>Course link · Single-layer leakage &amp; ghosts</summary>

The single-layer proofs of the $50\%$ local leakage identity, triple-oracle Gutzwiller weights, and zero-weight parity ghosts appear in [Majorana Mean-Field Theory (Part 5)](./kmf-foundations-part5-projection-and-ghosts.html), built on the $\mathrm{SO}(4)$ kinematics of [Majorana Mean-Field Theory (Part 1)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html).

</details>

Applying the local Gutzwiller projector

$$
P_G = \prod_{j} \frac{1 + D_j}{2}
$$

to an enlarged $8N$-Majorana Gaussian state $|\Phi\rangle$ is governed by four exact operator identities:

**1. Positive-Casimir duality and $50\%$ local Gaussian leakage.** Writing $P_{-,j} = \tfrac{1 - D_j}{2}$ for the unphysical-mirror projector, the $\mathrm{SU}(2)_R$ gauge Casimir obeys $\hat{\mathbf{R}}_j^2 = \tfrac{3}{4} P_{-,j}$ identically on every site. Using spin-$\tfrac{1}{2}$ normalization for both the physical magnetization $\mathbf{m}_j = \langle \hat{\mathbf{L}}_j \rangle$ ($|\mathbf{m}_j| \le \tfrac{1}{2}$, *not* the Pauli vector $\langle \boldsymbol{\sigma}_j \rangle = 2\mathbf{m}_j$) and the gauge first moment $\mathbf{q}_j = \langle \hat{\mathbf{R}}_j \rangle$ (denoted $\mathbf{g}_j$ in Parts 3–4), any Gaussian covariance obeys

$$
\ell_j = \frac{1}{2} - 2|\mathbf{m}_j|^2 + 2|\mathbf{q}_j|^2,
$$

locking every unpolarized, gauge-neutral Gaussian parent ($\mathbf{m}_j = \mathbf{q}_j = \mathbf{0}$) to exactly $50\%$ local leakage on every site. Setting average gauge charge $\langle \hat{\mathbf{R}}_j\rangle = \mathbf{0}$ only centers the unphysical mirror without removing it.

**2. Elitzur's selection rule.** Collecting the $4 \times 4$ onsite Kitaev–electron Majorana hybridization bilinears into $\mathbf{Z}_j$, every component anticommutes with $D_j$, so bare hybridization vanishes identically in every physical state: $\langle \mathbf{Z}_j \rangle_{\mathrm{phys}} \equiv \mathbf{0}$ (Elitzur 1975).

**3. Global parity zeros.** Nonzero local physical weight ($1 - \ell_j = \tfrac{1}{2}$) does not guarantee nonzero global projection weight $w = \langle \Phi | P_G | \Phi \rangle$. Destructive parity interference drives $w \equiv 0$ identically on the uniform zero-flux periodic (PBC) four-site torus and half of the dangling-bond vacua of a six-site hexagon (Pedrocchi–Chesi–Loss 2011), requiring explicit subset-sum conditioning guards $\mathrm{cond} = w_{\mathrm{abs}} / w$ with $w_{\mathrm{abs}} = 2^{-N}\sum_S |\operatorname{Pf}(\Omega|_S)|$.

**4. Essential inter-flux mixing.** At finite $J_K$, the Kondo exchange directly mixes opposite plaquette sectors: for any $W_p = +1$ Kitaev state $|\chi_+\rangle$, perimeter spin component $\alpha$ anticommuting with $W_p$, flipped $W_p = -1$ state $|\chi_-\rangle = \sigma_j^\alpha |\chi_+\rangle$, and polarized electron spin $s_j^\alpha = +\tfrac{1}{2}$,

$$
\bigl\langle \chi_-;\, s_j^\alpha = +\tfrac{1}{2} \bigm| H_{K,j} \bigm| \chi_+;\, s_j^\alpha = +\tfrac{1}{2} \bigr\rangle = +\frac{J_K}{2}.
$$

Freezing $W_p = +1$ therefore misses substantial correlation energy across the Kondo crossover and artificially locks the flux sector.

## 2. PAV Inversions, Gaussian VAP Wrong-Sign Bond, and Jastrow Repair {#jastrow-sign-repair}

Evaluating exact physical observables on small clusters ($N = 2, 4$) exposes why Gaussian projection alone fails qualitatively in the Kondo-singlet regime:

- **Fixed-parent projection after variation (PAV) is neither optimal nor order-preserving:** Projecting converged unprojected mean-field saddles directly restores $D_j = +1$ and $\langle \mathbf{Z}_j \rangle_{\mathrm{phys}} = 0$, yet sits far above exact diagonalization and reverses unprojected phase orderings—modulated saddles that beat uniform parents unprojected collapse to near-zero fidelity under $P_G$.
- **Gaussian variation after projection (VAP) exposes a universal sign obstruction:** Re-optimizing the Gaussian parent *after* applying $P_G$ strictly improves over fixed-parent controls, yet **universally produces a negative (antiferromagnetic) Kitaev bond** $\langle \sigma_i^\alpha \sigma_j^\alpha \rangle < 0$ across the entire Kondo regime even for ferromagnetic microscopic coupling. Building strong onsite Kondo singlets out of fermionic Gaussian fluctuations leaves intersite spin correlations controlled by Pauli antisymmetry, which enforces the wrong sign.
- **Two-parameter physical exponential Jastrow repairs the sign everywhere:** Acting directly inside $\mathcal{H}_{\mathrm{phys}}$ with a physical spin-and-Kondo Jastrow factor (Capello et al. 2005),

$$
|\Psi_{\mathrm{VAP+J}}\rangle = \exp\!\bigl(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}\bigr)\, P_G |\Phi_{\mathrm{VAP}}\rangle,
$$

where $B_K = \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha \sigma_j^\alpha$ and $B_{\mathrm{Kondo}} = \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$, adds zero gauge leakage and remains strictly variational. Across every finite-cluster Kondo benchmark, this minimal Jastrow flips every wrong-sign Kitaev bond back to ferromagnetic order, recovers nearly the entire energy gap to exact diagonalization, and captures weak-coupling second-order perturbation theory cleanly at small $J_K$.

## 3. Kondo–Mott Breakdown of Gaussian Wick Factorization {#wick-breakdown}

Evaluating superconducting off-diagonal long-range order through the exact physical pair reduced density matrix (Yang 1962),

$$
C_{ij} = \bigl\langle f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger f_{j\downarrow} f_{j\uparrow} \bigr\rangle,
$$

against its Gaussian Wick factorization $C_{\mathrm{Wick}}$ reveals a severe non-Gaussian failure. In a proximity-paired layer at $J_K = 0$, Gaussian Wick holds exactly. Once local Kondo singlets pin one electron per site and suppress double occupancy ($\langle n_{j\uparrow} n_{j\downarrow}\rangle \to 0$), the true physical Yang pair eigenvalue collapses toward zero while $C_{\mathrm{Wick}}$ stays pinned near the uncorrelated $\tfrac{1}{4}$ floor—failing by orders of magnitude.

In bare attractive-Hubbard (intrinsic $U(1)$-conserving) clusters, exact diagonalization additionally switches fixed electron-number sectors across the Kondo crossover, leaving non-Gaussian doublon correlation energy beyond grand-canonical BCS parents (motivating number-projected BCS plus doublon Jastrow factors $P_{N_e}\exp(\eta_U \sum_j n_{j\uparrow} n_{j\downarrow})$ for future scalable variational Monte Carlo).

## 4. Quantitative Finite-Cluster Benchmarks ($N = 1, 2, 4, 6$) {#finite-cluster-benchmarks}

<details class="note-appendix" markdown="1">
<summary>Benchmark Table · Independent Pfaffian, Jordan–Wigner, and Full-Flux Sparse ED Cross-Checks</summary>

Independent Pfaffian subset-sum evaluators, zero-Pfaffian enlarged-Fock Jordan–Wigner projectors, and full-flux sparse exact diagonalization agree to $< 10^{-13}$ across $N = 1, 2, 4, 6$ (in ferromagnetic Pauli units $K_0 = |K_{\mathrm{Pauli}}| = 1$, $t = 1$, $\mathrm{m}K_0 = 10^{-3} K_0$; **Type A** denotes fixed proximity pairing $\Delta_0$, while **Type B** denotes intrinsic attractive-Hubbard pairing $-U_{\mathrm{SC}} \sum_j n_{j\uparrow} n_{j\downarrow}$).

| Diagnostic | Cluster & Setup | Quantitative Benchmark Result |
| --- | --- | --- |
| **Fixed-flux error** | $N = 6$ open hexagon | Freezing $W_p = +1$ misses $+0.350\,K_0/\text{site}$ at $J_K = 1.5$ and $+2.293\,K_0/\text{site}$ at $J_K = 3.0$. |
| **Fixed-parent PAV inversions** | $N = 4$ APBC torus, $J_K = 3.0$ | Type-A PAV sits $+1.546\,K_0/\text{site}$ above ED; Type-B modulated parents beating the uniform isotropic singlet saddle unprojected by $264\text{–}344\,\mathrm{m}K_0/\text{site}$ drop to fidelities $0.0000$ and $0.0509$ under $P_G$, while the uniform singlet saddle wins projected by $597\text{–}932\,\mathrm{m}K_0/\text{site}$. |
| **Gaussian VAP optimization** | $N = 2, 4$, 10-parameter symmetric parent | Strictly beats all four PAV controls on $31/33$ tested parameter points (tying on two Type-A $J_K = 0$ points); narrows the isotropic-singlet vs. axial-hybridized split to $\le 1.53 \times 10^{-4}\,K_0/\text{site}$ (Type A) and $\le 3.38 \times 10^{-4}$ (Type B) for $J_K \ge 3.0$. |
| **Universal wrong-sign bond** | $N = 4$ Type A, $J_K = 3.0$ | Gaussian VAP yields $\langle \sigma_i^\alpha \sigma_j^\alpha \rangle = -0.040$ vs. exact ED $+0.115$. |
| **Two-parameter physical Jastrow** | $N = 2, 4$ (all 33 tested points) | Strictly monotone ($E_{\mathrm{VAP+J}} \le E_{\mathrm{VAP}}$ on $33/33$ points); restores ferromagnetic bond ($+0.107$ vs. ED $+0.115$ at $N=4, J_K=3.0$); recovers $98.9\%\text{–}99.9\%$ ($N=2$) and $84.6\%\text{–}97.1\%$ ($N=4$) of ED-to-VAP gap for $J_K \ge 2.5$; at weak $J_K \in \{0.5, 1.0, 1.5\}$ on $N=4$ Type A captures $73.1\%$, $72.9\%$, and $79.3\%$ of exact 2nd-order PT ($-0.0314673\,J_K^2\,K_0/\text{site}$, total shift $85.3\%\text{–}96.7\%$). |
| **Yang 2-RDM Wick failure** | $N = 2, 4$ Type A | Exact ($< 10^{-15}$) at $J_K = 0$; once singlets form ($J_K \ge 1.5$ on $N=2$, $J_K \ge 2.5$ on $N=4$), physical $\lambda_0^{\mathrm{Yang}} = 0.0036\text{–}0.0383$ while Wick retains the $\tfrac{1}{4}$ floor, failing by $550\%\text{–}9{,}826\%$ in relative Frobenius norm. |
| **Type-B charge switching & Hartree+Fock omission** | $N = 4$ bare Hubbard / $N = 2$ dimer | Exact $N=4$ Type-B ED switches $N_e = 6 \to 4$ by $J_K = 3.0$, leaving $0.075\text{–}0.101\,K_0/\text{site}$ of non-Gaussian doublon energy at $J_K = 0$. Cooper-only unprojected scoring omits $89.8\%\text{–}94.8\%$ of exact Hartree+Fock quartic energy on a weakly paired dimer ($50\%/50\%$ on a maximally paired half-filled site). |

</details>

## References

- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.
- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982.
- Capello, M., Becca, F., Fabrizio, M., Sorella, S., and Tosatti, E. (2005), *Variational description of Mott insulators*, Phys. Rev. Lett. **94**, 026406.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414.

---

**Return to parent essay:** [Kitaev–Superconductor Bilayers: Phenomenology, Spin-Bundle EFT, and the Physical Projection Foundation](./kslsc-phenomenology-eft-and-projection-foundation.html#physical-projection) · [Majorana Mean-Field Theory (Part 5): Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html).
