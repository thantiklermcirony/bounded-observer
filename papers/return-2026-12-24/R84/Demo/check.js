"use strict";
const assert=require("node:assert/strict");
const {drive,solve,assess}=require("./model.js");
for(let t=0;t<=1000;t++){
  const a=Math.PI*t/1000;
  assert.ok(Math.abs(drive(a)-Math.sin(3*a)**2)<1e-12);
}
const p=solve(1024,1);
assert.ok(p.gap>0.14674215&&p.gap-p.margin>.138);
assert.ok((p.r+p.a)/2>.8037565&&p.gap/2>.07337);
const cases=[[1,6839781,7032515,48132783,48970521],
[2,3860846,3942156,27133357,27486779],
[Infinity,1721928,1746021,12085374,12190092]];
for(const [t,...expected] of cases){
 const {miss,d}=solve(1024,t);
 [...miss,...d].forEach((x,j)=>assert.ok(Math.abs(x*1e13-expected[j])<1.001));
}
for(let T=128;T<=4096;T+=32){
 for(let ratio=1;ratio<=10;ratio++) {
  const v=solve(T,ratio);
  assert.ok(v.miss[0]>0&&v.miss[1]<=solve(T,1).miss[1]);
  assert.ok(v.d[1]>v.miss[1]&&v.d[0]<v.d[1]);
 }
}
assert.equal(assess(1,2,1,4,0).x,0);
assert.ok(Math.abs(assess(1,2,1,4,.01).high-assess(1,2,1,4,0).high-.03)<1e-12);
assert.throws(()=>assess(2,1,0,1,0));
assert.throws(()=>assess(0,1,0,1,NaN));
assert.throws(()=>solve(10,1));
console.log("PASS drive, 1250 packet settings, three rational anchors and count margins.");