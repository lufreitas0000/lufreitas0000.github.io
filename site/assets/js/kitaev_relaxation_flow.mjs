/* Pure-Kitaev 2-parameter (chi_b, chi_0) mean-field relaxation phase portrait.
 * Exact zero-field, zero-multiplier C3-symmetric subspace (K = -1, h = 0, lambda = 0):
 *   chi_b = U_c^{cc} = i <gamma_A^c gamma_B^c>  (bond gauge pairing)
 *   chi_0 = U_c^{00} = i <gamma_A^0 gamma_B^0>  (itinerant matter hopping)
 * Compares Plain Picard, Damped Picard, DIIS/Anderson, and Good Broyden across
 * both exact T = 0 (discontinuous projector) and smooth finite-T (beta = 10) regimes.
 */

const TAU = 2 * Math.PI;
export const U_BAR_EXACT = 0.5248657458506066;

export function makeMidpointBZModuli(gridN = 32) {
  if (!Number.isInteger(gridN) || gridN < 2) {
    throw new RangeError("gridN must be an integer >= 2");
  }
  const out = new Float64Array(gridN * gridN);
  let idx = 0;
  for (let i = 0; i < gridN; i++) {
    const k1 = (i + 0.5) / gridN;
    const c1 = Math.cos(TAU * k1);
    const s1 = Math.sin(TAU * k1);
    for (let j = 0; j < gridN; j++) {
      const k2 = (j + 0.5) / gridN;
      const re = 1 + c1 + Math.cos(TAU * k2);
      const im = s1 + Math.sin(TAU * k2);
      out[idx++] = Math.hypot(re, im);
    }
  }
  return out;
}

const DEFAULT_F_ABS = makeMidpointBZModuli(32);

export function evalPhi(chiB, chi0, regime = "t0", beta = 10.0, fAbs = DEFAULT_F_ABS) {
  if (!Number.isFinite(chiB) || !Number.isFinite(chi0)) {
    throw new RangeError("chiB and chi0 must be finite numbers");
  }
  if (regime === "t0") {
    const sB = Math.abs(chiB) < 1e-12 ? 0 : Math.sign(chiB);
    const s0 = Math.abs(chi0) < 1e-12 ? 0 : Math.sign(chi0);
    return [-s0, -sB * U_BAR_EXACT];
  }
  if (regime === "smooth") {
    if (!Number.isFinite(beta) || beta <= 0) {
      throw new RangeError("beta must be > 0 for smooth regime");
    }
    const scale = 0.25 * beta;
    const cbOut = -Math.tanh(scale * chi0);
    let acc = 0;
    for (let k = 0; k < fAbs.length; k++) {
      const fk = fAbs[k];
      acc += fk * Math.tanh(scale * chiB * fk);
    }
    const c0Out = -acc / (3 * fAbs.length);
    return [cbOut, c0Out];
  }
  throw new RangeError(`Unknown regime: ${regime}`);
}

/* Zero-field variational interaction energy per site in spin-1/2 units (|K| = 1):
 * E_var / N = +(3/8) * chi_b * chi_0  (minima at (+1, -u_bar) and (-1, +u_bar): -0.196825).
 */
export function energyDensity(chiB, chi0) {
  return 0.375 * chiB * chi0;
}

/* Solve dense small linear system A x = b via Gaussian elimination with partial pivoting. */
function solveLinearSystem(A, b) {
  const n = b.length;
  const M = A.map((row, i) => [...row, b[i]]);
  for (let col = 0; col < n; col++) {
    let pivotRow = col;
    let maxVal = Math.abs(M[col][col]);
    for (let r = col + 1; r < n; r++) {
      const v = Math.abs(M[r][col]);
      if (v > maxVal) {
        maxVal = v;
        pivotRow = r;
      }
    }
    if (maxVal < 1e-30) return null;
    if (pivotRow !== col) {
      const tmp = M[col];
      M[col] = M[pivotRow];
      M[pivotRow] = tmp;
    }
    const piv = M[col][col];
    for (let r = col + 1; r < n; r++) {
      const factor = M[r][col] / piv;
      for (let c = col; c <= n; c++) {
        M[r][c] -= factor * M[col][c];
      }
    }
  }
  const x = new Array(n).fill(0);
  for (let r = n - 1; r >= 0; r--) {
    let sum = M[r][n];
    for (let c = r + 1; c < n; c++) sum -= M[r][c] * x[c];
    x[r] = sum / M[r][r];
  }
  return x;
}

