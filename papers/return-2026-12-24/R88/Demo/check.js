"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const R = require("./model.js");
const read = f => fs.readFileSync(path.join(__dirname, f), "utf8");
const html = read("index.html");

// Enumerate possible displayed histories independently, starting with either sign.
for (const flip of [true,false]) {
  let words = ["0","1"];
  const data = flip?R.flip:R.hold;
  for (let h=0;h<=R.end+2;h++) {
    const count = words.length;
    const a = words.filter(w=>w.endsWith("0")).length;
    const b = count-a;
    let pairs=0;
    for (const u of words) for (const v of words) if (u[h]===v[h]) pairs++;
    if (h<=R.end+1) {
      const row=data[h];
      assert.deepEqual([row.a,row.b,row.total,row.D],[a,b,count,pairs]);
      if (!flip) assert.equal(count,h+2);
    }
    if (h>0) assert.equal(data[h-1].nextD,pairs);
    words=Array.from(new Set(words.flatMap(w=>[w+"0",w+(flip?(w[h]==="0"?"1":"0"):w[h])])));
  }
}
assert.deepEqual(R.flip.slice(0,3).map(x=>[x.a,x.b]),[[1,1],[2,1],[3,2]]);
assert.deepEqual(R.hold.slice(0,3).map(x=>[x.a,x.b]),[[1,1],[2,1],[3,1]]);
console.log("PASS independent displayed histories and ordered pairs for both machines through step 14");

let displays=0;
for (const h of R.hRange) {
  const data = R.view(h,2,4);
  for (const row of [data.flip,data.hold]) {
    assert.ok(Math.abs(row.z)<1);
    const invariant=5*row.D**2-row.J**2;
    if (row===data.flip) {
      assert.equal(row.predicted,row.actual);
      assert.equal(invariant,4);
      assert.equal(row.rap, R.flip[h].rap);
      assert.ok(Math.abs(row.increment-R.step)<1e-13);
      assert.ok(Math.abs(Math.tanh(R.origin+h*R.step)-row.z)<5e-16);
      const v=Math.sqrt(5)/3;
      assert.ok(Math.abs((row.z+v)/(1+v*row.z)-row.next.z)<5e-16);
      assert.equal(data.recovered,h);
    } else {
      assert.equal(row.predicted-row.actual,h*h+4*h+3);
      assert.ok(row.increment<0);
    }
    for(let p=0;p<=14;p++){
      const out=R.display(row,p);
      const raw=BigInt(out.replace(".","").replace("−",""));
      const n=BigInt(row.J)*2n*10n**BigInt(p);
      const d=5n*BigInt(row.D)**2n;
      assert.ok(raw===0n || (2n*raw-1n)**2n*d<n*n);
      assert.ok((2n*raw+1n)**2n*d>n*n);
      assert.equal(out.startsWith("−"),row.J<0&&raw>0n);
      assert.equal(p===0?0:out.split(".")[1].length,p);
      displays++;
    }
  }
}
assert.equal(new Set(R.hRange.map(h=>R.display(R.flip[h],12))).size,13);
assert.deepEqual(R.view(2,2,4).matches,R.hRange.slice(2));
assert.equal(R.display(R.flip[12],2),"1.00");
assert.throws(()=>R.view(13,2,4), RangeError);
assert.throws(()=>R.display(R.flip[0],15), RangeError);
console.log("PASS invariant, addition, rapidity, inverse, hold control and "+displays+" exact decimal brackets");

