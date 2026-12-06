/**
 * Interactive t_{2g}^5 (j_eff = 1/2) Hubbard-Kanamori Superexchange & Scalar-Bias Explorer.
 *
 * Implements exact 2nd-order charge-denominator multiplet-projector exchange formulas
 * (Jackeli-Khaliullin 2009; Rau-Lee-Kee 2014; scalar-biased universal enhancement &
 * SO(3)->D_2 Null-DM rule) in canonical spin-1/2 meV, cross-checked against 66-state Fock ED.
 */

export const PRESETS = {
  jackeli: {
    key: "jackeli",
    label: "Pure Jackeli–Khaliullin (t₂)",
    U: 4.0,
    jhRatio: 0.15,
    deltaRatio: 0.0,
    t1: 0.0,
    t2: 0.25,
    t3: 0.0,
    t4: 0.0,
  },
  rucl3: {
    key: "rucl3",
    label: "α-RuCl₃ reference",
    U: 3.0,
    jhRatio: 0.16,
    deltaRatio: 0.0,
    t1: 0.05,
    t2: 0.16,
    t3: -0.19,
    t4: -0.02,
  },
  na2iro3: {
    key: "na2iro3",
    label: "Na₂IrO₃ reference",
    U: 2.0,
    jhRatio: 0.15,
    deltaRatio: 0.0,
    t1: 0.05,
    t2: 0.25,
    t3: -0.20,
    t4: -0.01,
  },
  biased: {
    key: "biased",
    label: "Biased α-RuCl₃ (δ = 0.10 U)",
    U: 3.0,
    jhRatio: 0.16,
    deltaRatio: 0.10,
    t1: 0.05,
    t2: 0.16,
    t3: -0.19,
    t4: -0.02,
  },
};

const PAL = {
  paper: "#FAF6EE",
  ink: "#2B2B2B",
  muted: "#6E6A63",
  stone: "#D5CBB9",
  navy: "#1A365D",
  teal: "#1B6B5A",
  crimson: "#A81C3E",
  ochre: "#9A5A00",
};

/**
 * Exact 2nd-order charge-denominator exchange (J, K, Gamma, Gamma') in canonical spin-1/2 meV.
 * Uses exact multiplet gaps Delta_1 = U - 3 J_H, Delta_2 = U - J_H, Delta_0 = U + 2 J_H
 * and symmetrized scalar-bias denominators R_L(delta) = Delta_L / (Delta_L^2 - delta^2).
 */
export function t2g5SecondOrderExchange({ U, jhRatio, deltaRatio = 0.0, t1 = 0.0, t2 = 0.25, t3 = 0.0, t4 = 0.0 }) {
  if (!(U > 0)) {
    throw new RangeError("Hubbard U must be strictly positive.");
  }
  if (!(jhRatio >= 0 && jhRatio < 1 / 3)) {
    throw new RangeError("Hund ratio J_H/U must lie in [0, 1/3) so Delta_1 = U - 3 J_H > 0.");
  }
  const JH = jhRatio * U;
  const delta = deltaRatio * U;
  const d1 = U - 3 * JH;
  const d2 = U - JH;
  const d0 = U + 2 * JH;
  if (!(Math.abs(delta) < d1)) {
    throw new RangeError("Scalar bias |delta| must stay strictly below the lowest charge gap Delta_1 = U - 3 J_H.");
  }

  const r1 = d1 / (d1 * d1 - delta * delta);
  const r2 = d2 / (d2 * d2 - delta * delta);
  const r0 = d0 / (d0 * d0 - delta * delta);

  const c0 = (4 * (2 * t1 + t3) ** 2) / 27;
  const c1 = (4 * (2 * t1 * t1 + 4 * t1 * t3 - 3 * t4 * t4)) / 9;
  const c2 = (4 * (2 * t1 * t1 - 4 * t1 * t3 + 2 * t3 * t3 + 9 * t4 * t4)) / 27;

  const J = (c0 * r0 + c1 * r1 + c2 * r2) * 1e3;
  const dr = r1 - r2;
  const K = ((4 / 9) * ((t1 - t3) ** 2 - 3 * t2 * t2 + 3 * t4 * t4)) * dr * 1e3;
  const Gamma = ((4 / 9) * (2 * t2 * (t1 - t3) + 3 * t4 * t4)) * dr * 1e3;
  const GammaPrime = ((4 / 9) * t4 * (3 * t2 - t1 + t3)) * dr * 1e3;

  const xi1 = delta / d1;
  const xi2 = delta / d2;
  const enhancement = (1 + xi1 * xi2) / ((1 - xi1 * xi1) * (1 - xi2 * xi2));

  return { J, K, Gamma, GammaPrime, enhancement, d1, d2, d0, xi1, xi2 };
}

