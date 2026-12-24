"use strict";
// Probability and timing models for Reference, Spacing, Arc and Rails.
// The high-precision gamma integrals are the rounded results of the research replays.
const R86 = (() => {
  const d = 2*Math.atan(1/64), span = Math.PI-2*d;
  const L = 2*(1-Math.sin(d)+Math.cos(d))/span;
  const target = .83578970, Z = .819298764;
  const scalar = 2*Math.cos(d)/span;
  function fraction(x) {
    if (!Number.isFinite(x) || x<0 || x>1) throw RangeError("Use a number from zero to one.");
    return x;
  }
  // For a wrong reference, B(t)/B(t exp(eta)) has real mean under the two
  // symmetries t -> 1/t and eta -> -eta. Midpoint integral in phi and eta.
  function inverse(n=1024,m=1024) {
    let sum=0;
    for(let i=0;i<n;i++) {
      const t=Math.tan((d+span*(i+.5)/n)/2), x=(t*t-1)/(t*t+1), y=-2*t/(1+t*t);
      for(let j=0;j<m;j++) {
        const k=t*Math.exp(((j+.5)/m-.5)/4);
        sum+=(x*(k*k-1)-y*2*k)/(1+k*k);
      }
    }
    return sum/n/m;
  }
  const wrong=inverse();
  // A random mechanism chooses a fixed or a drifting reference independently
  // on each arm. A shared draw, when requested, duplicates the whole arm.
  function arc(swap,common) {
    fraction(swap);fraction(common);
    const re=swap*wrong, im=-(1-swap)*scalar;
    const independent=(1+re*re+im*im)/2;
    return {re,im,independent,p:common+(1-common)*independent};
  }
  function rails(vis) {
    fraction(vis);
    const positive = z => (1+vis*z/L)/2;
    return {cap:positive(.67),floor:positive(.80),nominal:positive(Z),
      mid:positive(.735),gap:.13*vis/(2*L)};
  }
  // Worst-case additive systematic bias in observed Z, after an independently
  // calibrated uniform coherence visibility. Input is a raw number, not a percent.
  function plan(vis,n,bias) {
    fraction(vis);fraction(bias);
    if(!Number.isSafeInteger(n)||n<1)throw RangeError("Enter a positive whole number of launches.");
    const margin=.065*vis-bias;
    const exponent=n*Math.max(margin,0)**2/(2*L*L);
    const needed=margin>0?Math.ceil(2*L*L*Math.log(100)/(margin*margin)):Infinity;
    return {mid:rails(vis).mid,margin,needed,risk:Math.exp(-exponent)};
  }
  function interval(vis,n,bias,count) {
    const design=plan(vis,n,bias);
    if(!Number.isSafeInteger(count)||count<0||count>n)
      throw RangeError("Positive outcomes must be a whole number between zero and the launch count.");
    if(!vis)throw RangeError("At zero visibility the output carries no signal.");
    const z=L*(2*count/n-1)/vis;
    const e=(L*Math.sqrt(2*Math.log(40)/n)+bias)/vis;
    return {z,lo:z-e,hi:z+e,mid:design.mid};
  }
  const spacing=[[100000,.06,.54,.014],[200000,.05,.61,.005],[500000,.03,.67,.0015],
    [1000000,.02,.70,.00063],[2000000,.02,.76,.00029],[10000000,.01,.83,.000049]];
  function packet(i) {
    if(!Number.isInteger(i)||i<0||i>=spacing.length)throw RangeError("Unknown launch design.");
    const [space,width,rho,bound]=spacing[i];
    const re=-7/25, im=24/25;
    const plus=(1+(re-im)/Math.SQRT2)/2,minus=(1+(re+im)/Math.SQRT2)/2;
    return {space,width,rho,bound,plus,minus,quad:2*Math.SQRT2*bound};
  }
  return {L,target,Z,arc,rails,plan,interval,packet,wrong,scalar,inverse};
})();
if(typeof module!=="undefined")module.exports=R86;
