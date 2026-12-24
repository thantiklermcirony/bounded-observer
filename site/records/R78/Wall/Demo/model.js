/* A two-branch clock and one supporting line of the recorded-path model. */
(function(root) {
  'use strict';
  const K = 7.526918518432732;
  const S = Math.sinh(Math.PI/2);
  const C = Math.cosh(Math.PI/2);
  const cap = C/(K-S);
  const wall = a => (C+S*a)/K;
  const margin = (a,b) => K*b-S*a-C;
  const targets = Object.freeze({root:1/Math.sqrt(3), half:0.5});

  function prepare(q) {
    if (!Object.values(targets).includes(q)) throw new RangeError('Unknown target');
    // cos(u) / cosh(u) decreases continuously from 1 to 0 on this bracket.
    let lo=0, hi=Math.PI/2;
    for (let i=0;i<60;i++) {
      const u=(lo+hi)/2;
      if (Math.cos(u)>q*Math.cosh(u)) lo=u;
      else hi=u;
    }
    const u=(lo+hi)/2;
    const A=Math.tanh(u), B=Math.sin(u)/Math.cosh(u);
    const h=q*(A+B)/(1-q*q), k=q*(A-B)/(1-q*q);
    // The readout is fixed within each target. Only the coherence changes.
    function at(gamma) {
      if (!Number.isFinite(gamma) || gamma<0 || gamma>1)
        throw new RangeError('Visibility must be in [0,1]');
      const a=h*A-gamma*k*B, b=h*B+gamma*k*A;
      const gap=margin(a,b);
      // Suppress roundoff where the exact affine path crosses the line.
      const side=Math.abs(gap)<3e-14 ? 0 : Math.sign(gap);
      return Object.freeze({a,b,v:q,gamma,gap,side});
    }
    const start=at(0), end=at(1);
    const crossing=-start.gap/(k*(K*A+S*B));
    return Object.freeze({q,u,A,B,h,k,start,end,crossing,at});
  }

  // Equal data scales on both axes of the magnified plot.
  const plot=Object.freeze({
    x:a=>68+1800*(a-0.40), y:b=>430-1800*(b-0.40),
    left:0.40, right:0.70, bottom:0.40, top:0.62
  });
  const model=Object.freeze({K,S,C,cap,wall,margin,targets,prepare,plot});
  if (typeof module!=='undefined' && module.exports) module.exports=model;
  else root.ClockWall=model;
})(globalThis);
