"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const nodes={},node=k=>nodes[k]??={style:{},addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const ctx={document:{getElementById:node}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],ctx);
const get=code=>vm.runInNewContext(code,ctx);
const ranges=fs.readFileSync(__dirname+"/../Cone/results.txt","utf8").split(/\r?\n/).filter(l=>/^ *\d+ \[/.test(l)).map(l=>[...l.matchAll(/\[([0-9.]+), ([0-9.]+)\]/g)].map(m=>[+m[1],+m[2]]));
assert.equal(JSON.stringify(ranges),JSON.stringify(get("ranges")));
assert.equal(ranges.length,15);
const runner=get("run");
let count=0;
for(const q of [1,0,-1,-2])for(let d=2;d<=17;d++)for(const amp of [.7,1,1.3])for(const v of [5.94,6,6.06]){
 const h=runner(q,d,v,amp);
 if(d===17){assert.equal(h,null);continue;}
 assert.equal(h.n,d);assert.equal(h.label,1-q);
 count++;
}
console.log("Table matches the Python certificate.",count,"arrivals and 36 quiet windows passed.");
node("match").click();
const [a,b,m]=get("pair");
assert(Math.abs(a.dx-b.dx)<1e-7&&a.label===0&&b.label===3);
assert.equal(node("dx").textContent,a.dx.toFixed(5));
console.log(node("matchInfo").textContent);
console.log("Launch multiplier",m.toFixed(7),"scores",a.score.toFixed(5),b.score.toFixed(5));
node("tick").value=1;node("tick").input();assert.equal(node("outcome").textContent,"No change yet");
node("reset").click();
assert.equal(node("outcome").textContent,"Tick 8 · detected q = −1");
console.log("First tick, match and reset passed.");
const [first,second]=get("[hyper,twin]");
assert(Math.abs(first.dx-second.dx)<1e-7&&Math.abs(first.dy-second.dy)<1e-7);
assert(first.r>.383&&first.r<.441&&second.r>.497&&second.r<.546);
node("second").click();
assert(node("compareBody").innerHTML.includes(first.r.toFixed(5)));
console.log("Final lag and turn match",first.dx.toFixed(6),first.dy.toFixed(6),"kappa",second.k.toFixed(6),"amplitude",second.alpha.toFixed(6));
console.log("Two station ratios",first.r.toFixed(6),second.r.toFixed(6));
