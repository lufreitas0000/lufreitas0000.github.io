/* Interactive Unequal-Velocity Lateral SC-QSL Edge EFT & Jackiw-Rebbi Kink Explorer.
 * Exact continuum formulas generalizing Aasen et al. (PRX 10, 031014, 2020) App. A.1
 * to unequal counterpropagating edge velocities v_SC != v_KSL.
 * Pure mathematical functions exported for deterministic Node.js unit verification.
 */

export const AASEN_CONTINUUM_KAPPA_C = 101.612967; // Exact (kappa_A Lambda^2 / v_bar)_c

export function unequalVelocityBands(k, vSC, vKSL, m) {
  if (!Number.isFinite(k) || !Number.isFinite(vSC) || !Number.isFinite(vKSL) || !Number.isFinite(m)) {
    throw new RangeError("All parameters must be finite numbers");
  }
  if (vSC <= 0 || vKSL <= 0 || m <= 0) {
    throw new RangeError("vSC, vKSL, and m must be strictly positive");
  }
  const vBar = 0.5 * (vSC + vKSL);
  const deltaV = 0.5 * (vSC - vKSL);
  const rad = Math.hypot(vBar * k, 0.5 * m);
  return {
    ePlus: deltaV * k + rad,
    eMinus: deltaV * k - rad,
  };
}

export function unequalVelocityMetrics(vSC, vKSL, m, lamT = 0.4) {
  if (vSC <= 0 || vKSL <= 0 || m <= 0 || lamT < 0) {
    throw new RangeError("vSC, vKSL, m must be > 0 and lamT >= 0");
  }
  const vBar = 0.5 * (vSC + vKSL);
  const deltaV = 0.5 * (vSC - vKSL);
  const vGeom = Math.sqrt(vSC * vKSL);
  const gapSp = (m * vGeom) / (vSC + vKSL);
  const kMin = (-deltaV * m) / (2 * vBar * vGeom);
  const xiKink = (2 * vGeom) / m;
  const wSC = vKSL / (vSC + vKSL);
  const wKSL = vSC / (vSC + vKSL);

  // Dressed bulk KSL vison coupled via i * lamT * gamma_L(0) * gamma_v
  const rSC = (lamT * lamT) / (2 * m * vGeom);
  const rKSL = ((lamT * lamT) / (2 * m * vKSL)) * Math.sqrt(vSC / vKSL);
  const zNorm = 1 + rSC + rKSL;

  return {
    ratio: vSC / vKSL,
    vBar,
    deltaV,
    vGeom,
    gapSp,
    kMin,
    xiKink,
    wSC,
    wKSL,
    thresholdInvariant: AASEN_CONTINUUM_KAPPA_C,
    dressedVison: {
      rSC,
      rKSL,
      zNorm,
      wSC: rSC / zNorm,
      wKSL: rKSL / zNorm,
      wVison: 1 / zNorm,
    },
  };
}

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

