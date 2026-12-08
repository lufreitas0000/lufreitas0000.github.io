/* Interactive Two-Vison Potential, Gutzwiller Parity Cure & Lahtinen Period-3 MZM Explorer.
 * Grounded in verified exact Zero-Variance Gutzwiller (L = 4..8, N <= 128) and chiral
 * self-consistent real-space benchmarks (L <= 15, kappa_static in {0.04, 0.06, 0.10}).
 * Pure mathematical functions exported for deterministic Node.js unit verification.
 */

const TWO_PI_OVER_3 = (2 * Math.PI) / 3;
export const KITAEV_TWO_VISON_GAP = 0.3072; // 2 * Delta_v (Kitaev 2006, Pauli units)

/* Exact Zero-Variance Gutzwiller V_proj(R, L) vs unprojected V_scMFT(R, L) at h = 0
 * (Pauli units |K| = 1, verified std(E_loc) <= 4.84e-13 up to N = 128).
 */
export const GUTZWILLER_H0_DATA = Object.freeze({
  4: {
    resClass: "3!|L",
    nSites: 32,
    note: "Odd-bc ghost vacuum shifts unprojected V_scMFT up by +0.288 |K|.",
    points: [
      { r: 1, nCut: 1, vProj: 0.051985, vScmft: 0.340218, bc: "(+1,+1)", qp: 0 },
      { r: 2, nCut: 2, vProj: 0.179095, vScmft: 0.467329, bc: "(+1,-1)", qp: 0 },
    ],
  },
  5: {
    resClass: "3!|L",
    nSites: 50,
    note: "Non-resonant torus: small +0.021 |K| parity correction near Kitaev plateau.",
    points: [
      { r: 1, nCut: 1, vProj: 0.299075, vScmft: 0.278368, bc: "(+1,+1)", qp: 0 },
      { r: 2, nCut: 2, vProj: 0.321892, vScmft: 0.301185, bc: "(+1,+1)", qp: 0 },
    ],
  },
  6: {
    resClass: "3|L",
    nSites: 72,
    note: "Resonant 3|L Dirac torus: unprojected V_scMFT plunges negative (-0.1403); exact P_G restores strict Lieb positivity (+0.2603..+0.5257).",
    points: [
      { r: 1, nCut: 1, vProj: 0.525689, vScmft: 0.039531, bc: "(+1,+1)", qp: 0 },
      { r: 2, nCut: 2, vProj: 0.507296, vScmft: -0.058930, bc: "(+1,-1)", qp: 1 },
      { r: 3, nCut: 3, vProj: 0.260275, vScmft: -0.140324, bc: "(-1,-1)", qp: 0 },
    ],
  },
  7: {
    resClass: "3!|L",
    nSites: 98,
    note: "Non-resonant torus: odd-sector vacuum shift cured cleanly by 1D yz-loop holonomy.",
    points: [
      { r: 1, nCut: 1, vProj: 0.140325, vScmft: 0.287488, bc: "(+1,+1)", qp: 0 },
      { r: 2, nCut: 2, vProj: 0.209479, vScmft: 0.356643, bc: "(+1,+1)", qp: 0 },
      { r: 3, nCut: 3, vProj: 0.220082, vScmft: 0.303311, bc: "(+1,-1)", qp: 0 },
    ],
  },
  8: {
    resClass: "3!|L",
    nSites: 128,
    note: "128-spin (2^128 Hilbert space) exact P_G plateau: V_proj(4) = 0.3148 within 2.5% of 2 Delta_v; Delta_BIC = +17.24 vs sigma_0 = 0.20.",
    points: [
      { r: 1, nCut: 1, vProj: 0.251137, vScmft: 0.272200, bc: "(+1,+1)", qp: 0 },
      { r: 2, nCut: 2, vProj: 0.294700, vScmft: 0.315763, bc: "(+1,+1)", qp: 0 },
      { r: 3, nCut: 3, vProj: 0.272746, vScmft: 0.263415, bc: "(+1,-1)", qp: 0 },
      { r: 4, nCut: 4, vProj: 0.314759, vScmft: 0.335821, bc: "(+1,-1)", qp: 0 },
    ],
  },
});

