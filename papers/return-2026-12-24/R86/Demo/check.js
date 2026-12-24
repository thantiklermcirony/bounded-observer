"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const M=require("./model.js");
const read=name=>fs.readFileSync(__dirname+"/"+name,"utf8");
const near=(x,y,t=1e-9)=>assert.ok(Math.abs(x-y)<=t,`${x} differing from ${y}`);
const arc=read("../Arc/results.txt"),rails=read("../Rails/results.txt");
const reference=read("../Reference/results.txt"),spacing=read("../Spacing/results.txt");
function capture(s,r,i=1){const m=s.match(r);assert.ok(m,"Saved calculation format changed.");return +m[i]}
near(M.arc(0,0).p,capture(arc,/constant .*agreement ([.\d]+)/),1e-8);
near(M.arc(1,0).p,capture(arc,/inverse reference .*agreement ([.\d]+)/),1e-8);
near(M.target,capture(arc,/bare singlet .*agreement ([.\d]+)/),1e-8);
near(M.wrong,M.inverse(512,256),4e-8);
for(let j=0;j<=100;j++){
  const x=j/100,w=M.arc(x,.5),v=M.arc(x,0);
  near(M.arc(x,1).p,1);
  near(v.p,(1+v.re**2+v.im**2)/2);
  near(w.p,(1+v.p)/2);
}
assert.ok(M.arc(.3,0).p<M.arc(0,0).p);
console.log("PASS Arc endpoints, inverse contact quadrature, mixed references and shared draws");
near(M.Z,capture(rails,/bare scaled score ([.\d]+)/));
near(M.L,capture(rails,/Normalization ([.\d]+)/));
for(const [k,pattern] of [["cap",/passive ceiling ([.\d]+)/],["floor",/target floor ([.\d]+)/],["nominal",/nominal ([.\d]+)/]]){
  near(M.rails(1)[k],capture(rails,pattern));
  near(M.rails(0)[k],.5);
  near(M.rails(.5)[k],.25+.5*M.rails(1)[k]);
}
const p=M.plan(1,5000,0);
assert.equal(p.needed,3564);assert.ok(p.risk<.001562);
near(M.plan(.5,100,.0325).risk,1);
assert.ok(M.plan(1,p.needed,0).risk<=.01&&M.plan(1,p.needed-1,0).risk>.01);
for(const args of [[1,0,0],[1,3.5,0],[1,3,-1],[2,10,0]])assert.throws(()=>M.plan(...args));
for(const n of [-1,5001,10.3])assert.throws(()=>M.interval(1,5000,0,n));
const i=M.interval(1,5000,.01,4102);
assert.ok(i.lo<i.z&&i.hi>i.z);near(i.z,M.L*.6408);
near(i.hi-i.z,.01+M.L*Math.sqrt(2*Math.log(40)/5000));
console.log("PASS Rails normalization, calibrated visibility, shot bounds, interval and invalid data");
for(let j=0;j<6;j++){
  const p=M.packet(j);
  near(p.plus,capture(reference,/flags ([.\d]+) ([.\d]+)/),1e-8);
  near(p.minus,capture(reference,/flags ([.\d]+) ([.\d]+)/,2),1e-8);
  const rows=spacing.split(/\r?\n/).filter(k=>k.startsWith(p.space+" ")).map(row=>row.split(/\s+/).map(Number));
  assert.equal(rows.length,2);
  for(const r of rows){near(r[1],p.width);near(r[2],p.rho);assert.ok(r[5]<p.bound)}
}
assert.throws(()=>M.packet(-1));assert.throws(()=>M.packet(6));
console.log("PASS both full-spin predictions and all six finite-spacing envelopes");

// Fixture elements test the embedded script and its event handlers. No browser rendering test.
const html=read("index.html");
const el={};
for(const m of html.matchAll(/<[^<>]+\bid="([\w-]+)"[^<>]*>/g)){
  const key=m[1];assert.ok(!el[key],"Duplicate element "+key);
  el[key]={value:m[0].match(/\bvalue="([^"]*)"/)?.[1]??"",style:{},textContent:"",attrs:{},
    setAttribute(k,v){this.attrs[k]=String(v)},
    get valueAsNumber(){return this.value===""?NaN:Number(this.value)}};
}
el.space.value=html.match(/<option value="(\d+)" selected>/)[1];
const doc={getElementById(k){assert.ok(el[k],"Missing element "+k);return el[k]}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],{document:doc,R86:M});
assert.equal(el.arcPct.value,"71.07%");
el.mismatch.onclick();assert.equal(el.arcPct.value,"99.87%");
el.share.onclick();assert.equal(el.arcPct.value,"100.00%");
el.protect.onclick();assert.equal(el.arcPct.value,"71.07%");
el.mix.value=30;el.mix.oninput();assert.ok(!el.curve.attrs.d.includes("NaN"));
el.railsTab.onclick();assert.ok(!el.rails.hidden&&el.arc.hidden&&el.packet.hidden);
assert.equal(el.nominal.value,"82.042%");
el.count.value="4102";el.count.oninput();assert.match(el.interval.textContent,/0\.8192/);
el.vis.value=0;el.vis.oninput();assert.match(el.plan.textContent,/erases/);assert.match(el.interval.textContent,/zero visibility/);
el.resetRails.onclick();assert.equal(el.visVal.value,"100%");
el.trials.value="";el.trials.oninput();assert.match(el.plan.textContent,/positive whole/);
el.packetTab.onclick();assert.ok(!el.packet.hidden&&el.arc.hidden&&el.rails.hidden);
assert.equal(el.maxError.textContent,"0.063 percentage points");
for(let j=0;j<6;j++){
  el.space.value=String(j);el.space.onchange();
  assert.ok(el.lo.textContent.includes("% to ")&&el.hi.textContent.includes("% to "));
  assert.ok(!el.window.textContent.includes("NaN"));
}
el.arcTab.onclick();assert.ok(!el.arc.hidden&&el.rails.hidden&&el.packet.hidden);
assert.ok(!/(?:src|href)="(?:https?:|\/\/)/i.test(html));
console.log("PASS fixture events for three panels, reference presets, shot calculator and launch settings");

