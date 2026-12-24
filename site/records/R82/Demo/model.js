/* R82. Sharp rapidities, independent channel coins and a fair choice of order. */
(function (root) {
  "use strict";
  const presets = {
    coherent: [1.5, 3, 1, 1],
    swaps: [1.5, 3, 0, 0],
    scale: [1.5, 1, 1, 1],
    sign: [1.5, 3, 1, -1],
    conjugate: [1.5, 3, -1, -1]
  };

  function predict(x, z, h, k) {
    if (![x,z,h,k].every(Number.isFinite) || x <= 0 || z <= 0 ||
        Math.abs(h) > 1 || Math.abs(k) > 1) throw new RangeError("Invalid scattering inputs");
    const scale = 3 / (8 * (1+x*x)**2 * (1+z*z));
    const terms = [
      scale * 2*x*x * (1-h*h) * (1+z*z),
      scale * 4*x*x * h*h * (1-k*k),
      scale * (z-2*h*k*x)**2
    ];
    const excess = terms[0] + terms[1] + terms[2];
    return { p: 1/(1+x*x), q: 1/(1+z*z), terms, excess, mean: 0.25 + excess,
      meter: 0.25 + (16/81)*excess };
  }

  // Direct propagation in the single excitation basis. The other polarization
  // gives the same result by flipping every bit. Cancel common denominators last.
  function orders(x, z, h, k) {
    const means = [0,0];
    for (const a of [-1,1]) for (const b of [-1,1]) for (const c of [-1,1]) {
      const weight = (1+a*h)*(1+b*k)*(1+c*h)/8;
      if (!weight) continue;
      const gates = [[x,a,[1,0,2]], [z,b,[2,1,0]], [x,c,[0,2,1]]];
      for (let order=0; order<2; order++) {
        let v = [[1,0],[-1,0],[0,0]];
        for (const [t,s,swap] of gates) {
          v = v.map(([r,i],j) => [t*r+s*v[swap[j]][1], t*i-s*v[swap[j]][0]]);
        }
        const norm = (v[0][0]-v[2][0])**2 + (v[0][1]-v[2][1])**2;
        means[order] += weight * norm / (4*(1+x*x)**2*(1+z*z));
        gates.reverse();
      }
    }
    return means;
  }
  const api = { predict, orders, presets };
  if (typeof module === "object") module.exports = api;
  else root.Scattering = api;
})(globalThis);
