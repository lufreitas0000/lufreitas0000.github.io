---
id: "microscopic-qsl-sc-kondo-coupling"
sequence_total: 4
sequence_index: 4
sequence_title: "From Correlated Electrons to Spins"
sequence_group: "microscopic-spin-models"
topic_code: "MIC-104"
track_id: "microscopic-derivations"
title: "Interlayer Spin Liquid–Superconductor Kondo Coupling"
subtitle: "Exact Schrieffer–Wolff derivation of interfacial dipolar spin exchange, multipolar rank-3 octupole dominance, and superconducting gap suppression across Mott-insulator / $s$-wave superconductor boundaries"
order: 40
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Single-electron $t_{2g}$ angular momentum $\\mathbf{L} = -\\mathbf{l}$ ($\\hbar = 1$) with physical atomic spin–orbit coupling $H_{\\mathrm{SOC}} = -\\lambda_{\\mathrm{SOC}}\\,\\mathbf{l}\\cdot\\mathbf{S}$ ($\\lambda_{\\mathrm{SOC}} > 0$). Surface hybridization $\\hat{H}_V = \\sum_{m,\\sigma} V u_m (d_{m\\sigma}^\\dagger f_\\sigma + \\mathrm{h.c.})$ into $(d_{yz}, d_{xz}, d_{xy})$ with unit vector $|\\hat{\\mathbf{u}}| = 1$. Bilinear Kondo tensor normalized as $H_K = \\sum_{a,b} J_K^{ab} S_{\\mathrm{eff}}^a s_f^b$ ($\\hat{\\mathbf{s}}_f = \\frac{1}{2} f^\\dagger \\boldsymbol{\\sigma} f$), matching $H_K = 2 J_K \\sum \\mathbf{S}\\cdot\\mathbf{s}$ at isotropic Heisenberg limit when $J_K^{ab} = 2 J_K \\delta_{ab}$. Kanamori $d^4$ and $d^2$ multiplet gaps share $\\Delta_{^3P} = U - 3J_H - \\Delta$, $\\Delta_{^1D} = \\Delta_{^3P} + 2J_H$, $\\Delta_{^1S} = \\Delta_{^3P} + 5J_H$."
tags:
  - "interlayer-kondo"
  - "schrieffer-wolff"
  - "qsl-superconductor"
  - "multipolar-kondo"
  - "kanamori-multiplets"
keywords:
  - "QSL-superconductor Kondo coupling"
  - "Schrieffer-Wolff interface derivation"
  - "Hund easy-axis Kondo anisotropy"
  - "spin-3/2 octupole Kondo"
  - "BCS Yosida susceptibility"
related_modules:
  - "microscopic-spin-half-derivation"
  - "microscopic-spin-three-halves-quartets-and-materials"
  - "qsl-sc-problem-statement-and-geometries"
  - "qsl-sc-bilayer-bulk-phases"
source_links:
  - label: "Coleman, Miranda & Tsvelik (1994), Phys. Rev. B 49, 8955"
    url: "https://arxiv.org/abs/cond-mat/9305017"
  - label: "Seifert, Meng & Vojta (2018), Phys. Rev. B 97, 085118"
    url: "https://arxiv.org/abs/1710.09381"
  - label: "Aasen et al. (2020), Phys. Rev. X 10, 031014"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "de Farias et al. (2020), Phys. Rev. B 102, 075110"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Kishony & Berg (2021), Phys. Rev. B 104, 235118"
    url: "https://arxiv.org/abs/2108.07722"