export function createSolver(method, { alpha = 0.5, historyDepth = 3, reg = 1e-10 } = {}) {
  if (method === "picard_plain") {
    return {
      step(_x, phiX) {
        return [phiX[0], phiX[1]];
      },
    };
  }
  if (method === "picard_damped") {
    if (!Number.isFinite(alpha) || alpha <= 0 || alpha > 1) {
      throw new RangeError("alpha must be in (0, 1]");
    }
    return {
      step(x, phiX) {
        return [(1 - alpha) * x[0] + alpha * phiX[0], (1 - alpha) * x[1] + alpha * phiX[1]];
      },
    };
  }
  if (method === "diis") {
    const histX = [];
    const histR = [];
    const betaMix = alpha;
    return {
      step(x, phiX) {
        const r = [phiX[0] - x[0], phiX[1] - x[1]];
        histX.push([x[0], x[1]]);
        histR.push(r);
        if (histX.length > historyDepth) {
          histX.shift();
          histR.shift();
        }
        const m = histX.length;
        if (m === 1) {
          return [x[0] + betaMix * r[0], x[1] + betaMix * r[1]];
        }
        const kkt = Array.from({ length: m + 1 }, () => new Array(m + 1).fill(0));
        for (let p = 0; p < m; p++) {
          for (let q = p; q < m; q++) {
            const dot = histR[p][0] * histR[q][0] + histR[p][1] * histR[q][1];
            kkt[p][q] = dot;
            kkt[q][p] = dot;
          }
          const diag = kkt[p][p];
          kkt[p][p] += reg * Math.max(diag, 1e-14);
          kkt[p][m] = -1;
          kkt[m][p] = -1;
        }
        const rhs = new Array(m + 1).fill(0);
        rhs[m] = -1;
        const sol = solveLinearSystem(kkt, rhs);
        if (!sol) {
          return [x[0] + betaMix * r[0], x[1] + betaMix * r[1]];
        }
        let nx0 = 0;
        let nx1 = 0;
        for (let j = 0; j < m; j++) {
          const w = sol[j];
          nx0 += w * (histX[j][0] + betaMix * histR[j][0]);
          nx1 += w * (histX[j][1] + betaMix * histR[j][1]);
        }
        return [nx0, nx1];
      },
    };
  }
  if (method === "broyden") {
    let H = null;
    let prevX = null;
    let prevG = null;
    const tolSing = 1e-12;
    return {
      step(x, phiX) {
        const g = [phiX[0] - x[0], phiX[1] - x[1]];
        if (!H) {
          H = [
            [-alpha, 0],
            [0, -alpha],
          ];
          const nx = [x[0] - (H[0][0] * g[0] + H[0][1] * g[1]), x[1] - (H[1][0] * g[0] + H[1][1] * g[1])];
          prevX = [x[0], x[1]];
          prevG = [g[0], g[1]];
          return nx;
        }
        const s = [x[0] - prevX[0], x[1] - prevX[1]];
        const y = [g[0] - prevG[0], g[1] - prevG[1]];
        const sTH = [s[0] * H[0][0] + s[1] * H[1][0], s[0] * H[0][1] + s[1] * H[1][1]];
        const Hy = [H[0][0] * y[0] + H[0][1] * y[1], H[1][0] * y[0] + H[1][1] * y[1]];
        const denom = sTH[0] * y[0] + sTH[1] * y[1];
        const normS = Math.hypot(s[0], s[1]);
        const normHy = Math.hypot(Hy[0], Hy[1]);
        if (Math.abs(denom) > tolSing * Math.max(normS * normHy, 1e-14)) {
          const d0 = s[0] - Hy[0];
          const d1 = s[1] - Hy[1];
          H[0][0] += (d0 * sTH[0]) / denom;
          H[0][1] += (d0 * sTH[1]) / denom;
          H[1][0] += (d1 * sTH[0]) / denom;
          H[1][1] += (d1 * sTH[1]) / denom;
        } else {
          H = [
            [-alpha, 0],
            [0, -alpha],
          ];
        }
        const nx = [x[0] - (H[0][0] * g[0] + H[0][1] * g[1]), x[1] - (H[1][0] * g[0] + H[1][1] * g[1])];
        prevX = [x[0], x[1]];
        prevG = [g[0], g[1]];
        return nx;
      },
    };
  }
  throw new RangeError(`Unknown solver method: ${method}`);
}