/* Verified L = 12 chiral self-consistent two-vison sweeps & pooled L <= 15 Lahtinen fit metrics. */
export const CHIRAL_MZM_DATA = Object.freeze({
  "0.04": {
    kappa: 0.04,
    deltaBulk: 12 * Math.sqrt(3) * 0.04,
    xiOsc: 2.112,
    ampFit: 0.90,
    phiFit: 0.168,
    deltaBicVsMono: 18.70,
    leaveLmaxOsc: 0.421,
    leaveLmaxMono: 0.530,
    plateauV: 0.394,
    l12Points: [
      { r: 1, vPair: 0.292573, omOverD: 0.565125, coreW: 0.36538 },
      { r: 2, vPair: 0.368251, omOverD: 0.169016, coreW: 0.46103 },
      { r: 3, vPair: 0.342392, omOverD: 0.256227, coreW: 0.38471 },
      { r: 4, vPair: 0.371346, omOverD: 0.096017, coreW: 0.40165 },
      { r: 5, vPair: 0.381138, omOverD: 0.036991, coreW: 0.40421 },
      { r: 6, vPair: 0.368197, omOverD: 0.095240, coreW: 0.41116 },
    ],
  },
  "0.06": {
    kappa: 0.06,
    deltaBulk: 12 * Math.sqrt(3) * 0.06,
    xiOsc: 1.660,
    ampFit: 1.05,
    phiFit: 0.234,
    deltaBicVsMono: 41.45,
    leaveLmaxOsc: 0.122,
    leaveLmaxMono: 0.414,
    plateauV: 0.445,
    l12Points: [
      { r: 1, vPair: 0.320954, omOverD: 0.481642, coreW: 0.54463 },
      { r: 2, vPair: 0.420459, omOverD: 0.111360, coreW: 0.59702 },
      { r: 3, vPair: 0.393814, omOverD: 0.194811, coreW: 0.53494 },
      { r: 4, vPair: 0.424540, omOverD: 0.079302, coreW: 0.53296 },
      { r: 5, vPair: 0.444340, omOverD: 0.010867, coreW: 0.53092 },
      { r: 6, vPair: 0.440564, omOverD: 0.021506, coreW: 0.53127 },
    ],
  },
  "0.10": {
    kappa: 0.10,
    deltaBulk: 12 * Math.sqrt(3) * 0.10,
    xiOsc: 1.277,
    ampFit: 1.25,
    phiFit: 0.405,
    deltaBicVsMono: 64.24,
    leaveLmaxOsc: 0.065,
    leaveLmaxMono: 0.570,
    plateauV: 0.535,
    l12Points: [
      { r: 1, vPair: 0.382618, omOverD: 0.338606, coreW: 0.71634 },
      { r: 2, vPair: 0.527914, omOverD: 0.019771, coreW: 0.74156 },
      { r: 3, vPair: 0.502333, omOverD: 0.071087, coreW: 0.70438 },
      { r: 4, vPair: 0.520481, omOverD: 0.032969, coreW: 0.69963 },
      { r: 5, vPair: 0.534135, omOverD: 0.005882, coreW: 0.69838 },
      { r: 6, vPair: 0.536481, omOverD: 0.001352, coreW: 0.69819 },
    ],
  },
});

export function lahtinenEnvelope(r, amp, phi, xi) {
  if (!Number.isFinite(r) || r < 0 || !Number.isFinite(xi) || xi <= 0) {
    throw new RangeError("r must be >= 0 and xi must be > 0");
  }
  return amp * Math.abs(Math.cos(TWO_PI_OVER_3 * r + phi)) * Math.exp(-r / xi);
}

export function visonPotentialDataset(L) {
  const rec = GUTZWILLER_H0_DATA[L];
  if (!rec) {
    throw new RangeError(`Unsupported torus size L=${L}; expected one of 4, 5, 6, 7, 8`);
  }
  return rec;
}

export function chiralMzmDataset(kappaKey) {
  const key = typeof kappaKey === "number" ? kappaKey.toFixed(2) : String(kappaKey);
  const rec = CHIRAL_MZM_DATA[key];
  if (!rec) {
    throw new RangeError(`Unsupported chiral coupling ${kappaKey}; expected 0.04, 0.06, or 0.10`);
  }
  return rec;
}