figures:
  - src: "../../assets/img/seminars/mic-104-interfacial-kondo-geometry.svg"
    alt: "Vector schematic of interfacial t2g-to-s electron tunneling between a Mott-insulating Kitaev layer and an s-wave superconductor, branching in parallel into the d^5 axial Kondo tensor and the d^1 dipole-cancelled multipolar Kondo channels."
    caption: "Second-order Schrieffer–Wolff projection of local $t_{2g}$–$s$ interfacial tunneling ($\\mathbf{V} = V\\hat{\\mathbf{u}}$) branching in parallel by $t_{2g}$ occupancy: for $d^5$ ($j_{\\mathrm{eff}} = 1/2$) doublets, virtual $d^6 f^0$ and $d^4 f^2$ paths generate the rotated positive-definite axial Kondo tensor $(J'_K)^{ab}$; for $d^1$ ($j_{\\mathrm{eff}} = 3/2$) quartets, bare magnetic dipoles vanish identically ($P_{3/2}(2\\mathbf{S} + \\mathbf{L})P_{3/2} = P_{3/2}(2\\mathbf{S} - \\mathbf{l})P_{3/2} = \\mathbf{0}$ under $\\mathbf{L} = -\\mathbf{l}$) and virtual $d^0 f^2$ and $d^2 f^0$ paths yield quadrupole–density ($g_Q$), rank-1 dipole ($J_{\\mathrm{dip}}^{ab}$), and dominant rank-3 octupole ($\\hat{H}_{\\mathrm{oct}}$) exchange."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/md-m4-d5-vs-d1-kondo-anisotropy-and-octupoles.png"
    alt: "Two-panel quantitative plot comparing Hund-ratio trends of d5 dipolar and d1 multipolar Kondo couplings alongside octupole dominance and BCS Yosida suppression."
    caption: "Hund-ratio ($J_H/U$) evolution of normalized $d^5$ and $d^1$ interfacial couplings evaluated at $U = 4.0\\text{ eV}$, $\\Delta = 1.5\\text{ eV}$, and $V = 0.2\\text{ eV}$ (vertical axis in $\\mathrm{eV}^{-1}$): (a) exact $d^5$ axial couplings $J_\\parallel/V^2$ and $J_\\perp/V^2$ alongside $d^1$ quadrupole $g_Q/V^2$ and sign-reversing dipole $J_{\\mathrm{dip}}^\\parallel/V^2$, with open circular $28$-state Fock oracle markers verifying the $d^5$ longitudinal branch $J_\\parallel/V^2$ (all $d^5$ and $d^1$ branches match their $28$-state Fock oracles to $< 2\\times 10^{-8}$); (b) quartet rank-3 octupole Frobenius share rising from $70.0\\%$ to $96.9\\%$, paired with bulk $s$-wave BCS Yosida suppression $Y(T/\\Delta_s)$ (inset)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Deriving the microscopic interlayer Kondo coupling between a Mott-insulating Kitaev spin liquid and an adjacent $s$-wave superconductor via exact 28-state Kanamori–SOC Schrieffer–Wolff projection for both $t_{2g}^5$ ($j_{\\mathrm{eff}}=1/2$) doublets and $t_{2g}^1$ ($j_{\\mathrm{eff}}=3/2$) quartets."
glossary_terms:
  - "schrieffer-wolff"
  - "octupolar-kondo"
  - "gamma8-quartet"
  - "mzm-cdgm"
  - "z2-vison"
  - "low-energy-projection"
  - "mott-insulators-local-moments"
  - "spherical-tensor-multipoles"
  - "hubbard-kanamori-multiplets"
  - "tp-isomorphism-spin-orbit"
---

Imagine lowering a clean $s$-wave metallic electrode onto a strongly spin–orbit-coupled Mott insulator described by $\hat{H} = \hat{H}_{\mathrm{Mott}} + \hat{H}_{\mathrm{SC}} + \hat{H}_V$: bulk charge excitations across the Mott gap remain frozen at low temperature, yet virtual electrons still tunnel fleetingly back and forth across the boundary via $\hat{H}_V$ (MIC-104-F01). Whenever a conduction electron visits the insulating orbital manifold and returns—or an orbital electron hops briefly into the metal—the spin–orbit-entangled wavefunction on the correlated ion acts like a coherent quantum filter.

<details class="tufte-sidenote" id="sn-mic104-mott-moments" markdown="1">
<summary>Wiki · Mott insulators &amp; local moments</summary>

At energies far below the Mott charge gap $\Delta$, real charge transfer freezes out and boundary hybridization couples itinerant carriers strictly to the finite-dimensional local moment algebra of the insulating layer. <span class="glossary-wiki-planned" data-glossary-term="mott-insulators-local-moments" data-wiki-slug="mott-insulators-local-moments">Concept Wiki note planned</span>

</details>

Rather than inserting an isotropic exchange $H_K = 2J_K \sum_i \mathbf{S}_i \cdot \mathbf{s}_i$ by hand, exact 28-state Fock-space Schrieffer–Wolff reduction at order $V^2$ reveals two starkly distinct universality classes: $t_{2g}^5$ ($j_{\mathrm{eff}} = 1/2$) doublets yield a strictly positive-definite axial Kondo tensor once rotated around the surface tunneling axis, whereas $t_{2g}^1$ ($j_{\mathrm{eff}} = 3/2$) quartets cancel their bare magnetic dipole and lock over $70\%$ of their interfacial spin weight into rank-3 octupoles that challenge $\mathbb{Z}_2$ flux neutrality.

