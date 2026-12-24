"use strict";
const {prediction,fromCounts}=require("./model.js");
const assert=require("node:assert/strict");
assert.deepEqual(prediction(0,0),{l:1/8,r:3/8,h:1/4,c:1/4,d:0});
assert.equal(prediction(1,0).d,1.5);
assert.equal(prediction(0,1).d,3229/1024);
for(let x=0;x<=100;x++) for(let y=0;y<=100;y++) {
  const {d,c}=prediction(x/100,y/100);
  assert.ok(Math.abs(d-((100-y)/100*1.5*x/100+y/100*3229/1024))<1e-12);
  assert.ok(Math.abs(c-(100-y)/400)<1e-12);
}
const t=fromCounts([[100,800],[300,800],[200,800]],0);
assert.equal(t.d,0);
assert.ok(Math.abs(t.upper-26*Math.sqrt(Math.log(120)/1600))<1e-12);
assert.throws(()=>fromCounts([[1,0],[3,1],[0,0]],0));
assert.throws(()=>prediction(-1,0));
assert.throws(()=>fromCounts([[0,1],[0,1],[0,1]],NaN));
console.log("PASS 10201 mixtures, three anchors, uncertainty allowance and invalid inputs");
