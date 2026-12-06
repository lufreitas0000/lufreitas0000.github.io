import assert from "node:assert/strict";
import test from "node:test";
import {
  U_BAR_EXACT,
  energyDensity,
  evalPhi,
  simulateEnsemble,
  simulateTrajectory,
} from "../../site/assets/js/kitaev_relaxation_flow.mjs";

test("exact T=0 pure-Kitaev fixed points and Quadrant-I period-2 cycle", () => {
  const fpPlus = evalPhi(1.0, -U_BAR_EXACT, "t0");
  assert.ok(Math.abs(fpPlus[0] - 1.0) < 1e-14);
  assert.ok(Math.abs(fpPlus[1] + U_BAR_EXACT) < 1e-14);

  const fpMinus = evalPhi(-1.0, U_BAR_EXACT, "t0");
  assert.ok(Math.abs(fpMinus[0] + 1.0) < 1e-14);
  assert.ok(Math.abs(fpMinus[1] - U_BAR_EXACT) < 1e-14);

  assert.ok(Math.abs(energyDensity(1.0, -U_BAR_EXACT) + 0.19682465469) < 1e-9);
  assert.equal(energyDensity(0, 0), 0);

  const trapped = simulateTrajectory([0.6, 0.4], { method: "picard_plain", regime: "t0", maxSteps: 20 });
  assert.equal(trapped.converged, false);
  assert.equal(trapped.fate, "trapped");

  const converged = simulateTrajectory([0.6, -0.4], { method: "picard_plain", regime: "t0", maxSteps: 20 });
  assert.equal(converged.converged, true);
  assert.equal(converged.convergedStep, 1);
  assert.equal(converged.fate, "qsl_plus");
});

test("smooth finite-T (beta=10): Damped Picard avoids saddle while DIIS and Broyden capture (0,0)", () => {
  const plain = simulateEnsemble({ method: "picard_plain", regime: "smooth", beta: 10.0, maxSteps: 80 });
  assert.equal(plain.counts.qsl_plus, 90);
  assert.equal(plain.counts.trapped, 100);

  const damped = simulateEnsemble({ method: "picard_damped", regime: "smooth", beta: 10.0, alpha: 0.5, maxSteps: 80 });
  assert.equal(damped.counts.qsl_plus + damped.counts.qsl_minus, 190);
  assert.equal(damped.counts.saddle, 0);
  assert.equal(damped.counts.trapped, 0);

  const diis = simulateEnsemble({ method: "diis", regime: "smooth", beta: 10.0, alpha: 0.5, maxSteps: 80 });
  assert.equal(diis.counts.trapped, 0);
  assert.ok(diis.counts.saddle >= 60, `Expected substantial DIIS saddle capture, got ${diis.counts.saddle}`);
  assert.ok(diis.medianSteps < damped.medianSteps / 2, "DIIS should converge >2x faster than damped Picard");

  const broyden = simulateEnsemble({ method: "broyden", regime: "smooth", beta: 10.0, alpha: 0.5, maxSteps: 80 });
  assert.equal(broyden.counts.trapped, 0);
  assert.ok(broyden.counts.saddle >= 25, `Expected Broyden saddle capture, got ${broyden.counts.saddle}`);
});

test("exact T=0 ensemble: Damped Picard, DIIS, and Broyden break Plain Picard trapping", () => {
  const plain = simulateEnsemble({ method: "picard_plain", regime: "t0", maxSteps: 60 });
  const damped = simulateEnsemble({ method: "picard_damped", regime: "t0", alpha: 0.5, maxSteps: 60 });
  const broyden = simulateEnsemble({ method: "broyden", regime: "t0", alpha: 0.5, maxSteps: 60 });
  assert.equal(plain.counts.trapped, 100);
  assert.ok(damped.counts.trapped < plain.counts.trapped);
  assert.ok(broyden.counts.trapped < damped.counts.trapped);
  assert.ok(damped.counts.qsl_minus > 0, "Damped Picard peels upper seeds into Z2 gauge-equivalent QSL-");
});