## 1. Interfacial Tunneling Geometry and Kanamori Virtual Pathways {#tunneling-geometry-and-multiplets}

Model a single boundary site as three localized $t_{2g}$ orbitals $(d_{yz}, d_{xz}, d_{xy})$ coupled to an $s$-like metallic orbital $f_\sigma$ from the proximate superconductor via real single-particle hybridization $\hat{H}_V = \sum_{m, \sigma} V u_m (d_{m\sigma}^\dagger f_\sigma + \mathrm{h.c.})$, where $|\hat{\mathbf{u}}| = 1$ encodes the local surface orbital overlap [Exact]. Two crystal surface orientations bracket typical heterostructure geometries: an apical $[001]$ contact pointing purely into $d_{xy}$ fixes $\hat{\mathbf{u}} = (0,0,1)$, whereas a $C_{3v}$-symmetric $[111]$ honeycomb interface weights all three orbitals equally along $\hat{\mathbf{u}} = \frac{1}{\sqrt{3}}(1,1,1)$.

<details class="tufte-sidenote" id="sn-mic104-low-energy-projection" markdown="1">
<summary>Wiki · Low-energy projection &amp; realizability</summary>

Projecting local tunneling operators into the spin–orbit-entangled $j_{\mathrm{eff}} = 1/2$ or $3/2$ ground manifold determines which interfacial spin and multipolar Kondo couplings are microscopically realizable versus forbidden. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

Because total on-site electron number is conserved at $N = n_d + n_f$, exact second-order Schrieffer–Wolff perturbation theory closes within a compact $28$-dimensional Fock sector for both shells: for five $t_{2g}$ electrons paired with one conduction carrier ($N = 6$), virtual transitions visit $d^6 f^0$ ($1$ singlet) and $d^4 f^2$ ($15$ states splitting into $^3P$, $^1D$, and $^1S$ Kanamori multiplets); for one $t_{2g}$ electron paired with one conduction carrier ($N = 2$), the intermediate space symmetrically mirrors those dimensions into $d^0 f^2$ ($1$ singlet) and $d^2 f^0$ ($9 + 5 + 1$ multiplets) [Exact]. Defining the lowest one-electron charge-transfer gap as $\Delta$—explicitly $\Delta_+ = E(d^6 f^0) - E_0(d^5 f^1)$ for doublets and $\Delta_0 = E(d^0 f^2) - E_0(d^1 f^1)$ for quartets—all three opposite-direction multiplet denominators take their analytic closed forms in the intermediate-SOC regime $V^2/\Delta \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll J_H, \Delta$ (where SOC breaks the $t_{2g}$ ground vs. excited multiplet well above hybridization while staying negligible inside the $d^4$/$d^2$ charge sector): $\Delta_{^3P} = U - 3J_H - \Delta$, $\Delta_{^1D} = \Delta_{^3P} + 2J_H$, and $\Delta_{^1S} = \Delta_{^3P} + 5J_H$.

<details class="tufte-sidenote" id="sn-mic104-schrieffer-wolff" markdown="1">
<summary>Wiki · Schrieffer–Wolff interface reduction</summary>

Canonical unitary elimination of the $d^6 f^0 / d^4 f^2$ or $d^0 f^2 / d^2 f^0$ charge-transfer blocks generates the exact $\mathcal{O}(V^2)$ interfacial Kondo Hamiltonian directly from microscopic tunneling amplitudes. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

<details class="tufte-sidenote" id="sn-mic104-kanamori-multiplets" markdown="1">
<summary>Wiki · Hubbard–Kanamori charge multiplets</summary>

The identical $1 + 9 + 5$ splitting of two-hole ($d^4$) and two-electron ($d^2$) virtual multiplets into $^3P$, $^1D$, and $^1S$ sectors drives both the $d^5$ easy-axis Kondo splitting and the $d^1$ dipole sign reversal as $J_H/U$ increases. <span class="glossary-wiki-planned" data-glossary-term="hubbard-kanamori-multiplets" data-wiki-slug="hubbard-kanamori-multiplets">Concept Wiki note planned</span>

</details>

## 2. Exact $t_{2g}^5$ ($j_{\mathrm{eff}} = 1/2$) Axial Kondo Tensor and Unification {#doublet-axial-kondo}