function drawExplorer(canvas, state) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const W = canvas.width;
  const H = canvas.height;
  const vKSL = 1.0;
  const vSC = state.ratio * vKSL;
  const m = state.mass;
  const met = unequalVelocityMetrics(vSC, vKSL, m, 0.4);

  ctx.fillStyle = PAL.paper;
  ctx.fillRect(0, 0, W, H);

  const midX = Math.floor(W * 0.5);
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(midX, 18);
  ctx.lineTo(midX, H - 18);
  ctx.stroke();

  // ---- LEFT PANEL: Tilted Counterpropagating Edge Dispersion E_+/-(k) ----
  const lp = { x0: 56, y0: 48, w: midX - 82, h: H - 104 };
  const kMax = 1.6;
  const eMax = Math.max(2.2, 0.5 * m + 1.1 * Math.max(vSC, vKSL) * 0.55);
  const mapXL = (k) => lp.x0 + ((k + kMax) / (2 * kMax)) * lp.w;
  const mapYL = (e) => lp.y0 + lp.h - ((e + eMax) / (2 * eMax)) * lp.h;

  // Grid & axes
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(lp.x0, mapYL(0));
  ctx.lineTo(lp.x0 + lp.w, mapYL(0));
  ctx.moveTo(mapXL(0), lp.y0);
  ctx.lineTo(mapXL(0), lp.y0 + lp.h);
  ctx.stroke();

  // Bare uncoupled asymptotes (v_SC k and -v_KSL k)
  ctx.save();
  ctx.beginPath();
  ctx.rect(lp.x0, lp.y0, lp.w, lp.h);
  ctx.clip();

  ctx.setLineDash([4, 4]);
  ctx.lineWidth = 1.2;
  ctx.strokeStyle = "rgba(29, 53, 87, 0.35)";
  ctx.beginPath();
  ctx.moveTo(mapXL(-kMax), mapYL(-vSC * kMax));
  ctx.lineTo(mapXL(kMax), mapYL(vSC * kMax));
  ctx.stroke();

  ctx.strokeStyle = "rgba(33, 110, 90, 0.35)";
  ctx.beginPath();
  ctx.moveTo(mapXL(-kMax), mapYL(vKSL * kMax));
  ctx.lineTo(mapXL(kMax), mapYL(-vKSL * kMax));
  ctx.stroke();
  ctx.setLineDash([]);

  // Hybridized E_+(k) and E_-(k) branches
  const nPts = 140;
  for (const branch of ["ePlus", "eMinus"]) {
    ctx.strokeStyle = branch === "ePlus" ? PAL.navy : PAL.teal;
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    for (let i = 0; i <= nPts; i += 1) {
      const k = -kMax + (2 * kMax * i) / nPts;
      const ev = unequalVelocityBands(k, vSC, vKSL, m)[branch];
      const px = mapXL(k);
      const py = mapYL(ev);
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.stroke();
  }

  // Highlight indirect single-particle gap Delta_sp at k_min
  if (Math.abs(met.kMin) < kMax * 0.95) {
    const pxMin = mapXL(met.kMin);
    const py0 = mapYL(0);
    const pyG = mapYL(met.gapSp);
    ctx.strokeStyle = PAL.crimson;
    ctx.lineWidth = 2.0;
    ctx.beginPath();
    ctx.moveTo(pxMin, py0);
    ctx.lineTo(pxMin, pyG);
    ctx.stroke();
    ctx.fillStyle = PAL.crimson;
    ctx.beginPath();
    ctx.arc(pxMin, pyG, 4.5, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();

  // Axes frame
  ctx.strokeStyle = PAL.ink;
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.moveTo(lp.x0, lp.y0);
  ctx.lineTo(lp.x0, lp.y0 + lp.h);
  ctx.lineTo(lp.x0 + lp.w, lp.y0 + lp.h);
  ctx.stroke();

  ctx.fillStyle = PAL.navy;
  ctx.font = 'bold 12.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(`(a) Tilted seam bands (v_SC / v_KSL = ${state.ratio.toFixed(2)}, m = ${m.toFixed(1)})`, lp.x0 - 12, 26);

  ctx.fillStyle = PAL.muted;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "center";
  ctx.fillText("Momentum k along 1D seam", lp.x0 + lp.w / 2, lp.y0 + lp.h + 26);
  ctx.fillText("0", mapXL(0), lp.y0 + lp.h + 14);
  ctx.fillText(`−${kMax}`, lp.x0 + 8, lp.y0 + lp.h + 14);
  ctx.fillText(`+${kMax}`, lp.x0 + lp.w - 8, lp.y0 + lp.h + 14);

  ctx.textAlign = "right";
  ctx.fillText("0", lp.x0 - 6, mapYL(0) + 4);
  ctx.fillText(`+${eMax.toFixed(1)}`, lp.x0 - 6, lp.y0 + 8);
  ctx.fillText(`−${eMax.toFixed(1)}`, lp.x0 - 6, lp.y0 + lp.h);

  // Legend & invariant badge inside left panel
  ctx.textAlign = "left";
  ctx.fillStyle = PAL.crimson;
  ctx.font = 'bold 11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillText(`Indirect gap Δ_sp = ${met.gapSp.toFixed(3)}`, lp.x0 + 8, lp.y0 + 16);
  // Parchment pill behind bottom-left threshold text so E_-(k) at r = 1 never obscures it
  ctx.fillStyle = "rgba(252, 249, 242, 0.92)";
  ctx.fillRect(lp.x0 + 4, lp.y0 + lp.h - 24, 248, 19);
  ctx.fillStyle = PAL.ochre;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillText(`Threshold (κ_A Λ²/v̄)_c = 101.61 (invariant)`, lp.x0 + 8, lp.y0 + lp.h - 10);

  // ---- RIGHT PANEL: Real-Space Unequal-Velocity Jackiw-Rebbi Seam Kink ----
  const rp = { x0: midX + 60, y0: 48, w: W - midX - 84, h: H - 104 };
  const xMax = 10.0;
  // Normalize peak density so w_KSL + w_SC = 1 at x = 0
  const mapXR = (x) => rp.x0 + ((x + xMax) / (2 * xMax)) * rp.w;
  const mapYR = (val) => rp.y0 + rp.h - (val / 1.05) * rp.h;

  // Grid
  ctx.strokeStyle = PAL.stone;
  ctx.lineWidth = 1;
  for (const yv of [0.25, 0.5, 0.75, 1.0]) {
    const yy = mapYR(yv);
    ctx.beginPath();
    ctx.moveTo(rp.x0, yy);
    ctx.lineTo(rp.x0 + rp.w, yy);
    ctx.stroke();
    ctx.fillStyle = PAL.muted;
    ctx.font = '10.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.textAlign = "right";
    ctx.fillText(yv.toFixed(2), rp.x0 - 6, yy + 3);
  }

  // Mass-inversion kink center line x = 0
  ctx.setLineDash([3, 3]);
  ctx.strokeStyle = PAL.ochre;
  ctx.beginPath();
  ctx.moveTo(mapXR(0), rp.y0);
  ctx.lineTo(mapXR(0), rp.y0 + rp.h);
  ctx.stroke();
  ctx.setLineDash([]);

  // Plot KSL component |psi_KSL(x)|^2 and SC component |psi_SC(x)|^2
  const drawKinkCurve = (weight, color, fillRgba) => {
    ctx.beginPath();
    for (let i = 0; i <= 160; i += 1) {
      const x = -xMax + (2 * xMax * i) / 160;
      const yVal = weight * Math.exp((-2 * Math.abs(x)) / met.xiKink);
      const px = mapXR(x);
      const py = mapYR(yVal);
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.strokeStyle = color;
    ctx.lineWidth = 2.3;
    ctx.stroke();

    ctx.lineTo(mapXR(xMax), mapYR(0));
    ctx.lineTo(mapXR(-xMax), mapYR(0));
    ctx.closePath();
    ctx.fillStyle = fillRgba;
    ctx.fill();
  };

  drawKinkCurve(met.wKSL, PAL.teal, "rgba(33, 110, 90, 0.16)");
  drawKinkCurve(met.wSC, PAL.navy, "rgba(29, 53, 87, 0.14)");

  // Frame
  ctx.strokeStyle = PAL.ink;
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.moveTo(rp.x0, rp.y0);
  ctx.lineTo(rp.x0, rp.y0 + rp.h);
  ctx.lineTo(rp.x0 + rp.w, rp.y0 + rp.h);
  ctx.stroke();

  ctx.fillStyle = PAL.teal;
  ctx.font = 'bold 12.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(`(b) Jackiw–Rebbi seam kink (ξ_kink = ${met.xiKink.toFixed(2)})`, rp.x0 - 12, 26);

  ctx.fillStyle = PAL.muted;
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "center";
  ctx.fillText("Position x along 1D seam (kink at x = 0)", rp.x0 + rp.w / 2, rp.y0 + rp.h + 26);
  for (const xv of [-10, -5, 0, 5, 10]) {
    ctx.fillText(String(xv), mapXR(xv), rp.y0 + rp.h + 14);
  }

  // Y-axis label (peak-normalized density xi_kink |psi_alpha(x)|^2) & right-aligned legend
  ctx.save();
  ctx.translate(rp.x0 - 38, rp.y0 + rp.h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.fillStyle = PAL.muted;
  ctx.font = '10.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "center";
  ctx.fillText("Peak-norm. ξ_kink |ψ_α(x)|²", 0, 0);
  ctx.restore();

  ctx.textAlign = "right";
  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = PAL.teal;
  ctx.fillText(`■ KSL weight w_KSL = ${(met.wKSL * 100).toFixed(1)}%`, rp.x0 + rp.w - 6, rp.y0 + 16);
  ctx.fillStyle = PAL.navy;
  ctx.fillText(`■ SC weight w_SC = ${(met.wSC * 100).toFixed(1)}%`, rp.x0 + rp.w - 6, rp.y0 + 32);
  ctx.fillStyle = PAL.crimson;
  ctx.fillText(`Vison SC cloud (λ̃=0.4): ${(met.dressedVison.wSC * 100).toFixed(1)}%`, rp.x0 + rp.w - 6, rp.y0 + 48);
  ctx.textAlign = "left";
}

export function mountLateralExplorer(root) {
  if (!root) return;
  const fallback = root.querySelector(".kslsc-lateral-static");
  const canvas = root.querySelector("canvas");
  const controls = root.querySelector(".kslsc-lateral-controls");
  const readout = root.querySelector(".kslsc-lateral-readout");
  const slRatio = root.querySelector('input[name="vel-ratio"]');
  const outRatio = root.querySelector('output[name="vel-ratio-out"]');
  const slMass = root.querySelector('input[name="seam-mass"]');
  const outMass = root.querySelector('output[name="seam-mass-out"]');
  if (!canvas || !controls || !readout || !slRatio || !slMass) return;

  if (fallback) fallback.hidden = true;
  canvas.hidden = false;
  controls.hidden = false;

  const state = { ratio: 3.0, mass: 0.8 };

  const render = () => {
    slRatio.value = String(state.ratio);
    slMass.value = String(state.mass);
    if (outRatio) outRatio.textContent = state.ratio.toFixed(2);
    if (outMass) outMass.textContent = state.mass.toFixed(1);
    drawExplorer(canvas, state);
    const met = unequalVelocityMetrics(state.ratio, 1.0, state.mass, 0.4);
    readout.textContent =
      `v_SC/v_KSL = ${state.ratio.toFixed(2)}, m = ${state.mass.toFixed(1)}: ` +
      `condensation threshold invariant at (κ_A Λ²/v̄)_c = ${met.thresholdInvariant.toFixed(2)}, ` +
      `indirect gap Δ_sp = ${met.gapSp.toFixed(3)} (vs. matched ${(0.5 * state.mass).toFixed(3)}), ` +
      `kink length ξ_kink = ${met.xiKink.toFixed(2)}, layer weights w_KSL = ${(met.wKSL * 100).toFixed(1)}% / w_SC = ${(met.wSC * 100).toFixed(1)}%, ` +
      `dressed vison SC cloud (at λ̃ = 0.4, v_KSL = 1) w_SC^vis = ${(met.dressedVison.wSC * 100).toFixed(1)}%.`;
  };

  slRatio.addEventListener("input", () => {
    state.ratio = Number(slRatio.value);
    render();
  });
  slMass.addEventListener("input", () => {
    state.mass = Number(slMass.value);
    render();
  });

  root.querySelectorAll("button[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = btn.getAttribute("data-preset");
      if (p === "matched") {
        state.ratio = 1.0;
        state.mass = 0.8;
      } else if (p === "realistic-sc") {
        state.ratio = 5.0;
        state.mass = 0.8;
      } else if (p === "aasen-fig6") {
        state.ratio = 14.0;
        state.mass = 0.8;
      } else if (p === "tight-kink") {
        state.ratio = 2.0;
        state.mass = 1.6;
      }
      render();
    });
  });

  render();
}

if (typeof document !== "undefined") {
  const init = () => {
    const el = document.getElementById("kslsc-lateral-explorer");
    if (el) mountLateralExplorer(el);
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
}