export function makeSeedGrid({ halfPlaneOnly = true, nx = 10, ny = 19 } = {}) {
  const seeds = [];
  const xMin = halfPlaneOnly ? 0.08 : -0.96;
  const xMax = 0.96;
  const nCols = halfPlaneOnly ? nx : 2 * nx - 1;
  for (let i = 0; i < nCols; i++) {
    const chiB = nCols === 1 ? 0.5 : xMin + ((xMax - xMin) * i) / (nCols - 1);
    for (let j = 0; j < ny; j++) {
      const chi0 = ny === 1 ? 0 : -0.96 + (1.92 * j) / (ny - 1);
      seeds.push([chiB, chi0]);
    }
  }
  return seeds;
}

export function classifyPoint(x, converged) {
  if (!converged) return "trapped";
  if (Math.hypot(x[0], x[1]) < 1e-3) return "saddle";
  return x[0] > 0 ? "qsl_plus" : "qsl_minus";
}

export function simulateTrajectory(
  seed,
  { method = "picard_damped", regime = "t0", beta = 10.0, alpha = 0.5, maxSteps = 50, tol = 1e-8 } = {},
) {
  const solver = createSolver(method, { alpha });
  const points = [[seed[0], seed[1]]];
  const residuals = [];
  let x = [seed[0], seed[1]];
  let converged = false;
  let convergedStep = maxSteps;
  for (let k = 0; k < maxSteps; k++) {
    const phiX = evalPhi(x[0], x[1], regime, beta);
    const res = Math.max(Math.abs(phiX[0] - x[0]), Math.abs(phiX[1] - x[1]));
    residuals.push(res);
    if (res < tol) {
      converged = true;
      convergedStep = k;
      break;
    }
    const nx = solver.step(x, phiX);
    if (!Number.isFinite(nx[0]) || !Number.isFinite(nx[1])) {
      break;
    }
    x = nx;
    points.push([x[0], x[1]]);
  }
  if (!converged) {
    const phiX = evalPhi(x[0], x[1], regime, beta);
    const res = Math.max(Math.abs(phiX[0] - x[0]), Math.abs(phiX[1] - x[1]));
    residuals.push(res);
    if (res < tol) {
      converged = true;
      convergedStep = points.length - 1;
    }
  }
  const fate = classifyPoint(x, converged);
  return { points, residuals, converged, convergedStep, fate };
}

