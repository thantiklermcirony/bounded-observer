"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const script=html.split("<script>")[1].split("</script>")[0];
const nodes={},node=key=>nodes[key]??={value:key==="density"?16:1000,addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const ctx={document:{getElementById:node}};
vm.runInNewContext(script,ctx);
assert.equal(node("percent").textContent,"99.59%");
assert.match(node("outcome").textContent,/never/);
assert.equal(node("travel").textContent,"1.1864");
assert.match(node("yes").textContent,/One/);
node("trip").value=800;node("trip").input();
assert.match(node("yes").textContent,/No/);
node("edge").click();
assert.match(node("outcome").textContent,/can/);
node("low").click();
assert.match(node("wait").textContent,/3.373/);
node("reset").click();
assert.equal(node("value").textContent,"16.00");
for(const [d,t] of [[1,1.43878100],[4,3.37281978],[9,19.50292810],[.000222795504143,.871569300010]]){
    assert(Math.abs(ctx.time(d)-t)<1e-7);
}
let last=0;
for(let i=100;i<=2500;i++){
   const d=i/100;
   if(i<=1586){let u=ctx.time(d);assert(u>last);last=u}
   else assert.equal(ctx.time(d),Infinity);
}
for(let i=0;i<=1000;i++){
    node("trip").value=i;node("trip").input();
    assert.equal(node("yes").textContent.startsWith("One"),i*1.18638876835959>=1000);
    assert(!node("aligned").innerHTML.includes("NaN"));
}
console.log("Two displays passed. 2401 densities, four time checks, 1001 travel settings and all controls.");
