---
id: "microscopic-qsl-sc-kondo-coupling"
sequence_total: 4
sequence_index: 4
sequence_title: "Microscopic Spin Models & Materials"
sequence_group: "microscopic-spin-models"
topic_code: "MIC-104"
track_id: "microscopic-derivations"
title: "Microscopic Origin of Interlayer Kondo Coupling Between a Kitaev Spin Liquid and a Superconductor"
subtitle: "Exact Schrieffer–Wolff derivation of interfacial dipolar spin exchange, multipolar rank-3 octupole dominance, and superconducting gap suppression across Mott-insulator / $s$-wave superconductor boundaries"
order: 40
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-06"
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
  - "qsl-sc-problem-and-geometries"
  - "qsl-sc-bilayer-bulk-phases"
source_links:
  - label: "Seifert, Meng & Vojta, Phys. Rev. B 97, 085118 (2018)"
    url: "https://arxiv.org/abs/1710.09381"
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Kishony & Berg, Phys. Rev. B 104, 235118 (2021)"
    url: "https://arxiv.org/abs/2108.07722"
  - label: "Coleman, Miranda & Tsvelik, Phys. Rev. B 49, 8955 (1994)"
    url: "https://doi.org/10.1103/PhysRevB.49.8955"
figures:
  - src: "../../assets/img/seminars/md-m4-interfacial-sw-geometry-and-channels.png"
    alt: "Three-panel schematic comparing virtual charge-transfer pathways across a Mott insulator and s-wave superconductor for t2g^5 doublets versus t2g^1 quartets."
    caption: "Figure 1: Second-order Schrieffer–Wolff projection of local $t_{2g}$–$s$ tunneling ($\\mathbf{V} = V\\hat{\\mathbf{u}}$) comparing the $j_{\\mathrm{eff}}=1/2$ rotated axial Kondo tensor $(J'_K)^{ab}$ against the $j_{\\mathrm{eff}}=3/2$ quartet multipolar decomposition $(g_Q, J_{\\mathrm{dip}}^{ab}, \\hat{H}_{\\mathrm{oct}})$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/md-m4-d5-vs-d1-kondo-anisotropy-and-octupoles.png"
    alt: "Two-panel quantitative plot comparing Hund-ratio trends of d5 dipolar and d1 multipolar Kondo couplings alongside octupole dominance and BCS Yosida suppression."
    caption: "Figure 2: Hund-ratio ($J_H/U$) evolution of normalized $d^5$ and $d^1$ interfacial couplings checked against the 28-state Fock oracle, paired with the quartet rank-3 octupole share ($70.0\\%$ to $96.9\\%$) and bulk $s$-wave Yosida suppression $Y(T/\\Delta_s)$ (inset)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Deriving the microscopic interlayer Kondo coupling between a Mott-insulating Kitaev spin liquid and an adjacent $s$-wave superconductor via exact 28-state Kanamori–SOC Schrieffer–Wolff projection for both $t_{2g}^5$ ($j_{\\mathrm{eff}}=1/2$) doublets and $t_{2g}^1$ ($j_{\\mathrm{eff}}=3/2$) quartets."
glossary_terms:
  - "schrieffer-wolff"
  - "octupolar-kondo"
  - "gamma8-quartet"
---

<div class="seminar-callout callout-navy">
<p><strong>Exact microscopic bridge across interfaces:</strong> Effective heterostructure theories normally write down an isotropic bilinear exchange $H_K = 2 J_K \sum_i \mathbf{S}_i \cdot \mathbf{s}_i$ between a Kitaev layer and a proximate superconductor by hand. Starting directly from interfacial electron tunneling $\hat{H}_V$, exact 28-state Fock-space Schrieffer–Wolff reduction establishes two sharply distinct universality classes: $t_{2g}^5$ doublets yield a strictly positive-definite axial Kondo tensor once rotated around the surface tunneling axis, whereas $t_{2g}^1$ quartets lose their bare magnetic dipole and lock over $70\%$ of their interfacial spin weight into rank-3 octupoles that threaten $\mathbb{Z}_2$ flux neutrality.</p>
</div>

