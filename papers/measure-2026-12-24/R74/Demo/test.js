"use strict";
const assert=require('node:assert/strict');
const {stats,positions,write,collision,choose}=require('./model.js');
const close=(a,b)=>assert.ok(Math.abs(a/b-1)<1e-8);
for(let m=18;m<=96;m++){
  const t=stats(m);
  assert.equal(t.counts.reduce((s,x)=>s+x,0n),t.D);
  assert.ok(t.cap>0&&2n**BigInt(t.cap)>=t.D/2n&&2n**BigInt(t.cap-1)<t.D/2n);
  assert.equal(t.counts[17],choose(m,17)**2n);
}
assert.equal(stats(18).count,1n);
assert.equal(stats(96).cap,187);
close(stats(18).ready,1.10191194615e-10);
close(stats(32).ready,.22679012441);
close(stats(64).miss,9.056940590798243e-8);
close(stats(96).disturb,1.90894620873e-10);
close(stats(96).miss,2.81697880416e-20);
assert.equal(positions.length,153);
let cut=Array.from({length:37},(_,i)=>i%2);
for(let {n,x} of positions){
  assert.deepEqual(cut.slice(x+17,x+20),[n,n-1,n]);
  cut[x+18]=n+1;
}
assert.deepEqual(positions[write-1],{n:9,x:8});
assert.equal(cut[18],18);
assert.equal(collision('pass').numerator,0n);
assert.equal(collision('tuned').numerator,0n);
close(collision('scatter').gap,5.140018823e-13);
close(collision('take').gap,-0.001644093218);
console.log("79 clock lengths, 153 causal cells, stationary counts and four record controls passed.");
