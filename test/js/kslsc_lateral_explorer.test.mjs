import test from "node:test";
import assert from "node:assert/strict";

import {
  AASEN_CONTINUUM_KAPPA_C,
  unequalVelocityBands,
  unequalVelocityMetrics,
} from "../../site/assets/js/kslsc_lateral_explorer.mjs";

test("unequalVelocityMetrics reproduces exact matched and r=3,5 kink weights and dressed vison cloud", () => {
  const m1 = unequalVelocityMetrics(1.0, 1.0, 1.0, 0.4);
  assert.ok(Math.abs(m1.gapSp - 0.5) < 1e-12);
  assert.ok(Math.abs(m1.xiKink - 2.0) < 1e-12);
  assert.ok(Math.abs(m1.wSC - 0.5) < 1e-12);
  assert.ok(Math.abs(m1.wKSL - 0.5) < 1e-12);

  // Exact unequal-velocity dressed vison ratios at v_SC=3, v_KSL=1, m0=0.8, lam_t=0.4:
  // alpha_SC = lam_t^2 / (2 m0 sqrt(v_SC v_KSL)) = 0.1 / sqrt(3), alpha_KSL = 3 alpha_SC
  // => w_SC = 0.046903, w_KSL = 0.140710, w_v = 0.812387
  const m3 = unequalVelocityMetrics(3.0, 1.0, 0.8, 0.4);
  assert.ok(Math.abs(m3.wSC - 0.25) < 1e-12);
  assert.ok(Math.abs(m3.wKSL - 0.75) < 1e-12);
  assert.ok(Math.abs(m3.dressedVison.wSC - 0.046903) < 1e-5);
  assert.ok(Math.abs(m3.dressedVison.wKSL - 0.140710) < 1e-5);
  assert.ok(Math.abs(m3.dressedVison.wVison - 0.812387) < 1e-5);

  const m5 = unequalVelocityMetrics(5.0, 1.0, 1.0, 0.4);
  assert.ok(Math.abs(m5.wSC - 1 / 6) < 1e-12);
  assert.ok(Math.abs(m5.wKSL - 5 / 6) < 1e-12);
  assert.equal(m5.thresholdInvariant, AASEN_CONTINUUM_KAPPA_C);
});

test("unequalVelocityBands attains exact indirect minimum gap Delta_sp at kMin", () => {
  const vSC = 5.0;
  const vKSL = 1.0;
  const m = 0.8;
  const met = unequalVelocityMetrics(vSC, vKSL, m);
  const atMin = unequalVelocityBands(met.kMin, vSC, vKSL, m);
  assert.ok(Math.abs(atMin.ePlus - met.gapSp) < 1e-12);
  // Neighboring momenta strictly higher on upper branch
  const left = unequalVelocityBands(met.kMin - 0.05, vSC, vKSL, m);
  const right = unequalVelocityBands(met.kMin + 0.05, vSC, vKSL, m);
  assert.ok(left.ePlus > atMin.ePlus);
  assert.ok(right.ePlus > atMin.ePlus);
});

test("unequalVelocityBands and unequalVelocityMetrics reject non-positive velocities or mass", () => {
  assert.throws(() => unequalVelocityBands(0, 0, 1, 0.8), RangeError);
  assert.throws(() => unequalVelocityBands(0, 1, -1, 0.8), RangeError);
  assert.throws(() => unequalVelocityMetrics(1, 1, 0), RangeError);
  assert.throws(() => unequalVelocityMetrics(1, 1, 0.8, -0.1), RangeError);
});
