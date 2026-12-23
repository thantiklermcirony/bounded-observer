"use strict";
// Run the embedded functions directly. This verifies behavior, not CSS layout.
const fs=require("node:fs"), path=require("node:path"), vm=require("node:vm");
const assert=require("node:assert/strict");
const html=fs.readFileSync(path.join(__dirname,"index.html"),"utf8");
const scripts=[...html.matchAll(/<script>([\s\S]+?)<\/script>/g)];
assert.equal(scripts.length,1);
assert(!/(?:src=|https?:|fetch\(|import\()/i.test(html));
const links=[...html.matchAll(/href="([^"]+)"/g)].map(m=>m[1]);
assert(links.every(v=>v.endsWith("md")&&!v.includes(":")));
const elements={}, jumps=[];
function item(){
 return {attrs:{},textContent:"",innerHTML:"",dataset:{},setAttribute(k,v){this.attrs[k]=String(v)}}
}
for(const [tag,id] of html.matchAll(/<[^>]*\bid="([^"]+)"[^>]*>/g)){
 assert(!elements[id],"Repeated id "+id);
 const obj=item();elements[id]=obj;
 for(const [,key,val] of tag.matchAll(/(min|max|step|value)="([^"]+)"/g))obj[key]=Number(val)
}
for(const [,time] of html.matchAll(/data-time="([^"]+)"/g)){
 const obj=item();obj.dataset.time=time;jumps.push(obj)
}
const byId=id=>{assert(elements[id],id);return elements[id]};
let job=null;
const context=vm.createContext({
 document:{getElementById:byId,querySelectorAll:s=>{assert.equal(s,"[data-time]");return jumps}},
 performance:{now:()=>100},requestAnimationFrame:f=>{job=f;return 7},cancelAnimationFrame:id=>{assert.equal(id,7);job=null}
});
vm.runInContext(scripts[0][1],context,{timeout:2000});
const {model,wave,nodes,avg,ex,ey}=vm.runInContext("({model,wave,nodes,avg,ex,ey})",context);
const check=(x,y,tol=1e-11)=>assert(Math.abs(x-y)<tol,x+" != "+y);
function set(id,x){const o=byId(id);assert(x>=o.min && x<=o.max);o.value=x;o.oninput()}
const text=id=>byId(id).textContent;
const click=id=>byId(id).onclick();
assert.equal(jumps.length,4);
assert.equal(text("value"),"gW = +2.00");
assert.equal(text("loopE"),"16");
assert.equal(text("var"),"0.1194");
assert(model(4,20).error<4.3e-7);
const pulse=nodes(480);
let err=0;
for(let i=-3000;i<=3000;i++){
 const x=i/1000;
 err=Math.max(err,Math.abs(avg(x)-avg(x,pulse)));
 check(avg(x),-avg(-x))
}
assert(err<.00005,String(err));
for(let i=0;i<=400;i++){
 const s=i/100;
 for(const x of [.1,.4,1,1.1,1.5,2,4,6.7]){
  check(wave(s,x),-wave(s,-x));
  assert(Math.abs(wave(s,x))<=1+1e-12)
 }
}
for(const side of [1,-1])for(let i=0;i<=40;i++)for(let k=0;k<=16;k++){
 const s=(side===1?15:47)/16-.395+.79*i/40, x=1-1/32+k/256;
 check(wave(s,x),side*.5)
}
check(wave(0,1),0);check(wave(4,1),0);
console.log("Two retarded plateaus, sign symmetry, launch and final slice passed.");
console.log("Maximum 48 vs 480 pulse-node difference at 6001 offsets:",err.toExponential(3));
let total=0;
for(let i=0;i<=16;i++){
 const g=i/4;set("gain",g);
 let previous=-1;
 for(let k=0;k<=80;k++){
  const H=8+k*.25;set("delay",H);
  const m=model(g,H);
  check(Number(text("loopE")),g*g);
  assert.equal(text("hVal"),H.toFixed(2));
  if(i>0){
   const w=g**2*1.16*Math.exp(H)/(4*Math.PI*H**2);
   check(m.wind/w,1);assert(m.wind>previous);previous=m.wind;
   assert(ey(m.wind)>=0&&ey(m.wind)<=204);
   assert(Number(text("var"))>=m.variance&&Number(text("var"))-m.variance<.000101);
   assert(m.variance>model(g+.25,H).variance);
   assert(m.error>model(g+.25,H).error);
   assert(!/NaN|undefined|Infinity/.test(byId("curve").attrs.d));
   check(Number(byId("pointer").attrs.cx),ex(H))
  }else{
   assert.equal(m.wind,0);assert.equal(m.error,.5);assert.equal(m.variance,null);
   assert.equal(byId("pointer").attrs.visibility,"hidden");assert.equal(byId("curve").attrs.d,"")
  }
  total++
 }
}
console.log("Gain and delay combinations passed:",total);
set("gain",2);click("toggle");assert.equal(text("value"),"gW = 0.00");click("toggle");
assert.equal(text("gVal"),"2.00");click("invert");assert.equal(text("value"),"gW = −1.00");
jumps[2].onclick();assert.equal(text("value"),"gW = +1.00");
jumps[3].onclick();assert.equal(text("polarity"),"Δ = −1.00");
click("play");assert.equal(text("play"),"Pause");
job(1200);check(Number(byId("time").value),.5);click("play");assert.equal(job,null);
jumps[0].onclick();click("play");job(9100);assert.equal(job,null);
assert.equal(Number(byId("time").value),4);set("time",.15);click("reset");
assert.equal(text("value"),"gW = +2.00");assert.equal(text("hVal"),"20.00");
console.log("Switch, sign, arrivals, pause, end, scrub and reset passed.");
console.log("No external resources. Embedded script executed under Node.");
