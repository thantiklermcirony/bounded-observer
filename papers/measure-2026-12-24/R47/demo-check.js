'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf-8');
const elements={};
for(const [,id] of html.matchAll(/id="([^"]+)"/g)){
  assert.ok(!elements[id]);
  elements[id]={style:{},value:id==='ratio'?'100':'0',checked:false,setAttribute(k,v){this[k]=v}};
}
const context={document:{getElementById(id){assert.ok(elements[id]);return elements[id]}}};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],context);
assert.equal(elements.prob.textContent,'>99.999%');
assert.ok(Math.abs(context.phaseIntegral(65536)-20.238280584)<1.1e-7);
elements.half.onclick();assert.equal(elements.prob.textContent,'14.645%');
elements.scale.value='1';elements.scale.onchange();assert.equal(elements.n.textContent,'2');
assert.equal(elements.prob.textContent,'14.645%');
elements.full.onclick();assert.equal(elements.prob.textContent,'>99.999%');
const expected=3.1415940988;
for(const marked of [false,true])for(let j=1;j<=150;j++){
  elements.mark.checked=marked;elements.ratio.value=String(j); elements.ratio.oninput();
  const p=marked?.5:(1-Math.cos((j/100)**2*expected))/2;
  if(p>.999995)assert.equal(elements.prob.textContent,'>99.999%');else assert.ok(Math.abs(Number.parseFloat(elements.prob.textContent)/100-p)<.0000051);
  assert.ok(!elements.line.d.includes('NaN'));
}
elements.mark.onchange();assert.equal(elements.prob.textContent,'50.000%');
console.log('300 ideal display readings, phase integral, scale change and two presets passed.');
