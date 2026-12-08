/* Interactive Three-Phasor Pearson Walk, Sylvester Orthocenter, Euler Line & Exact Borwein p_3(r) Explorer.
 * Pure mathematical functions exported for deterministic Node.js unit tests against the exact Borwein elliptic oracle.
 * Progressive enhancement: canvas and controls remain hidden until JS activates; static SVG provides no-JS fallback.
 */

const TAU = 2 * Math.PI;
const SQRT3 = Math.sqrt(3);

export function agmCompleteEllipticKFromComplementary(m1) {
  if (!Number.isFinite(m1) || m1 <= 0 || m1 > 1) {
    throw new RangeError(`Complementary parameter m1=${m1} must lie in (0, 1].`);
  }
  let a = 1.0;
  let b = Math.sqrt(m1);
  for (let i = 0; i < 32; i += 1) {
    const nextA = 0.5 * (a + b);
    const nextB = Math.sqrt(a * b);
    if (Math.abs(nextA - nextB) <= 1e-15 * nextA) {
      a = nextA;
      break;
    }
    a = nextA;
    b = nextB;
  }
  return Math.PI / (2 * a);
}

export function densityP3(r) {
  if (!Number.isFinite(r) || r < 0 || r > 3) {
    throw new RangeError(`Dimensionless energy r=${r} outside [0, 3].`);
  }
  if (r === 0) return 0.0;
  if (r === 3) return SQRT3 / TAU;
  if (Math.abs(r - 1) < 1e-12) return Number.POSITIVE_INFINITY;
  const q = (r + 1) ** 3 * (3 - r);
  if (r < 1) {
    const m1 = ((1 - r) ** 3 * (3 + r)) / q;
    const K = agmCompleteEllipticKFromComplementary(m1);
    return (4 * r * K) / (Math.PI * Math.PI * Math.sqrt(q));
  }
  const m1 = ((r - 1) ** 3 * (3 + r)) / (16 * r);
  const K = agmCompleteEllipticKFromComplementary(m1);
  return (Math.sqrt(r) * K) / (Math.PI * Math.PI);
}

export function walkAndOrthocenter(k1, k2) {
  if (!Number.isFinite(k1) || !Number.isFinite(k2)) {
    throw new RangeError("Momenta k1, k2 must be finite.");
  }
  const z1 = [1.0, 0.0];
  const z2 = [Math.cos(k1), Math.sin(k1)];
  const z3 = [Math.cos(k2), Math.sin(k2)];
  const p1 = [z1[0], z1[1]];
  const p2 = [z1[0] + z2[0], z1[1] + z2[1]];
  const H = [z1[0] + z2[0] + z3[0], z1[1] + z2[1] + z3[1]];
  const G = [H[0] / 3, H[1] / 3];
  const r = Math.hypot(H[0], H[1]);
  const gH = Math.sin(k1) - Math.sin(k2) + Math.sin(k2 - k1);

  // Orthogonality check: (H - z1) . (z3 - z2) === 0 (Sylvester's theorem)
  const orthoResidual = Math.abs((H[0] - z1[0]) * (z3[0] - z2[0]) + (H[1] - z1[1]) * (z3[1] - z2[1]));

  let regime = "acute";
  let regimeLabel = "Acute inscribed triangle (H inside unit circle)";
  if (r < 2e-3) {
    regime = "dirac";
    regimeLabel = "Dirac node (equilateral triangle, H = O)";
  } else if (Math.abs(r - 1) < 2e-3) {
    regime = "van-hove";
    regimeLabel = "van Hove saddle (right triangle, H on unit circle)";
  } else if (Math.abs(r - 3) < 2e-3) {
    regime = "band-edge";
    regimeLabel = "Upper band edge (collinear phasors, H = 3)";
  } else if (r > 1) {
    regime = "obtuse";
    regimeLabel = "Obtuse inscribed triangle (H outside unit circle)";
  }

  return {
    z1,
    z2,
    z3,
    walk: [[0, 0], p1, p2, H],
    G,
    H,
    r,
    gH,
    signedArea: 0.5 * gH,
    orthoResidual,
    regime,
    regimeLabel,
  };
}

const PRESETS = {
  dirac: { k1: (2 * Math.PI) / 3, k2: (-2 * Math.PI) / 3, label: "Dirac K" },
  acute: { k1: 1.75, k2: -2.05, label: "Acute" },
  vanhove: { k1: Math.PI, k2: 0.0, label: "van Hove M" },
  obtuse: { k1: 0.85, k2: -1.15, label: "Obtuse" },
  edge: { k1: 0.0, k2: 0.0, label: "Band Edge Gamma" },
};

