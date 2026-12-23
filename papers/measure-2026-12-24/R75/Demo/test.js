"use strict";
const assert=require("node:assert/strict");
const lab=require("./model.js");
let tally=0,drop=0;
for(const [q,vals] of [[1,[11364,11370]],[0,[10403,10408]],[-1,[9579,9584]],[-2,[8865,8870]]]){
 let bad=0,n=0;
 for(const sign of [1,-1]){
   for(let j=0;j<128;j++)for(let t=-8;t<=8;t++){
     let r=lab.measure(q,sign,j,t,true);
     let w=lab.measure(q,sign,j,t,false);
     assert.equal(r.label,q);
     if(t===0)assert.equal(r.bin,vals[sign===1?0:1]);
     bad+=Number(w.label===q);
     drop+=Number(w.label===null);
     n++;
   }
 }
 assert.equal(n,4352);
 assert.equal(bad,68);
 tally+=n;
}
assert.equal(drop,4046+4031+4114+4148);
assert.ok(Math.abs(lab.ceiling-0.574741345)<1e-9&&Math.abs(lab.time-101608.009819)<.00001);
console.log(tally,"nominal shift combinations. All four labels passed with pilot and 272 cases passed without it.");
