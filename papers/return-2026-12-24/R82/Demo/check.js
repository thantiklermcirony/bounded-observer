"use strict";
const assert = require("node:assert/strict");
const { predict, orders, presets } = require("./model.js");
let worst = 0, count = 0;
for (const x of [0.25,0.37,0.5,0.81,1,1.5,2.75,3]) {
  for (const z of [0.25,0.5,1,1.01,2*x,3,4.75,6]) {
    for (const h of [-1,-0.95,-0.5,0,0.25,0.99,1]) {
      for (const k of [-1,-0.77,-0.33,0,0.5,0.75,1]) {
        const model = predict(x,z,h,k);
        const [l,r] = orders(x,z,h,k);
        const diff = Math.abs(model.mean - (l+r)/2);
        worst = Math.max(worst,diff);
        assert.ok(diff < 1e-13);
        assert.ok(model.terms.every(v => v >= 0));
        assert.equal(model.excess === 0, Math.abs(h) === 1 && h === k && z === 2*x);
        assert.ok([l,r,model.mean].every(v => v >= -1e-14 && v <= 1+1e-14));
        count++;
      }
    }
  }
}
console.log("PASS",count,"direct order comparisons, nonnegative terms and equality cases");
console.log("Maximum absolute fair mean error",worst);
for (const [name,values] of Object.entries(presets)) {
  const m = predict(...values);
  console.log(name, "p, q, L, R, mean", [m.p,m.q,...orders(...values),m.mean].map(v=>v.toFixed(8)).join(" "));
}
for (const key of ["p","q"]) {
  assert.equal(predict(...presets.swaps)[key],predict(...presets.coherent)[key]);
}
const swaps = predict(...presets.swaps);
assert.ok(Math.abs(swaps.mean-1493/3380)<1e-14);
assert.ok(Math.abs(swaps.meter-973/3380)<1e-14);
assert.equal(predict(...presets.coherent).meter, 0.25);
console.log("PASS detector marginal calibration at gain 16/81");
assert.throws(() => predict(0,1,1,1), RangeError);
assert.throws(() => predict(1,1,1,1.1), RangeError);
assert.throws(() => predict(1,NaN,1,1), RangeError);
console.log("PASS same pair calibration and invalid inputs");
