// Run node test.js. Only built-in modules are required.
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const html=read('index.html');
assert.doesNotMatch(html,/https?:|@import|url\s*\(|\bsrc=|fetch\s*\(/i);
for(const [,name] of html.matchAll(/href="([^"]+)"/g)){
 assert.ok(fs.statSync(path.join(__dirname,name)).isFile(),name);
}
const el={};
for(const [tag,id] of html.matchAll(/<[^<>]*?\bid="([^"]+)"[^<>]*>/g)){
 assert.ok(!el[id],id);
 el[id]={events:{},attrs:{},value:tag.match(/value="([^"]+)"/)?.[1],
  addEventListener(k,f){this.events[k]=f;},
  setAttribute(k,v){this.attrs[k]=String(v);},
  getBoundingClientRect(){return {width:410,left:25};}};
}
const ctx=vm.createContext({document:{getElementById(id){assert.ok(el[id],id);return el[id];}}});
const scripts=Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g));
assert.equal(scripts.length,1);
vm.runInContext(scripts[0][1],ctx,{filename:'index.html'});
function near(x,y,tol=5e-14){
 assert.ok(Number.isFinite(x)&&Number.isFinite(y)&&Math.abs(x-y)<tol,x+' vs '+y);
}
const readout=id=>Number(el[id].textContent.replace('−','-'));
const scale=(a,v)=>v.map(x=>a*x);
const sub=(v,w)=>v.map((x,i)=>x-w[i]);
const I=[1,1,1];
function cross(a,b){
 return [0,1,2].map(i=>{
  const j=(i+1)%3,k=(i+2)%3;
  return (a[j]*b[k]+a[k]*b[j])/2;
 });
}
function current(A,D,U,V){return sub(cross(D,U),cross(A,V));}
// Independent checks from the original matrices and their derivatives
// along the uniform probe. x is the homogeneous point BEFORE the shear.
function evaluate(r,s){
 const x=1-Math.sqrt(2*r/3-1);
 const X=[x+s,x-s,x], LX=X.map(v=>3*x-2*v);
 const affine=current(sub(I,LX),sub(I,scale(-1,LX)),scale(-1,I),I);
 const z=Math.log(3/r);
 const S=[s,-s,0], c=1-S.reduce((n,v)=>n+v*v,0)/3;
 const A=scale(Math.exp(-z),sub(scale(c,I),scale(-2,S)));
 const D=scale(Math.exp(z),sub(scale(c,I),scale(2,S)));
 return {linear:((1-x)/2)**2,quadratic:(Math.exp(-z)/2)**2,
         flat:affine,bent:current(A,D,scale(-1,A),D)};
}
function settings(id){
 const tag=html.match(new RegExp('<input id="'+id+'"[^>]+>'))[0];
 const [lo,hi,step]=['min','max','step'].map(k=>Number(tag.match(new RegExp(k+'="([^"]+)"'))[1]));
 return Array.from({length:1+Math.round((hi-lo)/step)},(_,i)=>Number((lo+i*step).toFixed(5)));
}
near(readout('affine'),.75); near(readout('curved'),1); near(readout('split'),2);
const certified=read('results.txt').match(/G\(I\) = (.+) instead/)[1].split(' ');
assert.equal(certified.length,3);
certified.forEach((str,i)=>{
 const [a,b]=str.split('/').map(Number);
 near(ctx.model(6,.5).readings[i],a/b);
});
let count=0;
for(const r of settings('rho')){
 el.rho.value=String(r);
 el.rho.events.input();
 near(readout('rhoRead'),r);
 for(const s of settings('shear')){
  el.shear.value=String(s);
  el.shear.events.input();
  const m=ctx.model(r,s), ref=evaluate(r,s);
  near(ref.linear,m.affine);near(ref.quadratic,m.curved);
  near(ref.quadratic-ref.linear,m.gap);
  near(m.split,ref.bent[0]-ref.bent[2]);
  near(readout('shearRead'),s);
  for(const k of ['gap','affine','curved'])near(readout(k),m[k],.00000501);
  near(readout('split'),m.split,.000501);
  const mirror=ctx.model(r,-s);
  for(let i=0;i<3;i++){
   near(ref.flat[i],-2); near(m.readings[i],ref.bent[i]);
   near(m.readings[i],mirror.readings[i]);
   near(m.offsets[i],[s,-s,0][i]);
   assert.ok(el.shearPlot.innerHTML.includes(m.readings[i].toFixed(4).replace('-','−')));
  }
  assert.equal(m.gap===0,r===3);assert.equal(m.split===0,s===0);
  for(const id of ['densityPlot','shearPlot']){
   assert.doesNotMatch(el[id].innerHTML,/NaN|Infinity|undefined/);
   assert.ok(el[id].attrs['aria-label'].length>35);
  }
  count++;
 }
}
assert.equal(count,3321);
el.align.events.click();
near(readout('rhoRead'),3);near(readout('gap'),0);near(readout('split'),0);
near(readout('affine'),.25);near(readout('curved'),.25);
for(const [x,r] of [[0,2],[54,2],[160,3],[372,5],[500,6]]){
 el.densityPlot.events.click({clientX:25+410*x/500});
 near(readout('rhoRead'),r);near(readout('shearRead'),0);
}
el.reveal.events.click();
near(readout('rhoRead'),6);near(readout('shearRead'),.5);
near(readout('gap'),.25);near(readout('split'),2);
console.log('Passed',count,'settings, both presets, chart selection, local links and R57 half-shear values.');
