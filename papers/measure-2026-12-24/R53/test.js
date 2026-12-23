// Run node test.js in a local copy of R53. No dependencies or network access.
'use strict';
const fs=require('node:fs'), path=require('node:path'), vm=require('node:vm');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const html=read('index.html'), saved=read('results.txt');
assert.doesNotMatch(html,/<(?:script|img|link|iframe)\b[^>]*(?:src|href)=|url\(|@import|fetch\(/i);
const tags=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(tags.length,1);
const ui=Object.create(null);
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
  assert.ok(!ui[id],id);
  ui[id]={style:{},attrs:{},events:{},setAttribute(k,v){this.attrs[k]=String(v);},
    addEventListener(k,f){this.events[k]=f;}};
}
ui.k.value=html.match(/<input id="k"[^>]*value="([^"]+)"/)[1];
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
const run=code=>vm.runInContext(code,app,{timeout:3000,filename:'index.html'});
run(tags[0][1]);
const close=(x,y,eps=1e-12)=>assert.ok(Math.abs(x-y)<eps,x+' differs from '+y);
const press=id=>ui[id].events.click();
const set=k=>{ui.k.value=String(k);ui.k.events.input();};
const pct=x=>+(100*x).toFixed(2)+'%';
assert.equal(ui.pooled.textContent,'≈100%');
assert.equal(ui.local.textContent,'50%');
assert.equal(ui.positive.attrs['aria-pressed'],'true');
assert.equal(ui.bobLabel.textContent,'+1');
assert.equal(app.pulse(-1),0);assert.equal(app.pulse(2),0);
const A=run('A0'), eta=run('eta');
close(A/2.7639265836123484e16,1,1e-15);
close(eta,1e-7);
// Independent phase quadrature. Use a rationalized symmetric square-root
// difference so the small paired deficit survives binary64 arithmetic.
const N=4096;
let moment=0, phase=0;
for(let i=0;i<N;i++){
 const s=(i+.5)/N,f=app.pulse(s),u=eta*f;
 close(f,-app.pulse(1-s),1e-14);
 assert.ok(Math.abs(102*f)<26);
 const t=.5*(Math.sqrt(1+u)+Math.sqrt(1-u));
 moment+=f*f/N;
 phase+=2*A*u*u/(4*t*t*(1+t)*N);
}
close(moment,1024/45045,1e-14);
close(phase,Math.PI/2,4e-13);
const rows=saved.slice(saved.indexOf('P(+|+)')).split(/\r?\n/).slice(1).filter(row=>/^\s*\d/.test(row));
assert.equal(rows.length,7);
for(const row of rows){
 const [k,p,q,c]=row.trim().split(/\s+/).map(Number);
 const pos=app.prediction(k,1),neg=app.prediction(k,-1);
 close(pos.pooled,p);close(neg.pooled,q);close(pos.contrast,c);
 close(neg.cost,c/2);
}
for(let i=10;i<=200;i++){
 const k=i/100;
 set(k);
 for(const sign of [1,-1]){
  press(sign===1?'positive':'negative');
  const v=app.prediction(k,sign);
  // Equivalent meter projection probabilities from complex amplitudes.
  const d=phase*k;
  const projected=(Math.cos(d)**2+(1+sign*Math.sin(d))**2)/4;
  close(v.pooled,projected);close(v.local,.5);
  close(v.contrast,Math.abs(2*projected-1));
  close(v.cost,Math.abs(projected-.5));
  assert.equal(ui.pooled.textContent,'≈'+pct(v.pooled));
  assert.equal(ui.local.textContent,'50%');
  assert.equal(ui.contrast.textContent,pct(v.contrast));
  assert.equal(ui.cost.textContent,pct(v.cost));
  close(parseFloat(ui.dot.style.top),100*(1-v.pooled));
  close(parseFloat(ui.dot.style.left),100*(k-.1)/1.9);
  assert.doesNotMatch(ui.forecast.innerHTML+ui.pulse.innerHTML,/NaN|undefined|Infinity/);
 }
}
[.1,.5,1,1.5,2].forEach((k,i)=>{
 press('v'+i);assert.equal(Number(ui.k.value),k);
 assert.equal(ui['v'+i].attrs['aria-pressed'],'true');
});
assert.equal(ui.pooled.textContent,'≈50%');
assert.equal(ui.cost.textContent,'0%');
console.log('PASS. Independent pulse integration, seven saved 16-state results, 382 settings, meter probabilities, contrast, minimax error and controls.');
