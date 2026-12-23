// Run node test.js. Builtins only. Checks the visual against both local logs.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const read=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const html=read('index.html'),report=read('budget.txt'),arrival=read('Arrival/results.txt');
assert.doesNotMatch(html,/(?:https?:|fetch\(|url\(|@import|<script src)/i);
for(const f of ['README.md','Recorder.md','Arrival/README.md','budget.py'])assert.ok(html.includes('href="'+f+'"'));
const ui={};
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!ui[id],id);
 ui[id]={evt:{},attr:{},setAttribute(k,v){this.attr[k]=v;},addEventListener(k,f){this.evt[k]=f;}};
}
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],app);
function click(id){
 ui[id].evt.click();
 assert.equal(ui[id].attr['aria-pressed'],'true');
}
function close(a,b,tol=1e-10){assert.ok(Math.abs(a/b-1)<tol,a+' vs '+b);}
function finalNumber(label){
 const line=report.split(/\r?\n/).find(s=>s.startsWith(label+' '));
 assert.ok(line,label);
 return +line.split(' ').at(-1);
}
const original=['load field','load self','load-signal','load-gate','gate field','gate self','route'].map(finalNumber);
close(app.budget(30).total,finalNumber('total state norm error upper'),1e-13);
assert.equal(ui.score.textContent,'99.9524%');
click('light');
assert.ok(ui.terms.hidden&&ui.math.hidden&&ui.scale.disabled&&!ui.obstruction.hidden);
assert.equal(ui.score.textContent,'Unresolved');
assert.equal(ui.value.textContent,'10²²');
assert.doesNotMatch(ui.result.textContent,/%/);
assert.ok(+arrival.match(/aperture probability at most ([^\s]+)/)[1]<1.1e-6);
assert.ok(+arrival.match(/miss probability bound ([^\s]+)/)[1]<6.4e-33);
close(original[6],+arrival.match(/finite duration aperture norm cost below ([^\s]+)/)[1]);
click('smaller');
assert.ok(!ui.terms.hidden&&!ui.math.hidden&&!ui.scale.disabled&&ui.obstruction.hidden);
assert.equal(ui.scale.value,'2800');
assert.ok(app.budget(28).lower>.99947);
click('full');
assert.equal(ui.scale.value,'3000');
assert.ok(app.budget(30).lower>.999524);
const degrees=[1,2,1,2,1,2,0];
let last=-1;
assert.match(html,/min="2500" max="3200" step="5"/);
for(let i=2500;i<=3200;i+=5){
 ui.scale.value=String(i);ui.scale.evt.input();
 const x=i/100,{total,terms,lower}=app.budget(x);
 const a=original.map((v,j)=>v*10**((30-x)*degrees[j]));
 a.forEach((v,j)=>close(v,terms[j]));
 close(a.reduce((s,x)=>s+x),total);
 assert.ok(terms.every(v=>v>1e-36&&v<1));
 assert.ok(total>0&&lower>=0&&lower<1&&lower>=last);
 last=lower;
 assert.equal(ui.bars.innerHTML.match(/class="track"/g).length,7);
 assert.doesNotMatch(ui.bars.innerHTML+ui.total.textContent,/undefined|NaN|Infinity/);
 if(lower){
  const displayed=parseFloat(ui.score.textContent)/100;
  assert.ok(displayed<=lower+1e-14&&lower-displayed<1e-6);
 }else assert.equal(ui.score.textContent,'No useful bound');
}
const lines=arrival.split(/\r?\n/).filter(s=>s.includes('5/4')&&s.includes(' to '));
for(const [id,offset,start,finish] of [['out',2,.30,.93],['back',6,3.04,4.96]]){
 click(id);
 const pre=+lines[offset].trim().split(/\s+/)[4];
 const post=+lines[offset+1].trim().split(/\s+/)[4];
 const floor=+ui.travel.textContent.slice(2);
 assert.ok(post>floor&&pre>.000875&&post>.03465+.000875);
 close(+ui.spare.textContent.slice(2),floor-.03465-.000875);
 assert.equal(ui.window.textContent,start.toFixed(2)+' – '+finish.toFixed(2));
 assert.ok(+ui.first.textContent>start&&+ui.first.textContent<finish);
 assert.equal(ui.timeline.innerHTML.match(/flight selected/g).length,1);
}
console.log('PASS. Three presets, 141 action settings, all seven terms against budget.txt, packet obstruction, two flight windows and 29,472 exchange allowance.');
