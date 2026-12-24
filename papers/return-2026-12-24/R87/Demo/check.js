"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
const M=require("./model.js");
const src=fs.readFileSync(__dirname+"/index.html","utf8");
const data=fs.readFileSync(__dirname+"/../Questions/results.txt","utf8");
assert.match(data,/6 example \(0, 1, 2, 5, 10, 12\)/);
assert.deepEqual(M.masks,[0,1,2,5,10,12]);
const answer=x=>x.toString(2).replaceAll("0","").length>=3;
const tags=new Set;
for(let x=0;x<32;x++){
  const run=M.history(x);
  tags.add(run.slice(1).map(r=>Number(r.reply)).join(""));
  assert.equal(run[0].states.length,32);assert.equal(run[1].states.length,16);
  assert.deepEqual(run[6].states,[x]);
  for(const [i,mask] of M.masks.entries())assert.equal(run[i+1].reply,answer(x^mask));
}
assert.equal(tags.size,32);
console.log("PASS all 32 originals, 192 replies and 32 distinct final signatures");
// Complementary masks negate every answer, so 16 columns suffice.
let tested=0;
function search(list,next){
  if(list.length===5){
    tested++;
    const labels=new Set(M.states.map(x=>list.map(m=>Number(answer(x^m))).join("")));
    assert.ok(labels.size<32);
    return;
  }
  for(let j=next;j<16;j++)search([...list,j],j+1);
}
search([],0);assert.equal(tested,4368);
console.log("PASS 4368 five-question menus after complement reduction");
const el={};
for(const m of src.matchAll(/<[^<>]+\bid="([\w-]+)"[^<>]*>/g)){
  assert.ok(!el[m[1]]);
  el[m[1]]={attrs:{},setAttribute(k,v){this.attrs[k]=v},focus(){}};
}
const document={getElementById(k){assert.ok(el[k],k);return el[k]}};
vm.runInNewContext(src.split("<script>")[1].split("</script>")[0],{document,SignModel:M});
for(let x=0;x<32;x++){
  el.reset.onclick();assert.equal(el.answer.hidden,true);
  for(let i=0;i<5;i++){
    const b=el["s"+i];assert.ok(!b.disabled);
    if((b.attrs["aria-pressed"]==="true")!==Boolean(x&(1<<i)))b.onclick();
  }
  const run=M.history(x);
  for(let j=0;j<=6;j++){
    if(j)el.ask.onclick();
    assert.equal(el.count.value,run[j].states.length);
    assert.equal(el.answer.hidden,run[j].states.length!==1);
    assert.equal(el.ask.disabled,j===6);assert.equal(el.s0.disabled,j>0);
    assert.equal((el.grid.innerHTML.match(/class="tile /g)||[]).length,32);
    assert.equal((el.grid.innerHTML.match(/tile off/g)||[]).length,32-run[j].states.length);
    if(j){const before=el.v0.textContent;el.s0.onclick();assert.equal(el.v0.textContent,before)}
  }
  assert.ok(el.answer.textContent.includes("Recovered"));
  el.ask.onclick();assert.equal(el.count.value,1);
}
console.log("PASS all five toggle controls, six steps, lock, reveal and reset using fixture elements");

