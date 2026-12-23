// Run node test.js in this directory. Node builtins only, no network.
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const assert=require('node:assert/strict');
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8');
const html=read('index.html'), log=read('Wave/results.txt');
assert.doesNotMatch(html,/(?:https?:|url\(|fetch\(|@import|<script src)/i);
const ui={};
for(const [,name] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!ui[name],name);
 ui[name]={style:{},attrs:{},evt:{},setAttribute(k,v){this.attrs[k]=v;},addEventListener(k,f){this.evt[k]=f;}};
}
for(const [,,,val,id] of html.matchAll(/<input type="range" min="(\d+)" max="(\d+)" step="1" value="(\d+)" id="(\w+)"/g)){
 ui[id].value=val;
}
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
const run=s=>vm.runInContext(s,app,{timeout:3000});
run(html.match(/<script>([\s\S]*?)<\/script>/)[1]);
const press=id=>ui[id].evt.click();
const close=(a,b,eps=1e-12)=>assert.ok(Math.abs(a-b)<eps,a+' != '+b);
const pct=v=>+(100*v).toFixed(4)+'%';
const val=(s)=>Number(s.replace('%',''))/100;
function inReport(label,values){
 const line=log.split(/\r?\n/).find(l=>l.startsWith(label));
 assert.ok(line,label);
 const ranges=[...line.matchAll(/\[([-+.\de]+) \+\/- ([-+.\de]+)\]/g)];
 assert.equal(values.length,ranges.length);
 ranges.forEach(([,v,e],i)=>close(values[i],+v,+e));
}
inReport('Finite sums',run('[loss,senderLoss,-gain]'));
const nominal=app.forecast(1/6000,46/3,1,true);
inReport('Phase, visibility',[nominal.d,nominal.V,nominal.contrast,nominal.success]);
inReport('Would-be coherent',[nominal.gamma]);
assert.ok(nominal.success>.99952);
assert.equal(ui.success.textContent,pct(nominal.success));
assert.equal(ui.raw.textContent,pct(1-nominal.success));
assert.match(ui.direction.textContent,/Invert/);
const ai=[100,100,500,1000,0,1095,156,654,200,0,100];
const bi=[150,4600,184,46,0,6000,4800,3761,3200,4600,0];
// Explicit eight-share parity marginals. Compute all 256 outcome strings
// from the two code amplitudes and sum over each possible missing outcome.
function marginal(a,b,t){
 const theta=-614.56753453*a*b*t;
 const im=Math.exp(-34299.854968*a*a)*Math.sin(theta);
 const weights=Array.from({length:256},(_,j)=>{
  let product=1;
  for(let k=0;k<8;k++)if(j&(1<<k))product*=-1;
  return [(1+im*product)/256,product];
 });
 for(let k=0;k<8;k++){
  for(let j=0;j<256;j++)if(!(j&(1<<k)))close(weights[j][0]+weights[j^(1<<k)][0],1/128);
 }
 return weights.reduce((s,[w,r])=>s+(r===1?w:0),0);
}
for(let i=0;i<ai.length;i++){
 if(i<4)press('p'+i);
 else{ui.a.value=String(ai[i]);ui.b.value=String(bi[i]);ui.a.evt.input();}
 assert.equal(+ui.a.value,ai[i]);assert.equal(+ui.b.value,bi[i]);
 const a=ai[i]**2/60000000,b=bi[i]/300;
 const pos=marginal(a,b,1),neg=marginal(a,b,-1);
 close(pos+neg,1);
 for(const t of [1,-1]){
  press(t===1?'plus':'minus');
  for(const complete of [true,false]){
   press(complete?'all':'miss');
   const v=app.forecast(a,b,t,complete);
   close(v.success,complete?Math.max(pos,neg):.5);
   close(v.raw,complete?(t===1?pos:neg):.5);
   close(v.contrast,Math.abs(pos-neg));
   assert.equal(ui.success.textContent,pct(v.success));
   assert.equal(ui.raw.textContent,pct(v.raw));
   close(parseFloat(ui.spot.style.top),(1-v.success)*200);
   close(parseFloat(ui.spot.style.left),ai[i]/1095*100);
   if(i>=1&&i<=3)close(v.d,nominal.d);
   if(!complete)assert.equal(val(ui.success.textContent),.5);
   assert.doesNotMatch(ui.plot.innerHTML+ui.senderCost.textContent,/NaN|Infinity|undefined/);
  }
 }
}
const [strengthA,strengthB]=run('[strengthA,strengthB]');
for(let i=0;i<=1095;i++){
 for(const j of [0,46,184,1500,4600,6000]){
  const v=app.forecast(strengthA(i),strengthB(j),1,true);
  assert.ok(.5<=v.success && v.success<=(1+v.V)/2+1e-15);
  assert.ok(0<=v.raw&&v.raw<=1);
 }
}
console.log('PASS. Wave finite sums and tuned estimates, all four presets, two signs and missing-share controls, explicit eight-share parity marginals, 6576 chart checks.');