export function deconfinementBicScore(L, sigmaNull = 0.20) {
  const rec = visonPotentialDataset(L);
  const pts = rec.points;
  const n = pts.length;
  const ys = pts.map((p) => p.vProj);
  const xs = pts.map((p) => p.nCut);
  const meanY = ys.reduce((a, b) => a + b, 0) / n;
  const rssDeconf = ys.reduce((acc, y) => acc + (y - meanY) ** 2, 0);
  const v0Null = ys.reduce((acc, y, idx) => acc + (y - sigmaNull * xs[idx]), 0) / n;
  const rssConf = ys.reduce((acc, y, idx) => acc + (y - (sigmaNull * xs[idx] + v0Null)) ** 2, 0);
  // Both models have k = 1 free parameter (V_inf vs V_0 with fixed sigmaNull) -> Delta_BIC = n * ln(RSS_conf / RSS_deconf)
  const deltaBic = n * Math.log(Math.max(rssConf, 1e-18) / Math.max(rssDeconf, 1e-18));
  return {
    n,
    vInf: meanY,
    deltaV: 0.5 * meanY,
    rssDeconf,
    rssConf,
    deltaBic,
  };
}

const PAL = {
  paper: "#F4EFE3",
  ink: "#2B2B2B",
  muted: "#6E6A63",
  stone: "#D5CBB9",
  navy: "#1A365D",
  teal: "#1B6B5A",
  ochre: "#9A5A00",
  crimson: "#A81C3E",
  cobalt: "#005A8D",
};