function drawArrow(ctx, x0, y0, x1, y1, color, lw = 2.0) {
  const dx = x1 - x0;
  const dy = y1 - y0;
  const len = Math.hypot(dx, dy);
  if (len < 1e-4) return;
  ctx.save();
  ctx.strokeStyle = color;
  ctx.fillStyle = color;
  ctx.lineWidth = lw;
  ctx.beginPath();
  ctx.moveTo(x0, y0);
  ctx.lineTo(x1, y1);
  ctx.stroke();
  const ux = dx / len;
  const uy = dy / len;
  const hl = Math.min(9, len * 0.35);
  const hw = hl * 0.45;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x1 - ux * hl - uy * hw, y1 - uy * hl + ux * hw);
  ctx.lineTo(x1 - ux * hl + uy * hw, y1 - uy * hl - ux * hw);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

function drawScene(ctx, k1, k2) {
  const W = 920;
  const Hpx = 420;
  ctx.clearRect(0, 0, W, Hpx);
  ctx.fillStyle = "#F4EFE3";
  ctx.fillRect(0, 0, W, Hpx);

  const st = walkAndOrthocenter(k1, k2);

  // ---- Left panel: Unit circle, inscribed triangle, 3-step Pearson walk, Euler line ----
  const cx = 215;
  const cy = 222;
  const scale = 55; // radius 3 fits inside +-165 px
  const toXY = (pt) => [cx + pt[0] * scale, cy - pt[1] * scale];

  ctx.fillStyle = "#F4EFE3";
  ctx.strokeStyle = "#D5CBB9";
  ctx.lineWidth = 1;
  ctx.fillRect(20, 34, 410, 366);
  ctx.strokeRect(20, 34, 410, 366);

  ctx.font = '600 13.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = "#2B2B2B";
  ctx.textAlign = "left";
  ctx.fillText("(a) Pearson 3-step walk & Sylvester orthocenter H = f(k)", 32, 23);

  // Axes & reference circles r=1 (unit circle) and r=3 (band edge)
  ctx.strokeStyle = "#EAE2D3";
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(30, cy);
  ctx.lineTo(420, cy);
  ctx.moveTo(cx, 44);
  ctx.lineTo(cx, 390);
  ctx.stroke();

  // r = 3 outer circle
  ctx.save();
  ctx.setLineDash([4, 4]);
  ctx.strokeStyle = "#D5CBB9";
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.arc(cx, cy, 3 * scale, 0, TAU);
  ctx.stroke();
  ctx.restore();

  // Unit circle S^1 (r = 1 van Hove boundary)
  ctx.strokeStyle = "#1B6B5A";
  ctx.lineWidth = 1.6;
  ctx.beginPath();
  ctx.arc(cx, cy, scale, 0, TAU);
  ctx.stroke();

  ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = "#6E6A63";
  ctx.fillText("r = 1 (van Hove)", cx + scale + 6, cy - scale + 10);
  ctx.fillText("r = 3", cx + 3 * scale - 24, cy - 8);

  const [x1, y1] = toXY(st.z1);
  const [x2, y2] = toXY(st.z2);
  const [x3, y3] = toXY(st.z3);
  const [xG, yG] = toXY(st.G);
  const [xH, yH] = toXY(st.H);

  // Inscribed triangle fill & outline
  ctx.fillStyle = st.r <= 1.001 ? "rgba(27, 107, 90, 0.14)" : "rgba(26, 54, 93, 0.13)";
  ctx.strokeStyle = st.r <= 1.001 ? "#1B6B5A" : "#1A365D";
  ctx.lineWidth = 1.6;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.lineTo(x3, y3);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  // Altitudes from vertices to orthocenter H
  ctx.save();
  ctx.setLineDash([3, 3]);
  ctx.strokeStyle = "#6E6A63";
  ctx.lineWidth = 1.0;
  for (const [vx, vy] of [[x1, y1], [x2, y2], [x3, y3]]) {
    ctx.beginPath();
    ctx.moveTo(vx, vy);
    ctx.lineTo(xH, yH);
    ctx.stroke();
  }
  ctx.restore();

  // 3-step Pearson walk arrows: 0 -> z1 -> z1+z2 -> H
  const wPts = st.walk.map(toXY);
  drawArrow(ctx, wPts[0][0], wPts[0][1], wPts[1][0], wPts[1][1], "#9A5A00", 2.0);
  drawArrow(ctx, wPts[1][0], wPts[1][1], wPts[2][0], wPts[2][1], "#9A5A00", 2.0);
  drawArrow(ctx, wPts[2][0], wPts[2][1], wPts[3][0], wPts[3][1], "#9A5A00", 2.0);

  // Euler line O -> G -> H
  ctx.strokeStyle = "#A81C3E";
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.lineTo(xH, yH);
  ctx.stroke();

  // Vertices z1, z2, z3
  for (const [pt, lbl] of [[[x1, y1], "z₁"], [[x2, y2], "z₂"], [[x3, y3], "z₃"]]) {
    ctx.fillStyle = "#1A365D";
    ctx.beginPath();
    ctx.arc(pt[0], pt[1], 4.2, 0, TAU);
    ctx.fill();
    ctx.font = '12px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.fillText(lbl, pt[0] + 6, pt[1] - 5);
  }
  // O, G, H markers
  ctx.fillStyle = "#2B2B2B";
  ctx.beginPath();
  ctx.arc(cx, cy, 3.5, 0, TAU);
  ctx.fill();
  ctx.fillText("O", cx - 14, cy + 14);

  ctx.fillStyle = "#9A5A00";
  ctx.beginPath();
  ctx.arc(xG, yG, 4.2, 0, TAU);
  ctx.fill();
  ctx.fillText("G", xG + 5, yG + 14);

  ctx.fillStyle = "#A81C3E";
  ctx.beginPath();
  ctx.arc(xH, yH, 5.8, 0, TAU);
  ctx.fill();
  ctx.font = '700 12.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  const hLabelX = xH > 335 ? xH - 64 : Math.min(358, xH + 8);
  const hLabelY = xH > 335 ? Math.min(390, yH + 20) : Math.max(52, yH - 7);
  ctx.fillText("H = f(k)", hLabelX, hLabelY);

  // ---- Right panel: Exact Borwein elliptic density p_3(r) with live cursor ----
  const rx0 = 492;
  const ry0 = 34;
  const rw = 408;
  const rh = 326;
  ctx.fillStyle = "#F4EFE3";
  ctx.strokeStyle = "#D5CBB9";
  ctx.lineWidth = 1;
  ctx.fillRect(rx0, ry0, rw, rh);
  ctx.strokeRect(rx0, ry0, rw, rh);

  ctx.font = '600 13.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = "#2B2B2B";
  ctx.textAlign = "left";
  ctx.fillText("(b) Exact Borwein elliptic density p₃(r)", rx0, 23);

  const rMax = 3.12;
  const yMax = 1.75;
  const rToX = (r) => rx0 + (r / rMax) * rw;
  const pToY = (p) => ry0 + rh - (Math.min(p, yMax) / yMax) * rh;

  // Grid lines
  ctx.strokeStyle = "#F3EDE0";
  ctx.lineWidth = 0.9;
  for (const rTick of [0, 1, 2, 3]) {
    const gx = rToX(rTick);
    ctx.beginPath();
    ctx.moveTo(gx, ry0);
    ctx.lineTo(gx, ry0 + rh);
    ctx.stroke();
    ctx.font = '11.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.fillStyle = "#2B2B2B";
    ctx.textAlign = "center";
    ctx.fillText(String(rTick), gx, ry0 + rh + 16);
  }
  ctx.fillText("Dimensionless energy r = |OH| = E / (2J)", rx0 + rw / 2, ry0 + rh + 38);

  for (const pTick of [0, 0.5, 1.0, 1.5]) {
    const gy = pToY(pTick);
    ctx.beginPath();
    ctx.moveTo(rx0, gy);
    ctx.lineTo(rx0 + rw, gy);
    ctx.stroke();
    ctx.font = '11px "Bitstream Charter", "Charis SIL", Georgia, serif';
    ctx.fillStyle = "#2B2B2B";
    ctx.textAlign = "right";
    ctx.fillText(pTick.toFixed(1), rx0 - 7, gy + 4);
  }

  // Acute & obtuse shaded curves
  const drawBranch = (rStart, rEnd, nPts, strokeCol, fillCol) => {
    ctx.beginPath();
    ctx.moveTo(rToX(rStart), pToY(0));
    for (let i = 0; i <= nPts; i += 1) {
      const rv = rStart + ((rEnd - rStart) * i) / nPts;
      const pv = densityP3(rv);
      ctx.lineTo(rToX(rv), pToY(pv));
    }
    ctx.lineTo(rToX(rEnd), pToY(0));
    ctx.closePath();
    ctx.fillStyle = fillCol;
    ctx.fill();

    ctx.beginPath();
    for (let i = 0; i <= nPts; i += 1) {
      const rv = rStart + ((rEnd - rStart) * i) / nPts;
      const pv = densityP3(rv);
      const px = rToX(rv);
      const py = pToY(pv);
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.strokeStyle = strokeCol;
    ctx.lineWidth = 2.2;
    ctx.stroke();
  };
  drawBranch(0.0, 0.9985, 140, "#1B6B5A", "rgba(27, 107, 90, 0.14)");
  drawBranch(1.0015, 2.9995, 220, "#1A365D", "rgba(26, 54, 93, 0.12)");

  // Band-edge step jump vertical drop at r = 3
  const xEdge = rToX(3.0);
  const yEdge = pToY(SQRT3 / TAU);
  ctx.strokeStyle = "#1A365D";
  ctx.lineWidth = 1.8;
  ctx.beginPath();
  ctx.moveTo(xEdge, yEdge);
  ctx.lineTo(xEdge, pToY(0));
  ctx.stroke();

  // van Hove dotted line at r = 1
  ctx.save();
  ctx.setLineDash([3, 3]);
  ctx.strokeStyle = "#A81C3E";
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.moveTo(rToX(1.0), ry0);
  ctx.lineTo(rToX(1.0), ry0 + rh);
  ctx.stroke();
  ctx.restore();

  // Live cursor at current r = |OH|
  const xCur = rToX(st.r);
  ctx.strokeStyle = "#A81C3E";
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  ctx.moveTo(xCur, ry0);
  ctx.lineTo(xCur, ry0 + rh);
  ctx.stroke();

  const pCur = densityP3(Math.min(3.0, Math.max(0.0, st.r)));
  if (Number.isFinite(pCur)) {
    ctx.fillStyle = "#A81C3E";
    ctx.beginPath();
    ctx.arc(xCur, pToY(pCur), 5.5, 0, TAU);
    ctx.fill();
  }

  ctx.font = '11.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.fillStyle = "#1B6B5A";
  ctx.textAlign = "left";
  ctx.fillText("Acute (r < 1)", rx0 + 10, ry0 + 20);
  ctx.fillStyle = "#1A365D";
  ctx.fillText("Obtuse (1 < r < 3)", rToX(1.15), ry0 + 20);

  return st;
}

function initialize() {
  const root = document.getElementById("kwg-orthocenter");
  if (!root) return;
  const img = root.querySelector("img");
  const canvas = root.querySelector("canvas");
  const controls = root.querySelector(".kwg-controls");
  const k1Slider = root.querySelector('input[data-param="k1"]');
  const k2Slider = root.querySelector('input[data-param="k2"]');
  const k1Out = root.querySelector('output[data-for="k1"]');
  const k2Out = root.querySelector('output[data-for="k2"]');
  const readout = root.querySelector(".kwg-readout");
  const ctx = canvas?.getContext("2d");
  if (!img || !canvas || !ctx || !controls || !k1Slider || !k2Slider || !k1Out || !k2Out || !readout) return;

  const update = () => {
    const k1Pi = Number(k1Slider.value);
    const k2Pi = Number(k2Slider.value);
    const k1 = k1Pi * Math.PI;
    const k2 = k2Pi * Math.PI;
    k1Out.textContent = `${k1Pi.toFixed(2)}π`;
    k2Out.textContent = `${k2Pi.toFixed(2)}π`;
    const st = drawScene(ctx, k1, k2);
    const pVal = Math.abs(st.r - 1) < 2e-3 ? "∞ (log pole)" : densityP3(Math.min(3, st.r)).toFixed(4);
    readout.textContent =
      `r = |OH| = ${st.r.toFixed(4)}  |  p₃(r) = ${pVal}  |  g_H(k) = ${st.gH.toFixed(4)}  —  ${st.regimeLabel}.`;
    canvas.setAttribute(
      "aria-label",
      `Pearson walk and Sylvester orthocenter at k1=${k1Pi.toFixed(2)} pi, k2=${k2Pi.toFixed(2)} pi: ${readout.textContent}`,
    );
  };

  for (const btn of controls.querySelectorAll("button[data-preset]")) {
    btn.addEventListener("click", () => {
      const preset = PRESETS[btn.getAttribute("data-preset")];
      if (!preset) return;
      k1Slider.value = (preset.k1 / Math.PI).toFixed(3);
      k2Slider.value = (preset.k2 / Math.PI).toFixed(3);
      update();
    });
  }

  k1Slider.addEventListener("input", update);
  k2Slider.addEventListener("input", update);
  update();
  canvas.hidden = false;
  img.hidden = true;
  controls.hidden = false;
}

if (typeof document !== "undefined") {
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, { once: true });
  } else {
    initialize();
  }
}