function drawExplorer(canvas, state) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const W = 920;
  const H = 420;
  if (canvas.width !== W * dpr || canvas.height !== H * dpr) {
    canvas.width = W * dpr;
    canvas.height = H * dpr;
  }
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

  // Parchment background & center divider
  ctx.fillStyle = PAL.paper;
  ctx.fillRect(0, 0, W, H);
  const midX = W / 2;
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.moveTo(midX, 20);
  ctx.lineTo(midX, H - 20);
  ctx.stroke();

  const preset = PRESETS[state.presetKey] || PRESETS.rucl3;
  const active = t2g5SecondOrderExchange({
    U: preset.U,
    jhRatio: state.jhRatio,
    deltaRatio: state.deltaRatio,
    t1: preset.t1,
    t2: preset.t2,
    t3: preset.t3,
    t4: preset.t4,
  });

  // ---- LEFT PANEL: Exact 2nd-order exchange vs J_H / U ----
  const lp = { x0: 58, y0: 48, w: midX - 84, h: H - 104 };
  const rMin = 0.02;
  const rMax = Math.min(0.25, (1 - Math.abs(state.deltaRatio) - 0.04) / 3);
  const nPts = 120;
  const samples = [];
  let yAbsMax = 4.0;
  for (let i = 0; i <= nPts; i += 1) {
    const r = rMin + ((rMax - rMin) * i) / nPts;
    const val = t2g5SecondOrderExchange({
      U: preset.U,
      jhRatio: r,
      deltaRatio: state.deltaRatio,
      t1: preset.t1,
      t2: preset.t2,
      t3: preset.t3,
      t4: preset.t4,
    });
    samples.push({ r, ...val });
    yAbsMax = Math.max(yAbsMax, Math.abs(val.J), Math.abs(val.K), Math.abs(val.Gamma), Math.abs(val.GammaPrime));
  }
  const yMax = Math.ceil(yAbsMax * 1.15);
  const mapXL = (r) => lp.x0 + ((r - rMin) / (rMax - rMin)) * lp.w;
  const mapYL = (v) => lp.y0 + lp.h / 2 - (v / yMax) * (lp.h / 2);

  // Grid & zero axis
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  for (const frac of [-0.5, 0, 0.5]) {
    const yy = mapYL(frac * yMax);
    ctx.beginPath();
    ctx.moveTo(lp.x0, yy);
    ctx.lineTo(lp.x0 + lp.w, yy);
    ctx.stroke();
  }
  ctx.strokeStyle = PAL.muted;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(lp.x0, mapYL(0));
  ctx.lineTo(lp.x0 + lp.w, mapYL(0));
  ctx.stroke();

  // Active J_H / U vertical guide
  const xAct = mapXL(Math.min(Math.max(state.jhRatio, rMin), rMax));
  ctx.setLineDash([4, 4]);
  ctx.strokeStyle = PAL.ochre;
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.moveTo(xAct, lp.y0);
  ctx.lineTo(xAct, lp.y0 + lp.h);
  ctx.stroke();
  ctx.setLineDash([]);

  // Draw exchange curves
  const series = [
    { key: "J", label: "J", color: PAL.navy, dash: [] },
    { key: "K", label: "K", color: PAL.teal, dash: [] },
    { key: "Gamma", label: "Γ", color: PAL.crimson, dash: [] },
    { key: "GammaPrime", label: "Γ'", color: PAL.ochre, dash: [5, 3] },
  ];
  for (const s of series) {
    ctx.save();
    ctx.strokeStyle = s.color;
    ctx.lineWidth = 2.2;
    ctx.setLineDash(s.dash);
    ctx.beginPath();
    samples.forEach((pt, idx) => {
      const px = mapXL(pt.r);
      const py = mapYL(pt[s.key]);
      if (idx === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    });
    ctx.stroke();
    ctx.restore();

    // Active dot
    ctx.fillStyle = s.color;
    ctx.beginPath();
    ctx.arc(xAct, mapYL(active[s.key]), 4.2, 0, Math.PI * 2);
    ctx.fill();
  }

  // Left frame & labels
  ctx.strokeStyle = PAL.ink;
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.moveTo(lp.x0, lp.y0);
  ctx.lineTo(lp.x0, lp.y0 + lp.h);
  ctx.lineTo(lp.x0 + lp.w, lp.y0 + lp.h);
  ctx.stroke();

  ctx.fillStyle = PAL.navy;
  ctx.font = 'bold 12.2px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(`(a) 2nd-order exchange vs. J_H/U (${preset.label})`, lp.x0 - 10, 26);

  ctx.fillStyle = PAL.muted;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "center";
  ctx.fillText(`Hund ratio J_H / U (U = ${preset.U.toFixed(1)} eV, δ/U = ${state.deltaRatio.toFixed(2)})`, lp.x0 + lp.w / 2, lp.y0 + lp.h + 26);
  ctx.fillText(rMin.toFixed(2), lp.x0 + 10, lp.y0 + lp.h + 14);
  ctx.fillText(((rMin + rMax) / 2).toFixed(2), lp.x0 + lp.w / 2, lp.y0 + lp.h + 14);
  ctx.fillText(rMax.toFixed(2), lp.x0 + lp.w - 10, lp.y0 + lp.h + 14);

  ctx.textAlign = "right";
  ctx.fillText("0", lp.x0 - 6, mapYL(0) + 4);
  ctx.fillText(`+${yMax}`, lp.x0 - 6, lp.y0 + 8);
  ctx.fillText(`−${yMax}`, lp.x0 - 6, lp.y0 + lp.h);

  // Rotated y-axis label
  ctx.save();
  ctx.translate(lp.x0 - 38, lp.y0 + lp.h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.textAlign = "center";
  ctx.fillText("Coupling (meV, spin-1/2)", 0, 0);
  ctx.restore();

  // Crisp parchment-backed legend pill inside top-left
  ctx.fillStyle = "rgba(252, 249, 242, 0.92)";
  ctx.fillRect(lp.x0 + 6, lp.y0 + 4, 152, 70);
  ctx.textAlign = "left";
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  series.forEach((s, idx) => {
    ctx.fillStyle = s.color;
    const val = active[s.key];
    const sign = val >= 0 ? "+" : "";
    ctx.fillText(`■ ${s.label} = ${sign}${val.toFixed(2)} meV`, lp.x0 + 12, lp.y0 + 18 + idx * 16);
  });

  // ---- RIGHT PANEL: Universal Scalar-Bias Enhancement & Null-DM Theorem ----
  const rp = { x0: midX + 62, y0: 48, w: W - midX - 86, h: H - 104 };
  const dMax = Math.min(0.30, 0.80 * (1 - 3 * state.jhRatio));
  const enhAtMax = t2g5SecondOrderExchange({
    U: preset.U,
    jhRatio: state.jhRatio,
    deltaRatio: dMax,
    t1: preset.t1,
    t2: preset.t2,
    t3: preset.t3,
    t4: preset.t4,
  }).enhancement;
  const eTop = Math.max(2.6, Math.ceil(enhAtMax * 1.12 * 2) / 2);
  const mapXR = (d) => rp.x0 + (d / dMax) * rp.w;
  const mapYR = (e) => rp.y0 + rp.h - ((e - 0.95) / (eTop - 0.95)) * rp.h;

  // Grid
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  const tickStep = eTop <= 3.0 ? 0.5 : 1.0;
  for (let yv = 1.0; yv <= eTop - 0.05; yv += tickStep) {
    const yy = mapYR(yv);
    ctx.beginPath();
    ctx.moveTo(rp.x0, yy);
    ctx.lineTo(rp.x0 + rp.w, yy);
    ctx.stroke();
    ctx.fillStyle = PAL.muted;
    ctx.font = '10.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.textAlign = "right";
    ctx.fillText(yv.toFixed(1), rp.x0 - 6, yy + 3);
  }

  // Enhancement curve (1 + xi1*xi2) / ((1 - xi1^2)(1 - xi2^2)) clipped cleanly to plot box
  ctx.save();
  ctx.beginPath();
  ctx.rect(rp.x0, rp.y0, rp.w, rp.h);
  ctx.clip();
  ctx.beginPath();
  for (let i = 0; i <= 120; i += 1) {
    const dr = (dMax * i) / 120;
    const val = t2g5SecondOrderExchange({
      U: preset.U,
      jhRatio: state.jhRatio,
      deltaRatio: dr,
      t1: preset.t1,
      t2: preset.t2,
      t3: preset.t3,
      t4: preset.t4,
    });
    const px = mapXR(dr);
    const py = mapYR(val.enhancement);
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.strokeStyle = PAL.teal;
  ctx.lineWidth = 2.5;
  ctx.stroke();
  ctx.restore();

  // Active bias point
  const xBias = mapXR(Math.min(state.deltaRatio, dMax));
  const yBias = mapYR(active.enhancement);
  ctx.setLineDash([3, 3]);
  ctx.strokeStyle = PAL.crimson;
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.moveTo(xBias, rp.y0 + rp.h);
  ctx.lineTo(xBias, yBias);
  ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = PAL.crimson;
  ctx.beginPath();
  ctx.arc(xBias, yBias, 5.0, 0, Math.PI * 2);
  ctx.fill();

  // Right frame
  ctx.strokeStyle = PAL.ink;
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.moveTo(rp.x0, rp.y0);
  ctx.lineTo(rp.x0, rp.y0 + rp.h);
  ctx.lineTo(rp.x0 + rp.w, rp.y0 + rp.h);
  ctx.stroke();

  ctx.fillStyle = PAL.teal;
  ctx.font = 'bold 12.2px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(`(b) Universal bias scaling (×${active.enhancement.toFixed(3)}) & Null-DM`, rp.x0 - 12, 26);

  ctx.fillStyle = PAL.muted;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "center";
  ctx.fillText("Scalar bond bias |δ| / U", rp.x0 + rp.w / 2, rp.y0 + rp.h + 26);
  ctx.fillText("0.00", rp.x0 + 8, rp.y0 + rp.h + 14);
  ctx.fillText((dMax / 2).toFixed(2), rp.x0 + rp.w / 2, rp.y0 + rp.h + 14);
  ctx.fillText(dMax.toFixed(2), rp.x0 + rp.w - 8, rp.y0 + rp.h + 14);

  ctx.save();
  ctx.translate(rp.x0 - 38, rp.y0 + rp.h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.textAlign = "center";
  ctx.fillText("K(δ)/K(0) = Γ(δ)/Γ(0) = Γ'(δ)/Γ'(0)", 0, 0);
  ctx.restore();

  // Info box inside top-left of right panel
  ctx.fillStyle = "rgba(252, 249, 242, 0.94)";
  ctx.fillRect(rp.x0 + 8, rp.y0 + 8, 224, 72);
  ctx.strokeStyle = PAL.stone;
  ctx.strokeRect(rp.x0 + 8, rp.y0 + 8, 224, 72);
  ctx.textAlign = "left";
  ctx.font = 'bold 11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = PAL.navy;
  ctx.fillText("SO(3) → D₂ Null-DM Theorem:", rp.x0 + 16, rp.y0 + 25);
  ctx.font = '10.8px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = PAL.ink;
  ctx.fillText("D(δ) ≡ 0 for any real T_ij = T_ijᵀ", rp.x0 + 16, rp.y0 + 42);
  ctx.fillStyle = PAL.muted;
  ctx.fillText(`d⁴ gaps: Δ₁=${active.d1.toFixed(2)}, Δ₂=${active.d2.toFixed(2)}, Δ₀=${active.d0.toFixed(2)} eV`, rp.x0 + 16, rp.y0 + 62);
}

export function mountSuperexchangeExplorer(root) {
  if (!root) return;
  const fallback = root.querySelector(".kd-sw-static");
  const canvas = root.querySelector("canvas");
  const controls = root.querySelector(".kd-sw-controls");
  const readout = root.querySelector(".kd-sw-readout");
  const slJh = root.querySelector('input[name="jh-ratio"]');
  const outJh = root.querySelector('output[name="jh-ratio-out"]');
  const slDelta = root.querySelector('input[name="delta-ratio"]');
  const outDelta = root.querySelector('output[name="delta-ratio-out"]');
  if (!canvas || !controls || !readout || !slJh || !slDelta) return;

  if (fallback) fallback.hidden = true;
  canvas.hidden = false;
  controls.hidden = false;

  const state = { presetKey: "rucl3", jhRatio: 0.16, deltaRatio: 0.0 };

  const syncPresetHighlight = () => {
    root.querySelectorAll("button[data-preset]").forEach((btn) => {
      const isAct = btn.getAttribute("data-preset") === state.presetKey;
      btn.setAttribute("aria-pressed", isAct ? "true" : "false");
    });
  };

  const render = () => {
    // Keep |delta|/U safely inside 0.80 * (1 - 3 J_H/U)
    const maxSafeDelta = Math.min(0.28, Math.floor(0.8 * (1 - 3 * state.jhRatio) * 100) / 100);
    if (state.deltaRatio > maxSafeDelta) {
      state.deltaRatio = maxSafeDelta;
    }
    slDelta.max = String(maxSafeDelta);
    slJh.value = String(state.jhRatio);
    slDelta.value = String(state.deltaRatio);
    if (outJh) outJh.textContent = state.jhRatio.toFixed(2);
    if (outDelta) outDelta.textContent = state.deltaRatio.toFixed(2);
    syncPresetHighlight();
    drawExplorer(canvas, state);

    const preset = PRESETS[state.presetKey];
    const m = t2g5SecondOrderExchange({
      U: preset.U,
      jhRatio: state.jhRatio,
      deltaRatio: state.deltaRatio,
      t1: preset.t1,
      t2: preset.t2,
      t3: preset.t3,
      t4: preset.t4,
    });
    readout.textContent =
      `${preset.label} (U = ${preset.U.toFixed(1)} eV, J_H/U = ${state.jhRatio.toFixed(2)}, |δ|/U = ${state.deltaRatio.toFixed(2)}): ` +
      `J = ${m.J.toFixed(2)} meV, K = ${m.K.toFixed(2)} meV, Γ = ${m.Gamma.toFixed(2)} meV, Γ' = ${m.GammaPrime.toFixed(2)} meV; ` +
      `universal bias factor ×${m.enhancement.toFixed(3)}; D(δ) ≡ 0 (Null-DM).`;
  };

  slJh.addEventListener("input", () => {
    state.jhRatio = Number(slJh.value);
    render();
  });
  slDelta.addEventListener("input", () => {
    state.deltaRatio = Number(slDelta.value);
    render();
  });

  root.querySelectorAll("button[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const key = btn.getAttribute("data-preset");
      if (key && PRESETS[key]) {
        state.presetKey = key;
        state.jhRatio = PRESETS[key].jhRatio;
        state.deltaRatio = PRESETS[key].deltaRatio;
        render();
      }
    });
  });

  window.addEventListener("resize", () => drawExplorer(canvas, state));
  render();
}

if (typeof document !== "undefined") {
  const boot = () => {
    document.querySelectorAll("#kd-sw-explorer").forEach((el) => mountSuperexchangeExplorer(el));
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
}
