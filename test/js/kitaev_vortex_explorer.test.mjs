import test from "node:test";
import assert from "node:assert/strict";

import {
  KITAEV_TWO_VISON_GAP,
  chiralMzmDataset,
  deconfinementBicScore,
  lahtinenEnvelope,
  visonPotentialDataset,
} from "../../site/assets/js/kitaev_vortex_explorer.mjs";

test("visonPotentialDataset verifies L=6 Lieb restoration and L=8 Kitaev plateau", () => {
  const l6 = visonPotentialDataset(6);
  assert.equal(l6.resClass, "3|L");
  const r3 = l6.points.find((p) => p.r === 3);
  assert.ok(r3.vScmft < -0.14 && r3.vProj > 0.26, "Exact P_G must cure negative unprojected V_scMFT on L=6");

  const l8 = visonPotentialDataset(8);
  const r4 = l8.points.find((p) => p.r === 4);
  assert.ok(Math.abs(r4.vProj - KITAEV_TWO_VISON_GAP) / KITAEV_TWO_VISON_GAP < 0.03);
  assert.throws(() => visonPotentialDataset(99), RangeError);
});

test("deconfinementBicScore reproduces L=8 Delta_BIC > 17 against fixed sigma_0=0.20 null", () => {
  const bic8 = deconfinementBicScore(8, 0.20);
  assert.equal(bic8.n, 4);
  assert.ok(bic8.deltaBic > 17.0 && bic8.deltaBic < 17.5, `Expected ~17.24, got ${bic8.deltaBic}`);
  assert.ok(Math.abs(bic8.deltaV - 0.1417) < 0.002);
});

test("chiralMzmDataset confirms period-3 intervalley peak at R=3 and monotonic xi contraction", () => {
  const k04 = chiralMzmDataset(0.04);
  const k06 = chiralMzmDataset(0.06);
  const k10 = chiralMzmDataset(0.10);
  assert.ok(k04.xiOsc > k06.xiOsc && k06.xiOsc > k10.xiOsc, "Localization length xi_osc must shrink with kappa");
  for (const ds of [k04, k06, k10]) {
    const p2 = ds.l12Points.find((p) => p.r === 2);
    const p3 = ds.l12Points.find((p) => p.r === 3);
    assert.ok(p3.omOverD > p2.omOverD, `Expected R=3 period-3 bounce > R=2 dip at kappa=${ds.kappa}`);
    assert.ok(ds.deltaBicVsMono > 18.0);
  }
  assert.throws(() => chiralMzmDataset(0.99), RangeError);
});

test("lahtinenEnvelope evaluates positive oscillatory decay and rejects invalid inputs", () => {
  const v0 = lahtinenEnvelope(0, 1.0, 0.0, 2.0);
  assert.ok(Math.abs(v0 - 1.0) < 1e-15);
  const v3 = lahtinenEnvelope(3, 1.0, 0.0, 2.0);
  assert.ok(Math.abs(v3 - Math.exp(-1.5)) < 1e-14);
  assert.throws(() => lahtinenEnvelope(-1, 1.0, 0.0, 2.0), RangeError);
  assert.throws(() => lahtinenEnvelope(1, 1.0, 0.0, 0.0), RangeError);
});