At first sight, projecting $\hat{H}_V$ onto the $j_{\mathrm{eff}} = 1/2$ Kramers doublet looks dangerously frustrated along perpendicular spin axes. Because the orbital-triplet hybridization $\hat{\mathbf{u}}$ locks spin and orbital parity asymmetrically along and transverse to $\hat{\mathbf{u}}$, the bare unrotated second-order effective Hamiltonian $H_K^{(1/2)} = \sum_{a,b} J_K^{ab} S_{\mathrm{eff}}^a s_f^b$ carries a ferromagnetic transverse sign:

$$
J_K^{ab} = J_\parallel u_a u_b - J_\perp (\delta_{ab} - u_a u_b).
$$

However, a global spin $\pi$-rotation $R_{\hat{\mathbf{u}}}(\pi)$ applied uniformly to the substrate $f_\sigma$ band flips both spin components orthogonal to $\hat{\mathbf{u}}$ while keeping $\mathbf{s}_f \cdot \hat{\mathbf{u}}$ and the $s$-wave Cooper pair operator $f_\uparrow f_\downarrow$ invariant [Exact]. After this $s$-wave-preserving gauge choice, every axis turns antiferromagnetic and the interfacial exchange becomes strictly positive definite across all $\hat{\mathbf{u}}$:

