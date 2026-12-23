"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const nodes={},node=key=>nodes[key]??={checked:false,addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
node("slider").value=400;
const ctx={document:{getElementById:node}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],ctx);
const get=code=>vm.runInNewContext(code,ctx);
for (let w of [0,1]) {
 node(w?"second":"first").click();
 assert(Math.abs(get("area("+w+")")-.9919806816156179)<1e-8);
 assert.equal(node("energy").textContent,w?"1.063749":"0.935390");
 assert.equal(node("clock").textContent,"59.1267");
 node("pilot").checked=true;
 for(let i=0;i<=800;i+=10){
  node("slider").value=i;node("flip").checked=false;node("slider").input();
  let a=+node("accel").textContent;
  assert(Number.isFinite(a));
  node("flip").checked=true;node("flip").input();
  assert(Math.abs(a+(+node("accel").textContent))<1e-9);
  assert(!node("wave").d.includes("NaN"));
 }
 node("pilot").checked=false;node("pilot").input();
 assert(+node("accel").textContent===0);
}
console.log("Both wave solutions, integrated clock excess, energy and 162 reversals passed.")