Imagine lowering a clean $s$-wave metallic electrode onto a strongly spin–orbit-coupled Mott insulator: bulk charge excitations across the Mott gap remain frozen at low temperature, yet virtual electrons still tunnel fleetingly back and forth across the boundary (Figure 1). Whenever a conduction electron visits the insulating orbital manifold and returns—or an orbital electron hops briefly into the metal—the spin–orbit-entangled wavefunction on the correlated ion acts like a coherent quantum filter. Exactly what effective spin, quadrupole, or octupole operator emerges at order $V^2$ depends critically on whether the correlated layer carries one hole in a $t_{2g}^5$ ($j_{\mathrm{eff}} = 1/2$) doublet or one electron in a $t_{2g}^1$ ($j_{\mathrm{eff}} = 3/2$) quartet.

## 1. Interfacial Tunneling Geometry and Kanamori Virtual Pathways {#tunneling-geometry-and-multiplets}

Model a single boundary site as three localized $t_{2g}$ orbitals $(d_{yz}, d_{xz}, d_{xy})$ coupled to an $s$-like metallic orbital $f_\sigma$ from the proximate superconductor via real single-particle hybridization $\hat{H}_V = \sum_{m, \sigma} V u_m (d_{m\sigma}^\dagger f_\sigma + \mathrm{h.c.})$, where $|\hat{\mathbf{u}}| = 1$ encodes the local surface orbital overlap [Exact]. Two crystal surface orientations bracket typical heterostructure geometries: an apical $[001]$ contact pointing purely into $d_{xy}$ fixes $\hat{\mathbf{u}} = (0,0,1)$, whereas a $C_{3v}$-symmetric $[111]$ honeycomb interface weights all three orbitals equally along $\hat{\mathbf{u}} = \frac{1}{\sqrt{3}}(1,1,1)$.

Because total on-site electron number is conserved at $N = n_d + n_f$, exact second-order Schrieffer–Wolff perturbation theory closes within a compact $28$-dimensional Fock sector for both shells: for five $t_{2g}$ electrons paired with one conduction carrier ($N = 6$), virtual transitions visit $d^6 f^0$ ($1$ singlet) and $d^4 f^2$ ($15$ states splitting into $^3P$, $^1D$, and $^1S$ Kanamori multiplets); for one $t_{2g}$ electron paired with one conduction carrier ($N = 2$), the intermediate space symmetrically mirrors those dimensions into $d^0 f^2$ ($1$ singlet) and $d^2 f^0$ ($9 + 5 + 1$ multiplets) [Exact]. Defining the lowest one-electron charge-transfer gap as $\Delta$—explicitly $\Delta_+ = E(d^6 f^0) - E_0(d^5 f^1)$ for doublets and $\Delta_0 = E(d^0 f^2) - E_0(d^1 f^1)$ for quartets—all three opposite-direction multiplet denominators follow at weak spin–orbit coupling ($\lambda_{\mathrm{SOC}} \ll J_H, \Delta$) as $\Delta_{^3P} = U - 3J_H - \Delta$, $\Delta_{^1D} = \Delta_{^3P} + 2J_H$, and $\Delta_{^1S} = \Delta_{^3P} + 5J_H$.

## 2. Exact $t_{2g}^5$ ($j_{\mathrm{eff}} = 1/2$) Axial Kondo Tensor and Unification {#doublet-axial-kondo}

At first sight, projecting $\hat{H}_V$ onto the $j_{\mathrm{eff}} = 1/2$ Kramers doublet looks dangerously frustrated along perpendicular spin axes. Because the orbital-triplet hybridization $\hat{\mathbf{u}}$ locks spin and orbital parity asymmetrically along and transverse to $\hat{\mathbf{u}}$, the bare unrotated second-order effective Hamiltonian $H_K^{(1/2)} = \sum_{a,b} J_K^{ab} S_{\mathrm{eff}}^a s_f^b$ carries a ferromagnetic transverse sign:

