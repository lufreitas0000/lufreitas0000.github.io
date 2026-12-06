import test from "node:test";
import assert from "node:assert/strict";

import { PRESETS, t2g5SecondOrderExchange } from "../../site/assets/js/kd_superexchange_explorer.mjs";

test("t2g5SecondOrderExchange matches exact rational Jackeli-Khaliullin and 66-state Fock benchmarks to 1e-9 meV", () => {
  // Pure t2 = 0.25, U = 4.0, J_H = 0.6 => J = Gamma = Gamma' = 0, K = -8*0.6*0.0625 / (3*2.2*3.4) = -13.3689839572 meV
  const jk = t2g5SecondOrderExchange(PRESETS.jackeli);
  assert.ok(Math.abs(jk.J) < 1e-12);
  assert.ok(Math.abs(jk.Gamma) < 1e-12);
  assert.ok(Math.abs(jk.GammaPrime) < 1e-12);
  assert.ok(Math.abs(jk.K - -13.368983957219251) < 1e-9);

  // alpha-RuCl3 34-state projector reference (U=3.0, J_H=0.48, t1=0.05, t2=0.16, t3=-0.19, t4=-0.02)
  const ru = t2g5SecondOrderExchange(PRESETS.rucl3);
  assert.ok(Math.abs(ru.J - -2.4564324564324562) < 1e-9);
  assert.ok(Math.abs(ru.K - -1.953601953601953) < 1e-9);
  assert.ok(Math.abs(ru.Gamma - 8.465608465608465) < 1e-9);
  assert.ok(Math.abs(ru.GammaPrime - -0.5209605209605209) < 1e-9);

  // Na2IrO3 34-state projector reference (U=2.0, J_H=0.30, t1=0.05, t2=0.25, t3=-0.20, t4=-0.01)
  const ir = t2g5SecondOrderExchange(PRESETS.na2iro3);
  assert.ok(Math.abs(ir.J - -2.721148132912839) < 1e-9);
  assert.ok(Math.abs(ir.K - -17.782531194295902) < 1e-9);
  assert.ok(Math.abs(ir.Gamma - 17.868092691622106) < 1e-9);
  assert.ok(Math.abs(ir.GammaPrime - -0.7130124777183601) < 1e-9);
});

test("scalar bias scales K, Gamma, and GammaPrime by the exact universal enhancement factor", () => {
  const base = t2g5SecondOrderExchange(PRESETS.rucl3);
  const biased = t2g5SecondOrderExchange(PRESETS.biased);
  assert.ok(biased.enhancement > 1.04);
  assert.ok(Math.abs(biased.K / base.K - biased.enhancement) < 1e-12);
  assert.ok(Math.abs(biased.Gamma / base.Gamma - biased.enhancement) < 1e-12);
  assert.ok(Math.abs(biased.GammaPrime / base.GammaPrime - biased.enhancement) < 1e-12);

  // High Hund ratio + large safe bias remains finite and smooth (> 2.6, no artificial ceiling)
  const high = t2g5SecondOrderExchange({ ...PRESETS.rucl3, jhRatio: 0.24, deltaRatio: 0.22 });
  assert.ok(Number.isFinite(high.enhancement) && high.enhancement > 3.5);
});

test("t2g5SecondOrderExchange rejects invalid U, J_H/U >= 1/3, or |delta| >= Delta_1", () => {
  assert.throws(() => t2g5SecondOrderExchange({ U: 0, jhRatio: 0.1 }), RangeError);
  assert.throws(() => t2g5SecondOrderExchange({ U: 3.0, jhRatio: 0.34 }), RangeError);
  assert.throws(() => t2g5SecondOrderExchange({ U: 3.0, jhRatio: 0.16, deltaRatio: 0.55 }), RangeError);
});
