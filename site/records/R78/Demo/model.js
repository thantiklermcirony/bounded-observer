/* One fixed positive branch. No measured data or fitted parameters. */
(function (root) {
  'use strict';
  const b = Math.log(2);
  const cases = Object.freeze({
    unit: Object.freeze({gain: 1, swappable: false, common: false}),
    meter: Object.freeze({gain: 2, swappable: true, common: true}),
    signal: Object.freeze({gain: 2, swappable: false, common: false})
  });
  function calculate({scenario = 'meter', thermal = true, drift = true,
                      park = true, swap = true} = {}) {
    if (!Object.prototype.hasOwnProperty.call(cases, scenario))
      throw new RangeError('Unknown scenario');
    const {gain, swappable, common} = cases[scenario];
    const m = scenario !== 'unit' && thermal ? 0.5 : 1;
    const h = scenario !== 'unit' && drift ? 1 : 0;
    const gt = gain * m;
    const gf = gain - h;
    const gp = common ? gain : gf;
    const gs = swappable ? gain : gt;
    if (!(gt > 0 && 2*b*gf < Math.PI && gp*b < Math.PI && gs > 0))
      throw new RangeError('Outside the positive phase branch');
    const D = 32/(gt*(1+gt*gt));
    const P = 2*b*gf;
    const C = park ? Math.cos(b*gp) : null;
    const Q = swap ? 6/gs : null;
    const cross = D*P*(P*P+4*b*b)/(256*b**3);
    const implied = Object.freeze({
      D: gt, P: P/(2*b), C: park ? Math.acos(C)/b : null, Q: swap ? 6/Q : null
    });
    const visible = Object.entries(implied).filter(([,v]) => v !== null);
    const separates = Object.freeze(visible.filter(([,v]) => Math.abs(v-1) > 1e-9)
                                              .map(([k]) => k));
    return Object.freeze({scenario,gain,b,m,h,D,P,C,Q,cross,implied,separates,
                          count: visible.length,agree: Math.abs(cross-1) < 1e-10});
  }
  const model = Object.freeze({b, cases, calculate});
  if (typeof module !== 'undefined' && module.exports) module.exports = model;
  else root.Calibration = model;
})(globalThis);
