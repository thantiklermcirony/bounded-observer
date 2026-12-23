"use strict";
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync(__dirname+"/index.html","utf8");
const script=html.split("<script>")[1].split("</script>")[0];
const nodes={},node=key=>nodes[key]??={parentElement:{},value:key==="n"?1:0,
    addEventListener(e,f){this[e]=f},setAttribute(k,v){this[k]=v}};
const btn=["trap","hyper","flat","sphere","ripple"].map(kind=>Object.assign(node(kind),{dataset:{kind}}));
const ctx={document:{getElementById:node,querySelectorAll(){return btn}}};
vm.runInNewContext(script,ctx);
const compute=ctx.compute,near=(x,y)=>assert(Math.abs(x-y)<3e-11);
for(const el of btn){
    el.click();
    assert.equal(el["aria-pressed"],"true");
    assert(!/NaN|undefined|Infinity/.test(node('chart').innerHTML));
    assert.equal(node("n").parentElement.hidden,el!==node("ripple"));
}
for(let i=0;i<=50;i++){
    const r=compute('trap',1,i/2);
    near(r.p,5.5); near(r.q,4);
    assert.equal(r.disjoint,i/200<3/19);
}
let cnt=0;
for(const kind of ['hyper','flat','sphere','ripple'])for(const n of kind==='ripple'?[1,2,5,12,29,70]:[1]){
    for(let j=-55;j<=55;j++){
        const r=compute(kind,n,j),hyp=kind==='hyper'||kind==='ripple';
        near(r.p,r.q);near(r.truth,r.p);near(r.a,r.Dh);
        if(hyp)near(r.u,Math.tanh(.25));
        for(const w of [2,3])for(let i=w;i+w<8;i++)
            near((r.seq[i-w]+r.seq[i+w])/(2*r.seq[i]),w===2?r.c:r.d);
        if(kind==='ripple'){
            assert(r.K>0);
            near(r.truth,Math.cosh(1));
            const t=n*Math.SQRT2;
            assert(Math.abs(r.Dk-Math.cosh(.25*Math.SQRT2))<=
                Math.cosh(.25*Math.SQRT2)*2*Math.PI*.08/.92*Math.abs(t-Math.round(t))+1e-12);
        }else near(r.Dk,r.g(.25*Math.SQRT2));
        cnt++;
    }
}
console.log("Five views, 51 tolerances and "+cnt+" probe settings passed.");
console.log("The contradictory ninth forecasts are 5.5 and 4. All six ripple sequences match the smooth grid.");
