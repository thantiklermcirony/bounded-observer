"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const nodes={},node=key=>nodes[key]??={checked:false,addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const ctx={document:{getElementById:node}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],ctx);
assert.equal(node("digit").textContent,"1");
const keep=fs.readFileSync(__dirname+"/../Keep/results.txt","utf8");
const counter=fs.readFileSync(__dirname+"/../Counter/results.txt","utf8");
for(const id of ["light","heavy"]){
  node(id).click();
  const high=id==="heavy",x=high?.737:1.474;
  assert.equal(node("answer").textContent,high?"No":"Yes");
  assert.equal(node(id)["aria-pressed"],"true");
  assert(Math.abs(node("last").cx-29-256*x)<1e-7);
  assert.equal(node("distance").textContent,x.toFixed(3)+" turns");
  assert(keep.includes(high?"0.737035":"1.474071"));
  node("rotate").checked=true;node("rotate").change();
  assert.equal(node("digit").textContent,"?");
  assert.equal(node("answer").textContent,"Unstable");
  assert.equal(node("outcome").textContent,high?"No return":"One return");
  node("rotate").checked=false;node("rotate").change();
}
const rows=counter.match(/pass .+: kinetic.+/g);
const times=counter.match(/scaled time window .+/g);
for(let i=0;i<5;i++){
  node("n"+i).click();
  assert(node("label").textContent.endsWith(String([0,1,2,2,1][i])));
  const floor=+rows[i].match(/\[0\.99\d+/)[0].slice(1);
  assert(+node("score").textContent.match(/99\.\d+/)[0]/100<floor);
  const [a,b]=times[i].match(/\d\.\d{7}/g).map(Number);
  const [l,h]=node("time").textContent.match(/\d\.\d+/g).map(Number);
  assert(a<=l && l<h && h<=b);
  for(let j=0;j<5;j++)assert.equal(node("n"+j)["aria-pressed"],String(i===j));
}
console.log("Both densities, both pointer laws and five counter windows agree with the included results.")
