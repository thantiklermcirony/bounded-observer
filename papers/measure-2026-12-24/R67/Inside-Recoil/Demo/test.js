"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const script=html.split("<script>")[1].split("</script>")[0];
const nodes={},node=key=>nodes[key]??={value:key==="launch"?"11":"0",addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const btn=["-1","0","1"].map(k=>Object.assign(node(k),{dataset:{k}}));
const ctx={document:{getElementById:node,querySelectorAll(){return btn}}};
vm.runInNewContext(script,ctx);
const trial=ctx.trial;
assert(node('why').textContent.includes("99.99976%"));
let n=0;
for(const el of btn){
    el.click();let k=+el.dataset.k;
    assert.equal(el["aria-pressed"],"true");
    for(let p=6;p<13;p++)for(let i=-160;i<=160;i++){
        const b=trial(k,i,p);n++;
        assert(Math.abs(b.probs.reduce((x,y)=>x+y)-1)<1e-13);
        assert(b.lower>=0&&b.lower<=1);
        if(!i)assert(Math.abs(b.probs[k+1]-1)<1e-14);
        if(!k)assert(b.probs[k+1]===1);
        if(p===11)assert(Math.abs(b.miss-2.38871878e-6)<1.e-14);
        if(p===6)assert(b.lower===0);
    }
    for(let i=-160;i<=160;i+=16){
        node("switch").value=i;
        node("switch").input();
        for(let id of ['chart','dial','choices'])assert(!/NaN|Infinity|undefined/.test(node(id).innerHTML));
        assert(!node('why').textContent.includes("100.000"));
    }
    node('reset').click();
    assert.equal(node('position').textContent,'0.746197961');
}
console.log('Three laws, 321 switch positions, seven momentum settings. '+n+' probability checks passed.');
console.log('Default displayed lower estimate is 99.99976 percent. Low-momentum ceiling correctly treated as inconclusive.');