function drawExplorer(canvas, state) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const W = canvas.width;
  const H = canvas.height;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = PAL.paper;
  ctx.fillRect(0, 0, W, H);

  // Subtle center divider
  const midX = Math.floor(W * 0.50);
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(midX, 24);
  ctx.lineTo(midX, H - 24);
  ctx.stroke();

  // ---- LEFT PANEL: Exact Gutzwiller P_G vs unprojected scMFT V(R, L) ----
  const recH0 = visonPotentialDataset(state.L);
  const lp = { x0: 64, y0: 46, w: midX - 88, h: H - 102 };
  const yMinL = -0.20;
  const yMaxL = 0.60;
  const maxR = Math.max(...recH0.points.map((p) => p.r), 4);
  const mapXL = (r) => lp.x0 + ((r - 0.7) / (maxR + 0.3 - 0.7)) * lp.w;
  const mapYL = (v) => lp.y0 + lp.h - ((v - yMinL) / (yMaxL - yMinL)) * lp.h;

  // Negative Lieb-violation band
  ctx.fillStyle = "rgba(168, 28, 62, 0.07)";
  const yZeroL = mapYL(0.0);
  ctx.fillRect(lp.x0, yZeroL, lp.w, lp.y0 + lp.h - yZeroL);

  // Grid & axes
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  for (const yt of [-0.2, 0.0, 0.2, 0.4, 0.6]) {
    const yy = mapYL(yt);
    ctx.beginPath();
    ctx.moveTo(lp.x0, yy);
    ctx.lineTo(lp.x0 + lp.w, yy);
    ctx.stroke();
    ctx.fillStyle = PAL.muted;
    ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.textAlign = "right";
    ctx.fillText(yt.toFixed(1), lp.x0 - 8, yy + 4);
  }
  ctx.strokeStyle = PAL.ink;
  ctx.beginPath();
  ctx.moveTo(lp.x0, lp.y0);
  ctx.lineTo(lp.x0, lp.y0 + lp.h);
  ctx.lineTo(lp.x0 + lp.w, lp.y0 + lp.h);
  ctx.stroke();

  // Kitaev 2 Delta_v dashed line
  const yKit = mapYL(KITAEV_TWO_VISON_GAP);
  ctx.save();
  ctx.setLineDash([5, 4]);
  ctx.strokeStyle = PAL.teal;
  ctx.lineWidth = 1.6;
  ctx.beginPath();
  ctx.moveTo(lp.x0, yKit);
  ctx.lineTo(lp.x0 + lp.w, yKit);
  ctx.stroke();
  ctx.restore();
  ctx.fillStyle = PAL.teal;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "right";
  ctx.fillText("Kitaev 2Δ_v = 0.3072", lp.x0 + lp.w - 4, yKit - 6);

  // Plot unprojected sc-MFT dashed curve
  ctx.save();
  ctx.setLineDash([6, 4]);
  ctx.strokeStyle = PAL.crimson;
  ctx.lineWidth = 2.0;
  ctx.beginPath();
  recH0.points.forEach((p, idx) => {
    const px = mapXL(p.r);
    const py = mapYL(p.vScmft);
    if (idx === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  });
  ctx.stroke();
  ctx.restore();

  // Plot exact Gutzwiller solid curve
  ctx.strokeStyle = PAL.navy;
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  recH0.points.forEach((p, idx) => {
    const px = mapXL(p.r);
    const py = mapYL(p.vProj);
    if (idx === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  });
  ctx.stroke();

  // Markers & x labels
  recH0.points.forEach((p) => {
    const px = mapXL(p.r);
    const pyP = mapYL(p.vProj);
    const pyS = mapYL(p.vScmft);
    ctx.fillStyle = PAL.paper;
    ctx.strokeStyle = PAL.crimson;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(px, pyS, 5, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = PAL.navy;
    ctx.beginPath();
    ctx.arc(px, pyP, 5.5, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = PAL.ink;
    ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.textAlign = "center";
    ctx.fillText(`R=${p.r}`, px, lp.y0 + lp.h + 17);
  });

  // Left panel title & legend
  ctx.fillStyle = PAL.navy;
  ctx.font = 'bold 13px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(`(a) Exact P_G vs. unprojected V(R) — L=${state.L} (${recH0.resClass}, N=${recH0.nSites})`, lp.x0 - 14, 26);

  ctx.textAlign = "right";
  ctx.fillStyle = PAL.navy;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillText("● Exact Gutzwiller P_G", lp.x0 + lp.w - 6, lp.y0 + 16);
  ctx.fillStyle = PAL.crimson;
  ctx.fillText("○ Unprojected sc-MFT", lp.x0 + lp.w - 6, lp.y0 + 32);
  ctx.textAlign = "left";

  // ---- RIGHT PANEL: Chiral Lahtinen Period-3 MZM Hybridization (log10 scale) ----
  const recC = chiralMzmDataset(state.kappa);
  const rp = { x0: midX + 66, y0: 46, w: W - midX - 90, h: H - 102 };
  const logMin = -3.0;
  const logMax = 0.1;
  const mapXR = (r) => rp.x0 + ((r - 0.7) / (6.3 - 0.7)) * rp.w;
  const mapYR = (val) => {
    const lv = Math.max(logMin, Math.min(logMax, Math.log10(Math.max(val, 1e-4))));
    return rp.y0 + rp.h - ((lv - logMin) / (logMax - logMin)) * rp.h;
  };

  // Log grid
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  for (const exp of [-3, -2, -1, 0]) {
    const yy = mapYR(10 ** exp);
    ctx.beginPath();
    ctx.moveTo(rp.x0, yy);
    ctx.lineTo(rp.x0 + rp.w, yy);
    ctx.stroke();
    ctx.fillStyle = PAL.muted;
    ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.textAlign = "right";
    ctx.fillText(`10^${exp}`, rp.x0 - 8, yy + 4);
  }
  // Period-3 guides at R = 3 and R = 6
  ctx.save();
  ctx.setLineDash([3, 4]);
  ctx.strokeStyle = PAL.ochre;
  for (const rp3 of [3, 6]) {
    const xx = mapXR(rp3);
    ctx.beginPath();
    ctx.moveTo(xx, rp.y0);
    ctx.lineTo(xx, rp.y0 + rp.h);
    ctx.stroke();
  }
  ctx.restore();

  ctx.strokeStyle = PAL.ink;
  ctx.beginPath();
  ctx.moveTo(rp.x0, rp.y0);
  ctx.lineTo(rp.x0, rp.y0 + rp.h);
  ctx.lineTo(rp.x0 + rp.w, rp.y0 + rp.h);
  ctx.stroke();

  // Continuous Lahtinen oscillatory envelope
  ctx.strokeStyle = "rgba(27, 107, 90, 0.45)";
  ctx.lineWidth = 1.8;
  ctx.beginPath();
  for (let i = 0; i <= 180; i++) {
    const rr = 1.0 + (5.0 * i) / 180;
    const ev = lahtinenEnvelope(rr, recC.ampFit, recC.phiFit, recC.xiOsc);
    const px = mapXR(rr);
    const py = mapYR(ev);
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.stroke();

  // Exact L=12 chiral points connected
  ctx.strokeStyle = PAL.teal;
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  recC.l12Points.forEach((p, idx) => {
    const px = mapXR(p.r);
    const py = mapYR(p.omOverD);
    if (idx === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  });
  ctx.stroke();

  recC.l12Points.forEach((p) => {
    const px = mapXR(p.r);
    const py = mapYR(p.omOverD);
    const isSel = p.r === state.rSel;
    ctx.fillStyle = isSel ? PAL.crimson : PAL.navy;
    ctx.beginPath();
    ctx.arc(px, py, isSel ? 7.5 : 4.8, 0, Math.PI * 2);
    ctx.fill();
    if (isSel) {
      ctx.strokeStyle = PAL.paper;
      ctx.lineWidth = 2;
      ctx.stroke();
    }
    ctx.fillStyle = PAL.ink;
    ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.textAlign = "center";
    ctx.fillText(`R=${p.r}`, px, rp.y0 + rp.h + 17);
  });

  ctx.fillStyle = PAL.teal;
  ctx.font = 'bold 13px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(`(b) Lahtinen period-3 MZM splitting (κ=${state.kappa}, L=12)`, rp.x0 - 16, 26);

  ctx.fillStyle = PAL.ochre;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText("Period-3 peaks", mapXR(3) + 5, rp.y0 + 16);

  ctx.fillStyle = PAL.navy;
  ctx.textAlign = "left";
  ctx.fillText(`Pooled L≤15 envelope: ξ_osc = ${recC.xiOsc.toFixed(2)} · ΔBIC = +${recC.deltaBicVsMono.toFixed(1)}`, rp.x0 + 8, rp.y0 + rp.h - 10);
}

export function mountVortexExplorer(root) {
  if (!root) return;
  const fallback = root.querySelector(".kmf-vortex-static");
  const canvas = root.querySelector("canvas");
  const controls = root.querySelector(".kmf-vortex-controls");
  const readout = root.querySelector(".kmf-vortex-readout");
  const selL = root.querySelector('select[name="torus-L"]');
  const selK = root.querySelector('select[name="chiral-kappa"]');
  const sliderR = root.querySelector('input[name="vison-R"]');
  const outR = root.querySelector('output[name="vison-R-out"]');
  if (!canvas || !controls || !readout || !selL || !selK || !sliderR) return;

  if (fallback) fallback.hidden = true;
  canvas.hidden = false;
  controls.hidden = false;

  const state = { L: 6, kappa: "0.06", rSel: 3 };

  const render = () => {
    selL.value = String(state.L);
    selK.value = state.kappa;
    sliderR.value = String(state.rSel);
    if (outR) outR.textContent = String(state.rSel);
    drawExplorer(canvas, state);
    const recH0 = visonPotentialDataset(state.L);
    const recC = chiralMzmDataset(state.kappa);
    const ptC = recC.l12Points.find((p) => p.r === state.rSel) || recC.l12Points[0];
    const nCore = ptC.r === 1 ? 10 : 12;
    const enr = ptC.coreW / (nCore / 288);
    readout.textContent =
      `h = 0 (L = ${state.L}, ${recH0.resClass}): ${recH0.note} ` +
      `| Chiral L = 12 (κ = ${state.kappa}, R = ${ptC.r}): ω_MZM/Δ = ${ptC.omOverD.toFixed(4)}, ` +
      `V_pair = ${ptC.vPair.toFixed(4)} |K|, ${nCore}-site core LDOS = ${(ptC.coreW * 100).toFixed(1)}% (${enr.toFixed(1)}× uniform).`;
  };

  selL.addEventListener("change", () => {
    state.L = Number(selL.value);
    render();
  });
  selK.addEventListener("change", () => {
    state.kappa = selK.value;
    render();
  });
  sliderR.addEventListener("input", () => {
    state.rSel = Number(sliderR.value);
    render();
  });

  root.querySelectorAll("button[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = btn.getAttribute("data-preset");
      if (p === "lieb-cure") {
        state.L = 6;
        state.kappa = "0.06";
        state.rSel = 3;
      } else if (p === "l8-plateau") {
        state.L = 8;
        state.kappa = "0.06";
        state.rSel = 6;
      } else if (p === "period3-peak") {
        state.L = 8;
        state.kappa = "0.04";
        state.rSel = 3;
      } else if (p === "node-r5") {
        state.L = 8;
        state.kappa = "0.10";
        state.rSel = 5;
      }
      render();
    });
  });

  render();
}

if (typeof document !== "undefined") {
  const init = () => {
    const el = document.getElementById("kmf-vortex-explorer");
    if (el) mountVortexExplorer(el);
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
}