// Exercise the actual HTML event handlers with elements made from the page.
const dom={};
for(const tag of html.matchAll(/<[^<>]+\bid="([\w-]+)"[^<>]*>/g)){
  const key=tag[1];
  assert.ok(!dom[key],"duplicate ID "+key);
  dom[key]={style:{},attrs:{},textContent:"",className:"",value:tag[0].match(/\bvalue="([^"]*)"/)?.[1],
    setAttribute(name,value){this.attrs[name]=String(value)}};
}
for(const id of ["budget","digits"]){
  const block=html.split('<select id="'+id+'">')[1].split("</select>")[0];
  dom[id].values=Array.from(block.matchAll(/<option value="(\d+)"/g),m=>+m[1]);
  dom[id].value=block.match(/<option value="(\d+)" selected>/)[1];
}
for (const m of html.matchAll(/\b(?:for|aria-labelledby)="([\w-]+)"/g)) assert.ok(dom[m[1]]);
assert.equal(dom.digits.values.length,13);
assert.equal(dom.budget.values.length,10);
for(const re of [/http[s]?:\/\//,/\bfetch\(/])assert.ok(!re.test(html+read("model.js")+read("style.css")));
const document={getElementById(id){assert.ok(dom[id],"unknown ID "+id);return dom[id]}};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],{document,R88:R});
assert.equal(dom.steps.value,"2");
assert.equal(dom.count0.value,"5");assert.equal(dom.count1.value,"4");
assert.equal(dom.leftReading.value,"1.00");
assert.equal(dom.fit0.textContent,"1 short");assert.equal(dom.fit1.textContent,"Exact fit");
assert.equal(dom.flipLine.attrs.points.split(" ").length,13);
assert.equal(dom.holdLine.attrs.points.split(" ").length,13);
dom.back.onclick();dom.back.onclick();dom.back.onclick();
assert.equal(dom.steps.value,"0");assert.equal(dom.back.disabled,true);
for(let j=1;j<=12;j++){dom.forward.onclick();assert.equal(+dom.steps.value,j)}
dom.forward.onclick();assert.equal(dom.forward.disabled,true);assert.equal(dom.steps.value,"12");

let cases=0;
for(const h of R.hRange) {
  dom["jump"+h].onclick();
  assert.equal(+dom.steps.value,h);
  dom.h.value=String(h);dom.h.oninput();
  assert.equal(dom.holdDot.hidden,h<2);
  assert.equal(dom.here.attrs.x1,String(h*60));
  for(const p of dom.digits.values){
    dom.digits.value=String(p);dom.digits.onchange();
    const v=R.view(h,p,4);
    assert.equal(dom.leftReading.value,v.readings[h]);
    assert.equal(dom.rightReading.value,v.readings[v.peer]);
    assert.equal(dom.comparison.textContent,v.matches.length>1?"=":"≠");
    for (const n of R.hRange) {
      const e=dom["jump"+n];
      assert.equal(e.attrs["aria-pressed"],String(n===h));
      assert.equal(e.className==="shared",n!==h&&v.matches.includes(n));
    }
    for (const budget of dom.budget.values) {
      dom.budget.value=String(budget); dom.budget.onchange();
      for(const [i,row] of [v.flip,v.hold].entries()) {
        assert.equal(dom["fit"+i].className.includes("over"), row.total>budget);
        assert.equal(dom["count"+i].value,String(row.total));
        assert.ok(!dom["next"+i].textContent.includes("NaN"));
      }
      assert.ok(dom.recovered.textContent.endsWith("step "+h));
      cases++;
    }
  }
  dom.digits.value="0";dom.digits.onchange();dom.precision.onclick();
  assert.equal(dom.comparison.textContent,"≠");
  dom.precision.onclick();assert.equal(dom.comparison.textContent,"=");
}
console.log("PASS step buttons, slider, horizon shortcuts, precision toggle and "+cases+" fixture combinations");

let lookups=0;
for (const p of dom.digits.values) {
  dom.digits.value=String(p);dom.digits.onchange();
  const vals=R.view(0,p,4).readings, labels=Array.from(new Set(vals));
  assert.equal(dom.observed.disabled,labels.length===1);
  for (const x of labels) {
    assert.ok(dom.observed.innerHTML.includes('value="'+x+'"'));
    dom.observed.value=x;
    dom.observed.onchange();
    assert.equal(dom.leftReading.value,x);
    assert.equal(+dom.steps.value,vals.indexOf(x));
    lookups++;
  }
}
console.log("PASS all "+lookups+" inverse lookups across thirteen display precisions");
