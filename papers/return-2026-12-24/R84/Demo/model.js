"use strict";
const drive=a=>(1-Math.cos(6*a))/2;
function solve(T,ratio) {
  if(!(T>=128&&ratio>=1)) throw RangeError("T ≥ 128 and t/T ≥ 1 are required.");
  const a=(1-Math.cos(Math.PI*(Math.sqrt(97)-Math.sqrt(73))/2))/2;
  const r=(1-Math.cos(Math.PI*(Math.sqrt(73)-7)/2))/2;
  const u=(1+1/ratio)/T;
  const fourth=x=>16*x**4/3465-1184*x**3/3465+1684*x*x/165-12020*x/77+353931/308;
  function bounds(a,b,div) {
    const t=u*(b-a)/Math.sqrt(99)/div;
    const e=u*u*(Math.sqrt(fourth(a))+Math.sqrt(fourth(b)))/8/div;
    return [Math.max(0,t-e)**2,(t+e)**2];
  }
  const miss=bounds(18-3*Math.SQRT2,18+3*Math.SQRT2,2);
  const w=bounds(12,30,1);
  return {a,r,gap:r-a,u,margin:4*u,miss,d:miss.map((p,i)=>p+w[i]/3)};
}
function assess(a,n,r,m,bias){
  if(![a,n,r,m].every(Number.isSafeInteger)||a<0||r<0||n<1||m<1||a>n||r>m||
      !Number.isFinite(bias)||bias<0||bias>1)throw RangeError("Check counts and the per-rate bias bound.");
  const x=2*r/m-a/n;
  const err=Math.sqrt(Math.log(40)*(4/m+1/n)/2)+3*bias;
  return {x,low:x-err,high:x+err};
}
if(typeof module!=="undefined")module.exports={drive,solve,assess};