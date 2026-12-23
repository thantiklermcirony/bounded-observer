// Run node test.js. Uses the saved examples and Node builtins, offline.
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const assert=require('node:assert/strict');
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8');
const html=read('index.html'), report=read('results.txt');
assert.doesNotMatch(html,/(?:https?:|url\(|@import|fetch\(|<script src)/i);
const ui=Object.create(null);
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!ui[id],id);
 ui[id]={attrs:{},evt:{},setAttribute(k,v){this.attrs[k]=v;},
   addEventListener(k,f){this.evt[k]=f;}};
}
ui.m.value=html.match(/<input type="range" id="m" value="(\d+)"/)[1];
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
const run=src=>vm.runInContext(src,app,{timeout:3000});
run(html.match(/<script>([\s\S]*?)<\/script>/)[1]);
const press=id=>ui[id].evt.click(), model=app.model;
const close=(a,b,tol=1e-12)=>assert.ok(Math.abs(a-b)<tol,a+' differs from '+b);
const pctFloor=run('pctFloor');
close(model(1000).bound,Number(report.match(/M <= 1000 lower certificate (\S+)/)[1]));
assert.equal(ui.guarantee.textContent,'99.94371%');
const numerator=m=>34301*5000+16*360000+m*2809*9+72000;
const denominator=360000000000;
// Check all count choices against exact integer error-budget numerators.
for(let m=1;m<=1000;m++){
 const v=model(m);
 close(v.error,numerator(m)/denominator);
 close(v.cost/m,2209014.049270679,1e-7);
 close(v.a*v.b,Math.PI/(2*614.5675));
 assert.equal(v.shares,4913*m);
 assert.ok(v.bound<1&&v.bound>.99943&&v.bound<=v.one);
 // Outward rounding is critical for the displayed guarantee.
 const shown=BigInt(pctFloor(v.bound).replace(/[.%]/g,''));
 const exact=BigInt(denominator-numerator(m))*10000000n;
 assert.ok(shown*BigInt(denominator)<=exact&&exact<(shown+1n)*BigInt(denominator));
}
const sections=[
 [0,report.split('q = 0.0 limit')[1].split('q = 0.3 limit')[0]],
 [.1,report.split('Sensitivity to fixed nonzero miscalibration')[1]]
];
for(const [error,section] of sections){
 const rows=[...section.matchAll(/^\s*(\d+)\s+all\s+(\S+)\s+one\s+(\S+)/gm)];
 assert.equal(rows.length,4);
 for(const [,n,all,one] of rows){
  const m=Number(n), v=model(m);
  close(app.joint(m,error),Number(all),5.1e-10);
  close((1+v.V*Math.cos(error))/2,Number(one),5.1e-10);
  press('all');press('n'+n);
  assert.equal(ui.m.value,n);
  assert.equal(ui.guarantee.textContent,pctFloor(v.bound));
  assert.equal((ui.readers.innerHTML.match(/<circle /g)||[]).length,m);
  press('lost');
  assert.equal(ui.single.textContent,'50%');
  assert.equal(ui.guarantee.textContent,m===1?'No intact code':pctFloor(v.bound));
  assert.equal((ui.readers.innerHTML.match(/#ff9c78/g)||[]).length,1);
  assert.equal(ui['n'+m].attrs['aria-pressed'],'true');
 }
}
press('all');
for(const m of [3,23,301,794,999]){
 ui.m.value=String(m);
 ui.m.evt.input();
 const v=model(m);
 close(app.joint(m,0.00053),app.joint(m,-0.00053));
 assert.ok(app.joint(m,0.00053)>v.bound);
 assert.equal(ui.guarantee.textContent,pctFloor(v.bound));
}
console.log('PASS. All 1,000 guaranteed lower bounds and downward rounding, eight joint and single-reader examples, missing shares, presets and slider.');