export function simulateEnsemble({
  method = "picard_damped",
  regime = "t0",
  beta = 10.0,
  alpha = 0.5,
  maxSteps = 45,
  tol = 1e-8,
  halfPlaneOnly = true,
  nx = 10,
  ny = 19,
} = {}) {
  const seeds = makeSeedGrid({ halfPlaneOnly, nx, ny });
  const trajectories = seeds.map((s) => simulateTrajectory(s, { method, regime, beta, alpha, maxSteps, tol }));
  const counts = { qsl_plus: 0, qsl_minus: 0, saddle: 0, trapped: 0 };
  const convSteps = [];
  for (const tr of trajectories) {
    counts[tr.fate] += 1;
    if (tr.converged) convSteps.push(tr.convergedStep);
  }
  convSteps.sort((a, b) => a - b);
  const medianSteps =
    convSteps.length === 0
      ? null
      : convSteps.length % 2 === 1
        ? convSteps[(convSteps.length - 1) >> 1]
        : 0.5 * (convSteps[convSteps.length / 2 - 1] + convSteps[convSteps.length / 2]);

  /* Find exact QSL+ fixed point coordinates for current regime (for visual target markers). */
  const qslRef = simulateTrajectory([0.9, -0.5], {
    method: "picard_damped",
    regime,
    beta,
    alpha: 0.5,
    maxSteps: 120,
    tol: 1e-11,
  });
  const qslPlus = qslRef.points[qslRef.points.length - 1];
  const qslMinus = [-qslPlus[0], -qslPlus[1]];

  return {
    method,
    regime,
    beta,
    alpha,
    maxSteps,
    seedsCount: seeds.length,
    trajectories,
    counts,
    medianSteps,
    qslPlus,
    qslMinus,
  };
}

/* ==================== Interactive Canvas Renderer ==================== */

const FATE_COLORS = {
  qsl_plus: "#1B6B5A",   /* teal: physical QSL (+1, -u_bar) */
  qsl_minus: "#1A365D",  /* navy: Z2 gauge-equivalent twin (-1, +u_bar) */
  saddle: "#D97706",     /* amber: unstable trivial saddle (0, 0) */
  trapped: "#A81C3E",    /* crimson: period-2 cycle / unconverged */
};

const METHOD_META = [
  { id: "picard_plain", label: "Plain Picard (α = 1)", short: "Plain Picard" },
  { id: "picard_damped", label: "Damped Picard", short: "Damped Picard" },
  { id: "diis", label: "DIIS / Anderson (m = 3)", short: "DIIS / Anderson" },
  { id: "broyden", label: "Good Broyden (rank-1)", short: "Good Broyden" },
];

