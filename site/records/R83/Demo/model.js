"use strict";
function certificate(l,r,h) {
  if (![l,r,h].every(t=>Number.isFinite(t)&&t>=0&&t<=1)) throw RangeError("rates");
  const c=r-l,d=1+6*h-10*c;
  return {c,d};
}
function prediction(bad,random) {
  if (![bad,random].every(t=>Number.isFinite(t)&&t>=0&&t<=1)) throw RangeError("weights");
  const l=(1-random)/8+random/4, r=(1-random)*3/8+random/4;
  const h=(1-random)*(1+bad)/4+random*735/2048;
  return {l,r,h,...certificate(l,r,h)};
}
function fromCounts(rows,systematic) {
  if (!Number.isFinite(systematic)||systematic<0||systematic>1||rows.length!==3||
      !rows.every(([k,n])=>Number.isSafeInteger(k)&&Number.isSafeInteger(n)&&n>0&&k>=0&&k<=n))
    throw RangeError("Use three valid counts and an error rate between 0 and 1.");
  const [l,r,h]=rows.map(([k,n])=>k/n);
  const {c,d}=certificate(l,r,h);
  // Simultaneous two-sided Hoeffding intervals by union bound.
  const delta=rows.reduce((tot,[,n],i)=>tot+[10,10,6][i]*(Math.sqrt(Math.log(6/.05)/(2*n))+systematic),0);
  return {l,r,h,c,d,delta,upper:d+delta};
}
if(typeof module!=="undefined") module.exports={prediction,certificate,fromCounts};
