"use strict";
const R88 = (() => {
  const end = 12;
  const phi = (1 + Math.sqrt(5)) / 2;
  const step = 2 * Math.log(phi);
  const origin = 3 * Math.log(phi);
  const hRange = Array.from({length: end + 1}, (_, h) => h);

  function trajectory(flip) {
    let a = 1, b = 1;
    const rows = [];
    for (let h = 0; h <= end + 2; ++h) {
      rows.push({h, a, b, total: a + b, D: a*a + b*b});
      [a, b] = [a + b, flip ? a : b];
    }
    return rows.slice(0, -1).map((row, i) => {
      const nextD = rows[i+1].D;
      const J = 2 * nextD - 3 * row.D;
      const z = J / (Math.sqrt(5) * row.D);
      // atanh(z) = log((sqrt(5) D + J)/2) when 5D² − J² = 4.
      // The direct atanh loses accuracy when z is extremely close to 1.
      const rap = flip ? Math.log((Math.sqrt(5)*row.D + J)/2) : Math.atanh(z);
      return Object.freeze({...row, J, z, rap, nextD});
    });
  }
  const flip = Object.freeze(trajectory(true)), hold = Object.freeze(trajectory(false));

  // Round J / (sqrt(5) D) exactly. At each half-unit boundary compare squares.
  function display(row, places) {
    if (!Number.isInteger(places) || places < 0 || places > 14)
      throw RangeError("Choose zero to fourteen decimal places.");
    const scale = 10n ** BigInt(places);
    const U = (2n * BigInt(row.J) * scale) ** 2n;
    const W = 5n * BigInt(row.D) ** 2n;
    let lo = 0n, hi = scale;
    while (lo < hi) {
      const mid = (lo + hi) / 2n;
      if (U < W * (2n*mid + 1n) ** 2n) hi = mid;
      else lo = mid + 1n;
    }
    const number = lo.toString().padStart(places+1, "0");
    const sign = row.J < 0 && lo !== 0n ? "−" : "";
    return sign + (places ? number.slice(0,-places) + "." + number.slice(-places) : number);
  }

  function view(h, digits, budget) {
    if (!hRange.includes(h) || !Number.isInteger(budget) || budget < 2)
      throw RangeError("Select a valid horizon and state budget.");
    const selected = flip[h];
    const readings = hRange.map(t => display(flip[t], digits));
    const matches = hRange.filter(t => readings[t] === readings[h]);
    const peer = matches.length === 1 ? (h === end ? h-1 : h+1) :
      matches.find(t => t > h) ?? h-1;
    const describe = rows => {
      const r = rows[h], next = rows[h + 1];
      return {...r, next, bits: Math.ceil(Math.log2(r.total)), delta: budget-r.total,
        predicted: 3*r.nextD - r.D, actual: next.nextD,
        increment: next.rap-r.rap, rounded: display(r,digits)};
    };
    return {h, digits, budget, matches, peer, readings,
      flip: describe(flip), hold: describe(hold),
      recovered: Math.max(0, Math.round((selected.rap-origin)/step))};
  }
  return Object.freeze({end, step, phi, origin, hRange: Object.freeze(hRange),
    flip, hold, display, view});
})();
if (typeof module !== "undefined") module.exports = R88;