function drawPanel(ctx, sim, stepFloat, rect, { showTrails = true, halfPlaneOnly = true, customTraj = null, title = "" }) {
  const { x: rx, y: ry, w: rw, h: rh } = rect;
  const padL = 40;
  const padR = 14;
  const padT = 30;
  const padB = 34;
  const px = rx + padL;
  const py = ry + padT;
  const pw = rw - padL - padR;
  const ph = rh - padT - padB;
  const lim = 1.15;

  const toX = (cb) => px + ((cb + lim) / (2 * lim)) * pw;
  const toY = (c0) => py + ((lim - c0) / (2 * lim)) * ph;

  /* Background paper */
  ctx.fillStyle = "#F4EFE3";
  ctx.fillRect(rx, ry, rw, rh);

  /* Plot interior background + Z2-mirror left-half shading */
  ctx.save();
  ctx.beginPath();
  ctx.rect(px, py, pw, ph);
  ctx.clip();

  /* Subtle energy-quadrant tinting: QSL quadrants IV & II vs repulsive I & III */
  const x0 = toX(0);
  const y0 = toY(0);
  ctx.fillStyle = "rgba(27, 107, 90, 0.055)";
  ctx.fillRect(x0, y0, px + pw - x0, py + ph - y0); /* Q IV: (+, -) attractive */
  ctx.fillStyle = "rgba(26, 54, 93, 0.045)";
  ctx.fillRect(px, py, x0 - px, y0 - py);           /* Q II: (-, +) Z2 twin */
  ctx.fillStyle = "rgba(166, 28, 60, 0.04)";
  ctx.fillRect(x0, py, px + pw - x0, y0 - py);      /* Q I:  (+, +) repulsive */
  ctx.fillRect(px, y0, x0 - px, py + ph - y0);      /* Q III: (-, -) repulsive */

  if (halfPlaneOnly) {
    ctx.fillStyle = "rgba(74, 85, 104, 0.055)";
    ctx.fillRect(px, py, x0 - px, ph);
  }

  /* Energy saddle hyperbolas chi_b * chi_0 = const */
  ctx.strokeStyle = "rgba(74, 85, 104, 0.16)";
  ctx.lineWidth = 0.85;
  for (const c of [-0.5, -0.25, -0.08, 0.08, 0.25, 0.5]) {
    for (const sgn of [-1, 1]) {
      ctx.beginPath();
      let started = false;
      for (let t = 0.06; t <= lim; t += 0.03) {
        const cb = sgn * t;
        const c0 = c / cb;
        if (Math.abs(c0) > lim) continue;
        const sx = toX(cb);
        const sy = toY(c0);
        if (!started) {
          ctx.moveTo(sx, sy);
          started = true;
        } else {
          ctx.lineTo(sx, sy);
        }
      }
      ctx.stroke();
    }
  }

  /* Coordinate axes */
  ctx.strokeStyle = "#6E6A63";
  ctx.lineWidth = 1.0;
  ctx.beginPath();
  ctx.moveTo(px, y0);
  ctx.lineTo(px + pw, y0);
  ctx.moveTo(x0, py);
  ctx.lineTo(x0, py + ph);
  ctx.stroke();

  const kFloor = Math.floor(stepFloat);
  const frac = stepFloat - kFloor;

  /* Optional trajectory trails */
  if (showTrails && stepFloat > 0.01) {
    ctx.lineWidth = 0.85;
    for (const tr of sim.trajectories) {
      const pts = tr.points;
      const maxIdx = Math.min(kFloor, pts.length - 1);
      if (maxIdx === 0 && frac < 0.01) continue;
      ctx.strokeStyle = FATE_COLORS[tr.fate] + "40";
      ctx.beginPath();
      ctx.moveTo(toX(pts[0][0]), toY(pts[0][1]));
      for (let j = 1; j <= maxIdx; j++) {
        ctx.lineTo(toX(pts[j][0]), toY(pts[j][1]));
      }
      if (kFloor < pts.length - 1 && frac > 0) {
        const a = pts[kFloor];
        const b = pts[kFloor + 1];
        ctx.lineTo(toX(a[0] + frac * (b[0] - a[0])), toY(a[1] + frac * (b[1] - a[1])));
      }
      ctx.stroke();
    }
  }

  /* Ensemble particles at interpolated stepFloat */
  const dotR = pw > 300 ? 3.2 : 2.35;
  for (const tr of sim.trajectories) {
    const pts = tr.points;
    let cx;
    let cy;
    if (kFloor >= pts.length - 1) {
      cx = pts[pts.length - 1][0];
      cy = pts[pts.length - 1][1];
    } else {
      const a = pts[kFloor];
      const b = pts[kFloor + 1];
      cx = a[0] + frac * (b[0] - a[0]);
      cy = a[1] + frac * (b[1] - a[1]);
    }
    if (Math.abs(cx) > lim * 1.4 || Math.abs(cy) > lim * 1.4) continue;
    ctx.fillStyle = FATE_COLORS[tr.fate];
    ctx.beginPath();
    ctx.arc(toX(cx), toY(cy), dotR, 0, TAU);
    ctx.fill();
  }

  /* Fixed-point landmark rings: QSL+, QSL-, and Saddle (0, 0) */
  const landmarks = [
    { pt: sim.qslPlus, color: FATE_COLORS.qsl_plus, label: "QSL+" },
    { pt: sim.qslMinus, color: FATE_COLORS.qsl_minus, label: "QSL−" },
    { pt: [0, 0], color: FATE_COLORS.saddle, label: "0" },
  ];
  for (const lm of landmarks) {
    const lx = toX(lm.pt[0]);
    const ly = toY(lm.pt[1]);
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 3.2;
    ctx.beginPath();
    ctx.arc(lx, ly, 5.2, 0, TAU);
    ctx.stroke();
    ctx.strokeStyle = lm.color;
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.arc(lx, ly, 5.2, 0, TAU);
    ctx.stroke();
  }

  /* Optional custom clicked-seed trajectory overlay */
  if (customTraj) {
    const pts = customTraj.points;
    const maxIdx = Math.min(kFloor, pts.length - 1);
    ctx.strokeStyle = "#111111";
    ctx.lineWidth = 2.0;
    ctx.beginPath();
    ctx.moveTo(toX(pts[0][0]), toY(pts[0][1]));
    for (let j = 1; j <= maxIdx; j++) {
      ctx.lineTo(toX(pts[j][0]), toY(pts[j][1]));
    }
    if (kFloor < pts.length - 1 && frac > 0) {
      const a = pts[kFloor];
      const b = pts[kFloor + 1];
      ctx.lineTo(toX(a[0] + frac * (b[0] - a[0])), toY(a[1] + frac * (b[1] - a[1])));
    }
    ctx.stroke();
    for (let j = 0; j <= maxIdx; j++) {
      ctx.fillStyle = j === 0 ? "#FFFFFF" : "#111111";
      ctx.strokeStyle = "#111111";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.arc(toX(pts[j][0]), toY(pts[j][1]), j === 0 ? 4.8 : 3.2, 0, TAU);
      ctx.fill();
      ctx.stroke();
    }
  }

  ctx.restore();

  /* Border */
  ctx.strokeStyle = "#484848";
  ctx.lineWidth = 1.0;
  ctx.strokeRect(px, py, pw, ph);

  /* Panel title & compact fate counts */
  ctx.fillStyle = "#1A365D";
  ctx.font = pw > 300 ? '600 13px "Bitstream Charter", "Charis SIL", Georgia, serif' : '600 11.5px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "left";
  ctx.fillText(title, px, py - 10);

  const c = sim.counts;
  const badgeText = `QSL ${c.qsl_plus + c.qsl_minus} · (0,0) ${c.saddle} · trap ${c.trapped}`;
  ctx.fillStyle = "#484848";
  ctx.font = pw > 300 ? '11.5px "JetBrains Mono", "DejaVu Sans Mono", monospace' : '10px "JetBrains Mono", "DejaVu Sans Mono", monospace';
  ctx.textAlign = "right";
  ctx.fillText(badgeText, px + pw, py - 10);

  /* Ticks & axis labels */
  ctx.fillStyle = "#2B2B2B";
  ctx.font = pw > 300 ? '11.5px "Bitstream Charter", "Charis SIL", Georgia, serif' : '10px "Bitstream Charter", "Charis SIL", Georgia, serif';
  ctx.textAlign = "center";
  for (const v of [-1, 0, 1]) {
    ctx.fillText(String(v), toX(v), py + ph + 13);
  }
  ctx.fillText("χ_b  (U^{cc})", px + pw / 2, py + ph + 28);

  ctx.textAlign = "right";
  for (const v of [-1, 0, 1]) {
    ctx.fillText(String(v), px - 6, toY(v) + 4);
  }
  ctx.save();
  ctx.translate(rx + 12, py + ph / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.textAlign = "center";
  ctx.fillText("χ_0  (U^{00})", 0, 0);
  ctx.restore();

  return { px, py, pw, ph, lim };
}

function initialize() {
  const root = document.getElementById("kmf-relaxation");
  if (!root) return;
  const img = root.querySelector("img");
  const canvas = root.querySelector("canvas");
  const controls = root.querySelector(".kmf-controls");
  const status = root.querySelector(".kmf-readout");
  const ctx = canvas?.getContext("2d");
  if (!img || !canvas || !controls || !status || !ctx) return;

  const regimeSel = root.querySelector("#kmf-rel-regime");
  const viewSel = root.querySelector("#kmf-rel-view");
  const alphaSlider = root.querySelector("#kmf-rel-alpha");
  const alphaOut = root.querySelector('output[for="kmf-rel-alpha"]');
  const stepSlider = root.querySelector("#kmf-rel-step");
  const stepOut = root.querySelector('output[for="kmf-rel-step"]');
  const playBtn = root.querySelector("#kmf-rel-play");
  const prevBtn = root.querySelector("#kmf-rel-prev");
  const nextBtn = root.querySelector("#kmf-rel-next");
  const resetBtn = root.querySelector("#kmf-rel-reset");
  const trailsChk = root.querySelector("#kmf-rel-trails");

  let regime = regimeSel ? regimeSel.value : "smooth";
  let viewMode = viewSel ? viewSel.value : "race";
  let alpha = alphaSlider ? Number(alphaSlider.value) : 0.5;
  let showTrails = trailsChk ? trailsChk.checked : true;
  let stepFloat = 0;
  let playing = false;
  let rafId = null;
  let lastTs = 0;
  let customSeed = null;
  let sims = {};
  let activePanelBox = null;
  const maxSteps = 40;

  function recompute() {
    sims = {};
    for (const m of METHOD_META) {
      sims[m.id] = simulateEnsemble({
        method: m.id,
        regime,
        beta: 10.0,
        alpha,
        maxSteps,
        halfPlaneOnly: true,
      });
    }
    render();
  }

  function formatStatus() {
    const kDisp = Math.round(stepFloat);
    const regLabel = regime === "t0" ? "Exact T = 0 (discontinuous projector)" : "Smooth T = 0.1|K| (β = 10)";
    if (viewMode === "race") {
      const parts = METHOD_META.map((m) => {
        const c = sims[m.id].counts;
        return `${m.short}: QSL ${c.qsl_plus + c.qsl_minus}/${sims[m.id].seedsCount}, saddle ${c.saddle}, trapped ${c.trapped}`;
      });
      return `Step k = ${kDisp} · ${regLabel} · ${parts.join(" | ")}`;
    }
    const sim = sims[viewMode];
    const c = sim.counts;
    const med = sim.medianSteps === null ? "—" : sim.medianSteps.toFixed(1);
    let msg = `Step k = ${kDisp} · ${regLabel} · QSL+ ${c.qsl_plus}, QSL− ${c.qsl_minus}, unstable saddle (0,0) ${c.saddle}, trapped ${c.trapped} (median steps: ${med}).`;
    if (customSeed) {
      const tr = simulateTrajectory(customSeed, { method: viewMode, regime, beta: 10.0, alpha, maxSteps });
      const end = tr.points[Math.min(kDisp, tr.points.length - 1)];
      msg += ` Custom seed (${customSeed[0].toFixed(2)}, ${customSeed[1].toFixed(2)}) -> (${end[0].toFixed(3)}, ${end[1].toFixed(3)}) [${tr.fate}].`;
    }
    return msg;
  }

  function render() {
    const W = canvas.width;
    const H = canvas.height;
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = "#F4EFE3";
    ctx.fillRect(0, 0, W, H);

    if (viewMode === "race") {
      activePanelBox = null;
      const hw = W / 2;
      const hh = H / 2;
      const coords = [
        { x: 0, y: 0, w: hw, h: hh },
        { x: hw, y: 0, w: hw, h: hh },
        { x: 0, y: hh, w: hw, h: hh },
        { x: hw, y: hh, w: hw, h: hh },
      ];
      METHOD_META.forEach((m, idx) => {
        const title = m.id === "picard_damped" ? `Damped Picard (α = ${alpha.toFixed(2)})` : m.label;
        drawPanel(ctx, sims[m.id], stepFloat, coords[idx], { showTrails, halfPlaneOnly: true, title });
      });
    } else {
      const meta = METHOD_META.find((m) => m.id === viewMode) || METHOD_META[1];
      const title = meta.id === "picard_damped" ? `Damped Picard (α = ${alpha.toFixed(2)})` : meta.label;
      const customTraj = customSeed
        ? simulateTrajectory(customSeed, { method: viewMode, regime, beta: 10.0, alpha, maxSteps })
        : null;
      activePanelBox = drawPanel(ctx, sims[viewMode], stepFloat, { x: 0, y: 0, w: W, h: H }, {
        showTrails,
        halfPlaneOnly: true,
        customTraj,
        title,
      });
    }

    if (stepSlider) stepSlider.value = String(Math.round(stepFloat));
    if (stepOut) stepOut.textContent = String(Math.round(stepFloat));
    if (alphaOut) alphaOut.textContent = alpha.toFixed(2);
    const txt = formatStatus();
    status.textContent = txt;
    canvas.setAttribute("aria-label", txt);
  }

  function stopPlay() {
    playing = false;
    if (rafId !== null) cancelAnimationFrame(rafId);
    rafId = null;
    if (playBtn) playBtn.textContent = "Play";
  }

  function tick(ts) {
    if (!playing) return;
    if (!lastTs) lastTs = ts;
    const dt = Math.min(0.08, (ts - lastTs) / 1000);
    lastTs = ts;
    stepFloat += dt * 3.0; /* 3 iterations per second for crisp visual readability */
    if (stepFloat >= maxSteps) {
      stepFloat = maxSteps;
      render();
      stopPlay();
      return;
    }
    render();
    rafId = requestAnimationFrame(tick);
  }

  if (playBtn) {
    playBtn.addEventListener("click", () => {
      if (playing) {
        stopPlay();
      } else {
        if (stepFloat >= maxSteps - 0.05) stepFloat = 0;
        playing = true;
        lastTs = 0;
        playBtn.textContent = "Pause";
        rafId = requestAnimationFrame(tick);
      }
    });
  }
  if (prevBtn) {
    prevBtn.addEventListener("click", () => {
      stopPlay();
      stepFloat = Math.max(0, Math.round(stepFloat) - 1);
      render();
    });
  }
  if (nextBtn) {
    nextBtn.addEventListener("click", () => {
      stopPlay();
      stepFloat = Math.min(maxSteps, Math.round(stepFloat) + 1);
      render();
    });
  }
  if (resetBtn) {
    resetBtn.addEventListener("click", () => {
      stopPlay();
      stepFloat = 0;
      customSeed = null;
      render();
    });
  }
  if (stepSlider) {
    stepSlider.addEventListener("input", () => {
      stopPlay();
      stepFloat = Number(stepSlider.value);
      render();
    });
  }
  if (alphaSlider) {
    alphaSlider.addEventListener("input", () => {
      alpha = Number(alphaSlider.value);
      recompute();
    });
  }
  if (regimeSel) {
    regimeSel.addEventListener("change", () => {
      stopPlay();
      regime = regimeSel.value;
      stepFloat = 0;
      recompute();
    });
  }
  if (viewSel) {
    viewSel.addEventListener("change", () => {
      viewMode = viewSel.value;
      render();
    });
  }
  if (trailsChk) {
    trailsChk.addEventListener("change", () => {
      showTrails = trailsChk.checked;
      render();
    });
  }
  canvas.addEventListener("click", (ev) => {
    if (!activePanelBox) return;
    const rect = canvas.getBoundingClientRect();
    const sx = ((ev.clientX - rect.left) / rect.width) * canvas.width;
    const sy = ((ev.clientY - rect.top) / rect.height) * canvas.height;
    const { px, py, pw, ph, lim } = activePanelBox;
    if (sx < px || sx > px + pw || sy < py || sy > py + ph) return;
    const cb = ((sx - px) / pw) * 2 * lim - lim;
    const c0 = lim - ((sy - py) / ph) * 2 * lim;
    customSeed = [Math.max(-1, Math.min(1, cb)), Math.max(-1, Math.min(1, c0))];
    render();
  });

  recompute();
  img.hidden = true;
  canvas.hidden = false;
  controls.hidden = false;
}

if (typeof document !== "undefined") {
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, { once: true });
  } else {
    initialize();
  }
}
