"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const nodes={},node=k=>nodes[k]??={style:{},addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const ctx={document:{getElementById:node}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],ctx);
const get=code=>vm.runInNewContext(code,ctx);
const exp=[[294.482184,314.459982],[449.251007,480.078718],[661.357285,707.367360],[951.58109,1018.99489]];
for(let i=0;i<4;i++)for(let m=0;m<2;m++)assert(Math.abs(get("ranges["+i+"]["+m+"][1]")-exp[i][m])<.003);
node("match").click();
for(let i=0;i<4;i++)assert.equal(node("value"+i).textContent,"0.0896000");
console.log("Four indistinguishable readings. Speeds",get("speed.map(v=>v.toFixed(5)).join(' ')"));
node("dual").click();
for(let i=0;i<4;i++) {
 let previous=Infinity;
 for(let k=0;k<=20;k++){
  node("vel"+i).value=5.94+.12*k/20;node("vel"+i).input();
  const val=+node("value"+i).textContent;
  assert(val<previous && val>exp[i][0]-.01 &&val<exp[i][1]+.01);
  previous=val;
 }
}
node("plain").click();node("reset").click();
assert.equal(node("value0").textContent,"0.0888932");
console.log("Eight interval endpoints, 84 slider settings, both weightings and reset passed.")