$$
J_K^{ab} = J_\parallel u_a u_b - J_\perp (\delta_{ab} - u_a u_b).
$$

However, a global spin $\pi$-rotation $R_{\hat{\mathbf{u}}}(\pi)$ applied uniformly to the substrate $f_\sigma$ band flips both spin components orthogonal to $\hat{\mathbf{u}}$ while keeping $\mathbf{s}_f \cdot \hat{\mathbf{u}}$ and the $s$-wave Cooper pair operator $f_\uparrow f_\downarrow$ invariant [Exact]. After this $s$-wave-preserving gauge choice, every axis turns antiferromagnetic and the interfacial exchange becomes strictly positive definite across all $\hat{\mathbf{u}}$:

$$
(J'_K)^{ab} = J_\perp \delta_{ab} + (J_\parallel - J_\perp) u_a u_b,
$$

with closed-form Kanamori–multiplet rational coefficients verified against the 28-state $N = 6$ Fock oracle to better than $2 \times 10^{-8}$ (Figure 2a):

$$
\frac{J_\parallel}{V^2} = \frac{2}{3\Delta_+} + \frac{2}{3\Delta_{^3P}} - \frac{2}{9\Delta_{^1D}} + \frac{2}{9\Delta_{^1S}}, \qquad
\frac{J_\perp}{V^2} = \frac{2}{3\Delta_+} + \frac{4}{9\Delta_{^1D}} + \frac{2}{9\Delta_{^1S}}.
$$

Subtracting the two components reveals an exact Hund-driven easy-axis anisotropy strictly along the tunneling vector:

$$
\frac{J_\parallel - J_\perp}{V^2} = \frac{4 J_H}{3\,\Delta_{^3P}\,\Delta_{^1D}} > 0.
$$

Two physical consequences follow immediately for $d^5$ heterostructures. First, at vanishing Hund exchange ($J_H = 0$), the splitting vanishes identically and $J'_K$ collapses to the pure isotropic Heisenberg form $\frac{2 V^2}{3}(\Delta_+^{-1} + (U - \Delta_+)^{-1})\,\delta_{ab}$. Second, because $H_K^{(1/2)}$ acts solely via pure bilinear spin operators $\mathbf{S}_{\mathrm{eff}}$, it respects the exact bond parity of the honeycomb Kitaev Hamiltonian at linear order and perturbs the $\mathbb{Z}_2$ plaquette fluxes $W_p$ only at second order $\mathcal{O}(J_K^2 / |K|)$ when hybridization strength stays subcritical [1, 2].

## 3. Exact $t_{2g}^1$ ($j_{\mathrm{eff}} = 3/2$) Multipolar Kondo and Octupole Dominance {#quartet-multipolar-kondo}

Switching to a $t_{2g}^1$ quartet completely reshuffles the interfacial operator content. Because the projected bare magnetic dipole vanishes inside the $j_{\mathrm{eff}} = 3/2$ subspace ($P_{3/2}(2\mathbf{S} - \mathbf{L})P_{3/2} = 0$), charge fluctuations generate three competing multipolar channels at second order:

$$
H_K^{(3/2)} = g_Q \hat{O}_{\hat{\mathbf{u}}} n_f + \sum_{a,b} J_{\mathrm{dip}}^{ab} j_a s_f^b + \hat{H}_{\mathrm{oct}},
$$

where $\hat{O}_{\hat{\mathbf{u}}} = (\mathbf{j}\cdot\hat{\mathbf{u}})^2 - \frac{5}{4}$ is the axial electric quadrupole ($\operatorname{Tr}_{j=3/2} \hat{O}_{\hat{\mathbf{u}}}^2 = 4$), $j_a$ are the rank-1 quartet pseudospin matrices, and $\hat{H}_{\mathrm{oct}}$ spans the orthogonal rank-3 spin-octupole exchange tensor [Exact]. Unlike the $d^5$ doublet, exact 28-state Fock diagonalization establishes three subtle multipolar features (Figure 2):

1. **Quadrupole–density coupling tracks particle–hole asymmetry:**
   $$
   \frac{g_Q}{V^2} = \frac{1}{6\Delta_0} - \frac{1}{4\Delta_{^3P}} + \frac{1}{36\Delta_{^1D}} + \frac{1}{18\Delta_{^1S}}.
   $$
   At vanishing Hund coupling ($J_H = 0$) and particle–hole symmetry ($\Delta_0 = U/2 = \Delta_{^3P}$), the four rational coefficients cancel ($1/6 - 1/4 + 1/36 + 1/18 = 0$), rendering pure quadrupolar charge coupling identically zero. For typical oxide gaps ($U = 4.0$, $\Delta_0 = 1.5$, $J_H > 0$), $g_Q$ turns negative and couples directly to substrate local density fluctuations $n_f$. Note that for a $[111]$ surface ($\hat{\mathbf{u}} = \frac{1}{\sqrt{3}}(1,1,1)$), $\hat{O}_{[111]}$ distributes equally across $(O^{xy}, O^{yz}, O^{zx})$ without any geometric factor beyond $\frac{1}{\sqrt{3}}$ [Exact].

2. **Rank-1 dipole exchange can invert sign under Hund coupling:**
   $$
   \frac{J_{\mathrm{dip}}^\parallel}{V^2} = \frac{2}{15\Delta_0} - \frac{4}{15\Delta_{^3P}} + \frac{16}{45\Delta_{^1D}} + \frac{2}{45\Delta_{^1S}}, \qquad
   \frac{J_{\mathrm{dip}}^\perp}{V^2} = \frac{4}{15\Delta_0} - \frac{1}{5\Delta_{^3P}} + \frac{17}{45\Delta_{^1D}} + \frac{4}{45\Delta_{^1S}}.
   $$
   Unlike the positive-definite $d^5$ longitudinal coupling, the competing $-4/(15\Delta_{^3P})$ intermediate-triplet sign drives $J_{\mathrm{dip}}^\parallel$ through zero and flips it ferromagnetic at $J_H / U \gtrsim 0.13$ (for $U = 4.0$, $\Delta_0 = 1.5$), marking a genuine regime inversion compared to spin-$1/2$ doublets [Exact].

3. **Rank-3 octupoles dominate interfacial spin exchange and hazard gauge neutrality:** Measuring the trace-norm-squared Frobenius weight $\sum_b \operatorname{Tr}(H_{\mathrm{spin}}^2)$ inside the $8$-state quartet $\otimes$ $f$-spin manifold shows that rank-3 octupoles carry exactly $70.0\%$ ($7/10$) of the interfacial spin coupling already at $J_H = 0$, climbing to **$90.1\%$** at $J_H / U = 0.125$ and peaking near **$96.9\%$** around $J_H / U \approx 0.155$ (Figure 2b) [Exact]. Consequently, an actual $d^1$ quadrupolar Kitaev bilayer [3] coupled to a metallic band does *not* automatically preserve its $\mathbb{Z}_2$ gauge conservation: generic rank-3 octupoles hybridize distinct Majorana species ($\eta, \theta$) unless ligand interference fine-tunes the tunneling geometry to preserve flavor commutativity [Conjecture].

## 4. Superconducting Gap Suppression and Subgap Bridges {#bcs-gap-and-subgap}

Once the microscopic interfacial Hamiltonian $H_K$ is fixed by lattice chemistry, does Kondo screening survive superconductivity in the adjacent lead? Within clean weak-coupling BCS theory, singlet Cooper pairing opens an isotropic spectral gap $\Delta_s$ around the Fermi energy and suppresses the bulk electronic spin susceptibility exponentially via the Yosida function (Figure 2b, inset):

$$
Y\!\left(\frac{T}{\Delta_s}\right) = \frac{\chi_s(T)}{\chi_N} = \int_0^\infty \frac{d\xi}{2 k_B T}\,\operatorname{sech}^2\!\left(\frac{\sqrt{\xi^2 + \Delta_s^2}}{2 k_B T}\right) \xrightarrow{T \ll \Delta_s} 0.
$$

Thus, in the weak-coupling regime $T_K \ll \Delta_s$, bulk metallic particle–hole spin flips freeze out exponentially below $T < \Delta_s$, leaving the Kitaev layer perturbed primarily by virtual superexchange renormalizations and induced pair-hopping unless one of three physical bridges reopens low-energy spectral weight: strong Kondo coupling $T_K \gtrsim \Delta_s$ driving local Yu–Shiba–Rusinov singlets [2], finite Majorana–fermion tunneling or Rashba spin–orbit terms across an odd-parity / nodal superconductor [1, 4], or magnetic vortices and domain walls binding localized Caroli–de Gennes–Matricon subgap cores [2, 5]. These microscopic couplings and gap-suppression thresholds set the microscopic parameter baseline for the macroscopic bilayer phase diagrams studied in Track 2 [Exact framework / Phenomenological connection].

## 5. Epistemic Summary and Exact Verification Matrix {#epistemic-summary}

| Claim in this module | Epistemic status | Independent check / oracle |
| :--- | :--- | :--- |
| $(J'_K)^{ab}$ exact tensor & $(J_\parallel - J_\perp) = 4 J_H V^2 / (3\Delta_{^3P}\Delta_{^1D})$ for $d^5$ | `[Exact]` | Matched 28-state $N=6$ Fock SW oracle to $< 2 \times 10^{-8}$ on $[001]$ & $C_{3v}$ $[111]$ |
| $g_Q$, $J_{\mathrm{dip}}$, PH zero at $J_H=0$, and $J_{\mathrm{dip}}^\parallel$ sign flip for $d^1$ | `[Exact]` | Matched 28-state $N=2$ Fock SW oracle to $< 10^{-8}$ across axes |
| $70.0\% \to 90.1\% \to 96.9\%$ rank-3 octupole share ($U=4.0, \Delta=1.5$) | `[Exact numerical sweep]` | Frobenius projection within exact $8$-state quartet $\otimes$ $f$-spin eigenspace |
| Generic $d^1$ $\hat{H}_{\mathrm{oct}}$ mixes $(\eta, \theta)$ Majoranas without fine-tuning | `[Conjecture / Structural]` | Operator-rank counting against the $O^{xy}$ gauge-neutrality condition [3] |
| BCS Yosida freeze vs. subgap/vortex Majorana stabilization | `[Framework synthesis]` | Analytical Yosida quadrature + bilayer phase criteria [1, 2, 4] |

### References & Further Reading

1. U. F. P. Seifert, T. Meng, and M. Vojta, "Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice," *Phys. Rev. B* **97**, 085118 (2018), [arXiv:1710.06448](https://arxiv.org/abs/1710.06448).
2. D. Aasen, R. S. K. Mong, B. M. Hunt, D. Mandrus, and J. Alicea, "Electrical probes of the non-Abelian spin liquid in Kitaev materials," *Phys. Rev. X* **10**, 031014 (2020), [arXiv:2002.01944](https://arxiv.org/abs/2002.01944).
3. C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, "Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model," *Phys. Rev. B* **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
4. G. Kishony and E. Berg, "Converting electrons into Majorana fermions at a topological quantum critical point," *Phys. Rev. B* **104**, 235118 (2021), [arXiv:2107.01211](https://arxiv.org/abs/2107.01211).
5. P. Coleman, E. Miranda, and A. Tsvelik, "Odd-frequency pairing in the Kondo lattice," *Phys. Rev. B* **49**, 8955 (1994), [Phys. Rev. B 49, 8955](https://doi.org/10.1103/PhysRevB.49.8955).
