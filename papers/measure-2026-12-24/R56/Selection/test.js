// Run node test.js. No browser, external packages or network are required.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const html=read('index.html'),log=read('results.txt');
assert.doesNotMatch(html,/https?:|fetch\s*\(|@import|url\s*\(|\bsrc\s*=/i);
for(const [,href] of html.matchAll(/href="([^"]+)"/g)){
 assert.ok(fs.statSync(path.join(__dirname,href)).isFile(),href);
}
const ui={};
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!ui[id],id);
 ui[id]={attr:{},events:{},setAttribute(k,v){this.attr[k]=String(v);},
  addEventListener(k,v){this.events[k]=v;},
  getBoundingClientRect(){return {width:310,left:55};}};
}
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
const scripts=Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g));
assert.equal(scripts.length,1);
vm.runInContext(scripts[0][1],app,{filename:'index.html'});
const predict=app.predict;
function near(x,y,eps=3e-15){
 assert.ok(Number.isFinite(x)&&Number.isFinite(y)&&Math.abs(x-y)<=eps,x+' vs '+y);
}
function row(prefix){
 const s=log.split(/\r?\n/).find(line=>line.startsWith(prefix));
 assert.ok(s,prefix);
 return s;
}
const defaults=predict(5/4,24/25,.5);
for(const [id,label] of [['mean','mean'],['quad','quadratic'],['local','local']]){
 const line=row(label+' mixed response rounded ');
 near(defaults[id].change,+line.split(' ')[4]);
}
near(defaults.local.before,.4);
near(defaults.local.after,.4);
near(defaults.local.z,1.1025);
near(defaults.cubic,663/8000);
near(defaults.cubic,+row('Predicted cubic coefficient ').split(' ').at(-1));
for(const n of [10,100,1000,100000]){
 const entry=row('Scale 1/'+n+' ');
 const normalized=predict(1.25/n,.96/n,.5).quad.change*n**3;
 near(normalized,+entry.split(' ').at(-1));
 assert.ok(ui.scales.innerHTML.includes(normalized.toFixed(8)));
}
assert.equal(ui.mean.textContent,'−0.080891');
assert.equal(ui.quad.textContent,'+0.041095');
assert.equal(ui.local.textContent,'0');
assert.equal(ui.baseLocal.textContent,'0.40000 → 0.40000');
assert.equal(ui.limit.textContent,'0.08287500');
assert.equal(ui.limit.textContent,ui.limitCell.textContent);

// Independent direct radical evaluations at all four corners.
function direct(a,b,w,kind){
 const z=w*a+(1-w)*b;
 if(kind==='local')return 2*(w*Math.sqrt(1+a)+(1-w)*Math.sqrt(1+b)-1);
 return 2*(Math.sqrt(1+z-(kind==='quad'?w*(1-w)*(a-b)**2/4:0))-1);
}
let samples=0;
for(let wi=5;wi<=95;wi++){
 const w=wi/100;
 for(const i of [0,1,12,41,75,96,100,125,199,200]){
  for(const j of [0,1,25,48,96,100,125,163,197,200]){
   const a=i/100,b=j/100,p=predict(a,b,w),flipped=predict(b,a,1-w);
   for(const key of ['mean','quad','local']){
    const h=(x,y)=>direct(x,y,w,key);
    const before=h(0,b)-h(0,0),after=h(a,b)-h(a,0);
    near(p[key].before,before);
    near(p[key].after,after);
    near(p[key].change,after-before);
    near(2*(Math.sqrt(1+p[key].z)-1),h(a,b));
    near(p[key].change,flipped[key].change);
   }
   assert.equal(p.local.change,0);
   if(i*j===0){
    assert.equal(p.mean.change,0);
    assert.equal(p.quad.change,0);
   }else{
    assert.ok(p.mean.change<0&&p.quad.change>0);
    const t=1e-15;
    near(predict(a*t,b*t,w).quad.change/(p.cubic*t**3),1,8e-15);
   }
   samples++;
  }
 }
}
function stable(){
 for(const key of ['mean','quad','local','limit','baseMean','baseQuad','baseLocal','explain']){
  assert.doesNotMatch(ui[key].textContent,/undefined|NaN|Infinity/);
 }
 assert.doesNotMatch(ui.chart.innerHTML+ui.scales.innerHTML,/undefined|NaN|Infinity/);
 assert.equal(ui.chart.innerHTML.match(/class="line"/g).length,3);
 assert.equal(ui.scales.innerHTML.match(/<tr>/g).length,5);
 assert.equal(ui.local.textContent,'0');
}
function click(id,event){ui[id].events.click(event);stable();}
function set(id,n){ui[id].value=String(n);ui[id].events.input();stable();}
click('off');
assert.equal(ui.off.attr['aria-pressed'],'true');
assert.equal(ui.labelA.textContent,'OFF');
assert.equal(ui.quad.textContent,'0');
assert.equal(ui.mean.textContent,'0');
assert.equal(ui.limit.textContent,'0.08287500');
click('on');
assert.equal(ui.on.attr['aria-pressed'],'true');
assert.equal(ui.quad.textContent,'+0.041095');
click('off');set('a',100);
assert.equal(ui.on.attr['aria-pressed'],'true');
for(const [id,min,max] of [['a',0,200],['b',0,200],['weight',5,95]]){
 click('reset');
 for(let n=min;n<=max;n++)set(id,n);
}
set('b',0);
assert.equal(ui.quad.textContent,'0');
assert.equal(ui.limit.textContent,'0');
assert.equal(ui.dialB.attr.opacity,'0');
click('reset');
for(const [clientX,n] of [[55,0],[55+(65+596)/4,100],[365,200]]){
 click('chart',{clientX});
 assert.equal(+ui.a.value,n);
}
click('reset');
assert.equal(ui.ow.textContent,'50% A · 50% B');
assert.equal(ui.oa.textContent,'1.25');
assert.equal(ui.ob.textContent,'0.96');
console.log('PASS. Offline links, default and four scaled checks against results.txt, '+samples+
 ' four-corner comparisons, all 493 slider settings, A off/on, graph selection, reset and small-input cubic limit.');
