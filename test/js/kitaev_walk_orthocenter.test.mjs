import test from "node:test";
import assert from "node:assert/strict";

import {
  agmCompleteEllipticKFromComplementary,
  densityP3,
  walkAndOrthocenter,
} from "../../site/assets/js/kitaev_walk_orthocenter.mjs";

test("agmCompleteEllipticKFromComplementary matches exact K(0) = pi/2 and K(1/2)", () => {
  assert.ok(Math.abs(agmCompleteEllipticKFromComplementary(1.0) - Math.PI / 2) < 1e-14);
  // K(1/2) = Gamma(1/4)^2 / (4 sqrt(pi)) = 1.8540746773013719
  assert.ok(Math.abs(agmCompleteEllipticKFromComplementary(0.5) - 1.8540746773013719) < 1e-13);
});

test("densityP3 matches Borwein elliptic landmarks and Python oracle values", () => {
  assert.equal(densityP3(0.0), 0.0);
  // Band-edge step jump sqrt(3) / (2 pi)
  assert.ok(Math.abs(densityP3(3.0) - Math.sqrt(3) / (2 * Math.PI)) < 1e-15);
  // Dirac linear slope p_3(r) ~ 2r / (pi sqrt(3)) as r -> 0+
  const rSmall = 1e-4;
  const relDirac = Math.abs(densityP3(rSmall) / ((2 * rSmall) / (Math.PI * Math.sqrt(3))) - 1.0);
  assert.ok(relDirac < 1e-5, `Dirac asymptotic relative err=${relDirac}`);
  // Van Hove logarithmic asymptotic -3/(2 pi^2) ln|r-1| near r = 1 +- 1e-5
  const pBelow = densityP3(1.0 - 1e-5);
  const pAbove = densityP3(1.0 + 1e-5);
  assert.ok(pBelow > 1.7 && pAbove > 1.7);
  assert.ok(Math.abs(pBelow - pAbove) < 0.02);
  // Singularity-canceling u^2 quadrature: int_0^1 p_3(1-u^2) 2u du + int_0^1 p_3(1+2u^2) 4u du = 1
  const N = 1000;
  let sum = 0.0;
  for (let i = 0; i < N; i += 1) {
    const u = (i + 0.5) / N;
    sum += (densityP3(1 - u * u) * 2 * u + densityP3(1 + 2 * u * u) * 4 * u) / N;
  }
  assert.ok(Math.abs(sum - 1.0) < 2e-6, `p_3 normalization=${sum}`);
});

test("walkAndOrthocenter verifies Sylvester altitude orthogonality and Euler line across regimes", () => {
  // Dirac K: (2pi/3, -2pi/3) -> r = 0, g_H = +3 sqrt(3) / 2 = +2 Area_signed
  const dirac = walkAndOrthocenter((2 * Math.PI) / 3, (-2 * Math.PI) / 3);
  assert.ok(dirac.r < 1e-14);
  assert.equal(dirac.regime, "dirac");
  assert.ok(Math.abs(dirac.gH - (3 * Math.sqrt(3)) / 2) < 1e-14);
  assert.ok(Math.abs(dirac.signedArea - (3 * Math.sqrt(3)) / 4) < 1e-14);

  // Right triangle (pi/2, pi): vertices (1,0), (0,1), (-1,0) -> signedArea = +1, g_H = +2
  const rightTri = walkAndOrthocenter(Math.PI / 2, Math.PI);
  assert.ok(Math.abs(rightTri.signedArea - 1.0) < 1e-14);
  assert.ok(Math.abs(rightTri.gH - 2.0) < 1e-14);

  // van Hove M: (pi, 0) -> r = 1, g_H = 0
  const vh = walkAndOrthocenter(Math.PI, 0.0);
  assert.ok(Math.abs(vh.r - 1.0) < 1e-14);
  assert.equal(vh.regime, "van-hove");
  assert.ok(Math.abs(vh.gH) < 1e-14);

  // Band edge Gamma: (0, 0) -> r = 3
  const edge = walkAndOrthocenter(0.0, 0.0);
  assert.ok(Math.abs(edge.r - 3.0) < 1e-14);
  assert.equal(edge.regime, "band-edge");

  // Generic acute & obtuse points: Sylvester orthogonality, Euler line OH = 3 OG, and direct cross-product signed area
  for (const [k1, k2, expectedRegime] of [
    [1.75, -2.05, "acute"],
    [0.85, -1.15, "obtuse"],
  ]) {
    const st = walkAndOrthocenter(k1, k2);
    assert.equal(st.regime, expectedRegime);
    assert.ok(st.orthoResidual < 1e-14, `orthoResidual=${st.orthoResidual}`);
    assert.ok(Math.abs(st.H[0] - 3 * st.G[0]) < 1e-14);
    assert.ok(Math.abs(st.H[1] - 3 * st.G[1]) < 1e-14);
    const crossArea =
      0.5 *
      ((st.z2[0] - st.z1[0]) * (st.z3[1] - st.z1[1]) -
        (st.z2[1] - st.z1[1]) * (st.z3[0] - st.z1[0]));
    assert.ok(Math.abs(st.signedArea - crossArea) < 1e-14, `signedArea=${st.signedArea} vs cross=${crossArea}`);
  }
});

test("densityP3 rejects out-of-domain inputs", () => {
  assert.throws(() => densityP3(-0.1), RangeError);
  assert.throws(() => densityP3(3.1), RangeError);
  assert.throws(() => densityP3(Number.NaN), RangeError);
});
