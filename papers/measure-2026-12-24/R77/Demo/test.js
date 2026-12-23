"use strict";
const {run,infer}=require('./model.js');
const assert=require('node:assert/strict');
function near(a,b){assert.ok(Math.abs(a-b)<1e-10);}
let n=0;
for(const mode of [0,1,2])for(let i=10;i<=50;i++)for(const t of [-.5,-.25,0,.25,.5]){
  const h=i/100, g=t/h;
  const obs=run(mode,h,g);
  const fit=infer(obs);
  near(fit.h,h); near(fit.gain,g); near(fit.t,t); near(fit.residual,0);
  near(fit.contrast, Math.tanh(4*Math.atanh(h)));
  for(const p of [...obs.opposed.flat(),...obs.common]) assert.ok(p>=-1e-14 && p<=1+1e-14);
  n++;
}
const first=run(2,.5,1),second=run(2,.25,2);
first.opposed.flat().forEach((a,i)=>near(a,second.opposed.flat()[i]));
near(first.common[0],.1);near(first.common[1],.9);
near(second.common[0],9/34);near(second.common[1],25/34);
near(run(0,.5,1).opposed[0][0],.056962025316455694);
assert.equal(run(1,.5,1).opposed[0][0].toFixed(8),"0.32362050");
console.log(n+" inversions, probability ranges, holdouts and paired comparisons passed.");