$$
(J'_K)^{ab} = J_\perp \delta_{ab} + (J_\parallel - J_\perp) u_a u_b,
$$

with closed-form Kanamori–multiplet rational coefficients matching the non-perturbative 28-state $N = 6$ Fock oracle to better than $2 \times 10^{-8}$ (the leading $\mathcal{O}(V^4)$ correction at our finite test hybridization $V$; MIC-104-F02, panel a):

$$
\begin{aligned}
\frac{J_\parallel}{V^2}
&= \frac{2}{3\Delta_+} + \frac{2}{3\Delta_{^3P}}
  - \frac{2}{9\Delta_{^1D}} + \frac{2}{9\Delta_{^1S}}, \\[4pt]
\frac{J_\perp}{V^2}
&= \frac{2}{3\Delta_+}
  + \frac{4}{9\Delta_{^1D}} + \frac{2}{9\Delta_{^1S}}.
\end{aligned}
$$

Subtracting the two components reveals an exact Hund-driven easy-axis anisotropy strictly along the tunneling vector:

$$
\frac{J_\parallel - J_\perp}{V^2} = \frac{4 J_H}{3\,\Delta_{^3P}\,\Delta_{^1D}} > 0.
$$

Two physical consequences follow immediately for $d^5$ heterostructures. First, at vanishing Hund exchange ($J_H = 0$), the splitting vanishes identically and $J'_K$ collapses to the pure isotropic Heisenberg form $\frac{2 V^2}{3}(\Delta_+^{-1} + (U - \Delta_+)^{-1})\,\delta_{ab}$. Second, because a single spin-$1/2$ operator $S_{\mathrm{eff}}^a$ anticommutes with two of the three adjacent plaquette operators $W_p$, $H_K^{(1/2)}$ flips a pair of $\mathbb{Z}_2$ visons at linear order in $\hat{H}_K$; because the zero-flux ground manifold is gapped by $\Delta_{2v} > 0$, the leading *flux-conserving* effective energy shift enters at second order $\mathcal{O}(J_K^2 / \Delta_{2v})$ whenever hybridization stays subcritical (Seifert, Meng, and Vojta 2018; Aasen *et al.* 2020).

## 3. Exact $t_{2g}^1$ ($j_{\mathrm{eff}} = 3/2$) Multipolar Kondo and Octupole Dominance {#quartet-multipolar-kondo}

Switching to a $t_{2g}^1$ quartet completely reshuffles the interfacial operator content. Because $\mathbf{L} = -\mathbf{l}$ inside the $t_{2g}$ shell, the projected bare magnetic dipole operator vanishes identically inside the $j_{\mathrm{eff}} = 3/2$ subspace ($P_{3/2}(2\mathbf{S} + \mathbf{L})P_{3/2} = P_{3/2}(2\mathbf{S} - \mathbf{l})P_{3/2} = 0$), so charge fluctuations generate three competing multipolar channels at second order:

$$
\begin{aligned}
H_K^{(3/2)}
&= g_Q \hat{O}_{\hat{\mathbf{u}}} n_f
  + \sum_{a,b} J_{\mathrm{dip}}^{ab} j_a s_f^b
  + \hat{H}_{\mathrm{oct}},
\end{aligned}
$$

where $\hat{O}_{\hat{\mathbf{u}}} = (\mathbf{j}\cdot\hat{\mathbf{u}})^2 - \frac{5}{4}$ is the axial electric quadrupole ($\operatorname{Tr}_{j=3/2} \hat{O}_{\hat{\mathbf{u}}}^2 = 4$), $j_a$ are the rank-1 quartet pseudospin matrices (normalized to $\operatorname{Tr}_{j=3/2} j_a^2 = 5$, in contrast to spin-$1/2$ $\operatorname{Tr}(S_{\mathrm{eff}}^a)^2 = \frac{1}{2}$), and $\hat{H}_{\mathrm{oct}}$ spans the orthogonal rank-3 spin-octupole exchange tensor [Exact]. Unlike the $d^5$ doublet, exact 28-state Fock diagonalization establishes three subtle multipolar features (MIC-104-F02):

1. **Quadrupole–density coupling tracks particle–hole asymmetry:**
   $$
   \begin{aligned}
   \frac{g_Q}{V^2}
   &= \frac{1}{6\Delta_0} - \frac{1}{4\Delta_{^3P}} \\
   &\quad + \frac{1}{36\Delta_{^1D}} + \frac{1}{18\Delta_{^1S}}.
   \end{aligned}
   $$
   At vanishing Hund coupling ($J_H = 0$) and particle–hole symmetry ($\Delta_0 = U/2 = \Delta_{^3P}$), the four rational coefficients cancel ($1/6 - 1/4 + 1/36 + 1/18 = 0$), rendering pure quadrupolar charge coupling identically zero. For typical oxide gaps ($U = 4.0\text{ eV}$, $\Delta_0 = 1.5\text{ eV}$, $J_H > 0$), $g_Q$ turns negative and couples directly to substrate local density fluctuations $n_f$. Note that for a $[111]$ surface ($\hat{\mathbf{u}} = \frac{1}{\sqrt{3}}(1,1,1)$), $\hat{O}_{[111]}$ distributes equally across $(O^{xy}, O^{yz}, O^{zx})$ without any geometric factor beyond $\frac{1}{\sqrt{3}}$ [Exact].

2. **Rank-1 dipole exchange can invert sign under Hund coupling:**
   $$
   \begin{aligned}
   \frac{J_{\mathrm{dip}}^\parallel}{V^2}
   &= \frac{2}{15\Delta_0} - \frac{4}{15\Delta_{^3P}} \\
   &\quad + \frac{16}{45\Delta_{^1D}} + \frac{2}{45\Delta_{^1S}}, \\[6pt]
   \frac{J_{\mathrm{dip}}^\perp}{V^2}
   &= \frac{4}{15\Delta_0} - \frac{1}{5\Delta_{^3P}} \\
   &\quad + \frac{17}{45\Delta_{^1D}} + \frac{4}{45\Delta_{^1S}}.
   \end{aligned}
   $$
   Unlike the positive-definite $d^5$ longitudinal coupling, the competing $-4/(15\Delta_{^3P})$ intermediate-triplet sign drives $J_{\mathrm{dip}}^\parallel$ through zero and flips it ferromagnetic at $J_H / U \gtrsim 0.13$ (for $U = 4.0\text{ eV}$, $\Delta_0 = 1.5\text{ eV}$), marking a genuine regime inversion compared to spin-$1/2$ doublets [Exact].

3. **Rank-3 octupoles dominate interfacial spin exchange and hazard gauge neutrality:** Measuring the trace-norm-squared Frobenius weight $\sum_b \operatorname{Tr}(H_{\mathrm{spin}}^2)$ inside the $8$-state quartet $\otimes$ $f$-spin manifold shows that rank-3 octupoles carry exactly $70.0\%$ ($7/10$) of the interfacial spin coupling already at $J_H = 0$, climbing to **$90.1\%$** at $J_H / U = 0.125$ and peaking near **$96.9\%$** around $J_H / U \approx 0.155$ (MIC-104-F02, panel b) [Exact]. Consequently, an exact operator-rank classification confirms that generic rank-3 octupoles break into flux-flipping channels that hybridize distinct Majorana species ($\eta, \theta$) in a $d^1$ quadrupolar Kitaev bilayer (de Farias *et al.* 2020) [Exact algebraic classification], while whether realistic ligand interference can fine-tune out those flux-violating octupole entries remains an open question [Conjecture].

<details class="tufte-sidenote" id="sn-mic104-octupolar-kondo" markdown="1">
<summary>Wiki · Octupolar Kondo &amp; odd-frequency pairing</summary>

Time-reversal-odd rank-3 octupole coupling between a quadrupolar spin liquid and itinerant electrons can induce odd-frequency spin-triplet superconducting correlations $F(\mathrm{i}\omega_n) = -F(-\mathrm{i}\omega_n)$ when gauge-neutrality constraints hold. <span class="glossary-wiki-planned" data-glossary-term="octupolar-kondo" data-wiki-slug="octupolar-kondo-and-odd-frequency-pairing">Concept Wiki note planned</span>

</details>

## 4. Superconducting Gap Suppression and Subgap Bridges {#bcs-gap-and-subgap}

Once the microscopic interfacial Hamiltonian $H_K$ is fixed by lattice chemistry, does Kondo screening survive superconductivity in the adjacent lead? Within clean weak-coupling BCS theory, singlet Cooper pairing opens an isotropic spectral gap $\Delta_s$ around the Fermi energy and suppresses the bulk electronic spin susceptibility exponentially via the Yosida function (MIC-104-F02, panel b inset):

$$
\begin{aligned}
Y\!\left(\frac{T}{\Delta_s}\right)
= \frac{\chi_s(T)}{\chi_N}
&= \int_0^\infty \frac{d\xi}{2 k_B T}\,
  \operatorname{sech}^2\!\left(\frac{\sqrt{\xi^2 + \Delta_s^2}}{2 k_B T}\right) \\[4pt]
&\xrightarrow{T \ll \Delta_s} 0.
\end{aligned}
$$

Thus, in the weak-coupling regime $T_K \ll \Delta_s$, bulk metallic particle–hole spin flips freeze out exponentially below $T < \Delta_s$, leaving the Kitaev layer perturbed primarily by virtual superexchange renormalizations and induced pair-hopping unless one of three physical bridges reopens low-energy spectral weight: strong Kondo coupling $T_K \gtrsim \Delta_s$ driving local Yu–Shiba–Rusinov singlets (Aasen *et al.* 2020), finite Majorana–fermion tunneling or Rashba spin–orbit terms across an odd-parity / nodal superconductor (Seifert, Meng, and Vojta 2018; Kishony and Berg 2021), or magnetic vortices and domain walls binding localized Caroli–de Gennes–Matricon subgap cores (Aasen *et al.* 2020; Coleman, Miranda, and Tsvelik 1994). These microscopic couplings and gap-suppression thresholds set the parameter baseline for the macroscopic bilayer phase diagrams studied in the Spin Liquid–Superconductor Hybrids track [Framework synthesis].

## 5. Epistemic Summary and Exact Verification Matrix {#epistemic-summary}

| Claim in this module | Epistemic status | Independent check / oracle |
| :--- | :--- | :--- |
| $(J'_K)^{ab}$ exact tensor & $(J_\parallel - J_\perp) = 4 J_H V^2 / (3\Delta_{^3P}\Delta_{^1D})$ for $d^5$ | `[Exact]` | Matched 28-state $N=6$ Fock SW oracle to $< 2 \times 10^{-8}$ ($\mathcal{O}(V^4)$ residual) on $[001]$ & $C_{3v}$ $[111]$ |
| $g_Q$, $J_{\mathrm{dip}}$, PH zero at $J_H=0$, and $J_{\mathrm{dip}}^\parallel$ sign flip for $d^1$ | `[Exact]` | Matched 28-state $N=2$ Fock SW oracle to $< 10^{-8}$ across axes |
| $70.0\% \to 90.1\% \to 96.9\%$ rank-3 octupole share ($U=4.0, \Delta=1.5$) | `[Exact numerical sweep]` | Frobenius projection within exact $8$-state quartet $\otimes$ $f$-spin eigenspace |
| Box-1/2 operator-rank classification of generic $d^1$ $\hat{H}_{\mathrm{oct}}$ vs. $O^{xy}$ gauge neutrality | `[Exact classification]` / `[Conjecture]` on fine-tuning | Operator-rank counting against the de Farias *et al.* (2020) gauge-neutrality condition |
| BCS Yosida freeze vs. subgap/vortex Majorana stabilization | `[Framework synthesis]` | Analytical Yosida quadrature + bilayer phase criteria |

## 6. References {#references}

- Coleman, P., Miranda, E., and Tsvelik, A. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955, [arXiv:cond-mat/9305017](https://arxiv.org/abs/cond-mat/9305017).
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118, [arXiv:1710.09381](https://arxiv.org/abs/1710.09381).
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014, [arXiv:2002.01944](https://arxiv.org/abs/2002.01944).
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110, [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor-Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118, [arXiv:2108.07722](https://arxiv.org/abs/2108.07722).
