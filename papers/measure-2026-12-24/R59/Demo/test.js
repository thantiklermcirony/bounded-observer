"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict"),vm=require("node:vm"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"index.html"),"utf8");
function src(id){return html.split('<script id="'+id+'">')[1].split('</script>')[0]}
const nodes={},timers=new Map();
let next=1;
for(const match of html.matchAll(/<[^<>]* id="(\w+)"[^<>]*>/g)){
 const el=match[0];
 const attr=key=>(el.match(new RegExp(key+'="([^"]+)"'))||["",""])[1];
 nodes[match[1]]={min:attr("min"),max:attr("max"),value:attr("value"),checked:el.includes("checked"),
 textContent:match[1].startsWith("play")?"Replay":"",setAttribute(k,v){this[k]=v}};
}
const ctx=vm.createContext({document:{getElementById:id=>nodes[id]},performance:{now:()=>0},
 requestAnimationFrame(fn){timers.set(next,fn);return next++},cancelAnimationFrame(id){timers.delete(id)}});
vm.runInContext(src("engine")+"\n"+src("ui"),ctx);
const {on,off,write,historyGrid:g,metrics,ratio}=vm.runInContext("({on,off,write,historyGrid,metrics,ratio})",ctx);
const neg=write(1000,2,100,-1);
let max=0;
for(const [i,f] of on.entries()){
 max=Math.max(max,Math.abs(f.pm+f.ps));
 if(i<=140)assert.equal(f.pm,0);
 if(i>=160)assert(Math.abs(f.pm-on[160].pm)<1e-14);
 assert(off[i].M.every(x=>x===0));
 assert(Math.abs(f.pm+neg[i].pm)<1e-14);
 for(let j=0;j<f.M.length;j++){
  assert(Math.abs(f.S[j]+neg[i].S[j])<1e-13);
  assert(Math.abs(f.M[j]+neg[i].M[j])<1e-13);
 }
}
assert(max<1e-13 && on[160].pm>.000854);
console.log("221 frames. Both signs, zero gain, and conservation pass. Max |PS+PM|",max);
const coarse=write(500,1)[160].pm,normal=on[160].pm,fine=write(2000,4)[160].pm;
console.log("P_M(T), 500 / 1000 / 2000 cells:",coarse,normal,fine);
assert(Math.abs(normal-fine)<1e-6 && Math.abs(normal-fine)<Math.abs(coarse-normal));
// Independent unforced continuum check at the station. The massless Y0
// integral is .06 by the two equal lobes and symmetric ramps. Through
// t=1.13 the potential contributes at most .13 L/(1-L), L=.13^2/8.
const L=.13**2/8;
assert(Math.abs(Math.sqrt(1.13)*on[130].S[500]-.06)<.13*L/(1-L));
const g2=metrics(400);
const k=2*Math.PI;
assert(g[0].a===0&&g[0].b===0&&Math.abs(k*g[0].D[0]-1)<1e-14&&g[0].D[1]===0);
assert(Math.abs(k*g[30].R[0]-1)<1e-8&&Math.abs(g[30].R[1])<1e-8);
let diff=0;
for(let i=1;i<g.length;i++){
 const z=g[i];
 for(const key of ["a","b"]){
   assert(z[key]>g[i-1][key]);diff=Math.max(diff,Math.abs(z[key]-g2[2*i][key]));
 }
 assert(Math.abs(z.a-z.D[2]-z.b+(z.t*z.t-1)/4)<2e-12);
 if(z.t>2)assert(z.a<z.b);
}
console.log("Max |A_200-A_400| through 128:",diff);assert(diff<.00004);
const end=g.at(-1);
console.log("At t=128, loop / winding ratios:",ratio(128,end.a),ratio(128,end.b));
assert(ratio(128,end.a)<.05&&ratio(128,end.b)>1.47);
// UI logic in a minimal DOM, not a browser layout test.
for(let i=1;i<=2;i++){
 const input=nodes["time"+i],btn=nodes["play"+i],plot=nodes[i===1?"waves":"paths"];
 btn.onclick();assert.equal(btn.textContent,"Pause");
 const fire=t=>{let [id,fn]=[...timers.entries()][0];timers.delete(id);fn(t)};
 fire(5000);assert(+input.value>+input.min&&+input.value<+input.max);
 fire(10000);assert.equal(+input.value,+input.max);assert.equal(timers.size,0);
 for(let j=+input.min;j<=+input.max;j++){input.value=j;input.oninput();assert(!/NaN|Infinity|undefined/.test(plot.innerHTML))}
}
nodes.neg.onclick();assert(nodes.pm.textContent.startsWith("−"));
nodes.gate.checked=false;nodes.gate.onchange();assert.equal(nodes.limit0.textContent,"50%");
nodes.gate.checked=true;nodes.gate.onchange();assert.equal(nodes.limit0.textContent,">99.9999%");
nodes.stretch.onclick();assert.equal(nodes.nb.textContent,end.b.toFixed(4));
nodes.cost.onclick();assert.equal(nodes.nb.textContent,ratio(128,end.b).toFixed(4));
assert(!/<(?:script|link|img)[^>]*(src|href)=/i.test(html));
console.log("Playback, both inputs, gate and metric controls, 822 slider positions pass.");
console.log("The late quantum percentages refer to the analytical proof, not this simulation.");
