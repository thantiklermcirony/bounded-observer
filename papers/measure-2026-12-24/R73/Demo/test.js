"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const nodes={},node=k=>nodes[k]??={style:{},addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const ctx={document:{getElementById:node}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],ctx);
const get=code=>vm.runInNewContext(code,ctx);
const simulate=get("sim");
for(let q of [1,0,-1,-2])for(let v of [5.94,6.,6.06])for(let amp of [.7,1,1.3]){
  let o=simulate(q,amp,v);
  assert.equal(o.label,1-q);
  assert(Math.abs(o.estimate-o.a)<.000038);
  assert(Math.abs(o.g-o.contrast)<2.5e-8);
}
const text=fs.readFileSync(__dirname+"/../Record/ring_results.txt","utf8").split(/\r?\n/);
for(let k=0;k<4;k++){
 const o=simulate(1-k,1);
 for(let x of [o.a.toFixed(9),o.b.toFixed(9),o.g.toFixed(12),o.ratio.toFixed(7)])assert(text[k].includes(x));
}
console.log("36 launch controls and four independent full-ring reference rows agree.");
node("reveal").click();
for(let o of get("cases")){
 assert(Math.abs(o.b-.0017)<1e-11);assert.equal(o.label,1-o.q);
 assert(node("rows").innerHTML.includes(o.ratio.toFixed(5)));
 console.log(o.q,o.amp.toFixed(6),o.b.toFixed(7),(1e6*o.g).toFixed(4),o.ratio.toFixed(6));
}
node("freeze").click();assert.equal(node("contrast").textContent,"0.000");
node("reset").click();assert.equal(node("contrast").textContent,"73.101");
console.log("Static control and reset passed.");
