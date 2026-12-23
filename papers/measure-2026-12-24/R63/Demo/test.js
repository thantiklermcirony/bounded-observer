'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const js=html.split('<script>')[1].split('</script>')[0];
const ids={},el=()=>({setAttribute(k,x){this[k]=x},querySelector(){return this.icon??={}},dataset:{}});
const $=id=>ids[id]??=el();$('gain').value=1000;
const groups={};
for(const name of ['gain','bias','model']){
 const re=new RegExp('data-'+name+'="([^"]+)"','g');
 groups['[data-'+name+']']=[...html.matchAll(re)].map(m=>Object.assign(el(),{dataset:{[name]:m[1]}}));
}
const run=vm.runInNewContext(js+'\n;({trial,distribution,dial})',{document:{getElementById:$,querySelectorAll:k=>groups[k]}});
const near=(x,y)=>assert(Math.abs(x-y)<2e-13,x+' differs from '+y);
function direct(phase,k){
 let x=0,y=0;
 for(let n=-1;n<=1;n++){
  const a=n*(phase+2*Math.PI*k/3);
  x+=Math.cos(a)/3;y+=Math.sin(a)/3;
 }
 return x*x+y*y;
}
let count=0;
for(let n=0;n<=2000;n++)for(let b=0;b<3;b++)for(let i=0;i<3;i++){
 const row=run.trial(i,b,n/1000);
 near(row.p.reduce((a,b)=>a+b),1);
 assert(Math.abs(row.energy-87264*n)<1e-6);
 row.p.forEach((p,k)=>{near(p,direct(row.phase,k-1));near(p,run.distribution(row.phase+2*Math.PI)[k]);assert(p>=0&&p<=1+1e-15)});
 if(n===0)near(row.p[1],1);
 if(n===1000&&b===0)assert(row.p[i]>.99999);
 if(n===2000&&b===0)assert.equal(row.top,2-i);
 count++;
}
console.log(count,'rows across all 2001 gains, three surfaces and three bias settings passed.');
console.log('Direct complex amplitudes, normalization, periodicity and energy scaling passed.');
for(let b=0;b<3;b++){
 console.log('Gain 1, x bias', [0,-.15,.15][b], 'rows by actual K. Columns by reported K.');
 for(let i=0;i<3;i++){
  const q=run.trial(i,b,1);console.log('K',i-1,'phase',q.phase.toFixed(9),'P',q.p.map(p=>p.toFixed(9)).join(' '));
 }
}
assert(run.trial(1,1,1).I>run.trial(0,0,1).I);
assert.equal(run.trial(1,1,1).top,0);
assert.equal(run.trial(1,2,1).top,2);
for(const arr of Object.values(groups))for(const e of arr){
 e.onclick();
 assert(e['aria-pressed']);assert(!$('dial').innerHTML.includes('NaN'));
}
for(const e of groups['[data-model]'])assert.equal(e.icon.innerHTML.match(/<path /g).length,26);
$('challenge').onclick();assert.equal($('which').textContent,'Flat trial');assert.equal($('verdict').textContent,'Hyperbolic leads');
$('control').onclick();assert.equal($('which').textContent,'Hyperbolic trial');
$('gain').value=0;$('gain').oninput();assert.match($('why').textContent,/no information/);
$('reset').onclick();assert.equal($('gain').value,1000);
assert.equal($('matrix').innerHTML.match(/<td /g).length,9);
for(let i=-90;i<=90;i++){
 const svg=run.dial(i/10);assert(!svg.includes('NaN'));assert.equal(svg.match(/class="dialmain"/g).length,1);
}
console.log('Preset buttons, challenge, comparison, zero gain, matrix and dial passed in simulated DOM.');
