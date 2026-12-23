// Run node test.js after python -B check.py --export. No dependencies.
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const page=read('index.html'),table=read('results.txt');
assert.doesNotMatch(page,/(?:https?:|@import|url\(|fetch\()/i);
assert.equal((page.match(/<script src="samples.js"><\/script>/g)||[]).length,1);
const ui={};
function register(html){
 for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
  assert.ok(!ui[id],id);
  ui[id]={attrs:{},evt:{},setAttribute(k,v){this.attrs[k]=v;},
    addEventListener(k,v){this.evt[k]=v;},
    set innerHTML(html){this.html=html;register(html);},get innerHTML(){return this.html;}};
 }
}
register(page.split('<script')[0]);
ui.n.value=page.match(/<input [^>]*value="(\d+)"/)[1];
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
const run=text=>vm.runInContext(text,app,{timeout:2000});
run(read('samples.js'));
run(page.match(/<script>([\s\S]*?)<\/script>/)[1]);
const d=run('fieldData');
assert.equal(d.coefficients.length,2049);
assert.equal(d.cutoff.length,12);
assert.equal(ui.limit.textContent,'2,048');
const close=(x,y,eps=1e-12)=>assert.ok(Math.abs(x-y)<eps,x+' != '+y);
close(d.coefficients[0],1024/45045,1e-14);
const reach=table.match(/reach from slab center: scalar (\S+), light (\S+)/);
close(d.scalar,+reach[1]);close(d.light,+reach[2]);
assert.ok(d.radius<.26&&.26<d.scalar&&d.scalar<.31&&.31<d.light&&d.light<2);
const rows=table.split('Spatial refinement')[1].split('Antipode')[0].split(/\r?\n/).filter(line=>/^\s+\d+ /.test(line));
assert.equal(rows.length,10);
for(const row of rows){
 const [n,...expected]=row.trim().split(/\s+/).map(Number);
 const saved=d.samples[d.cutoff.indexOf(n)];
 assert.equal(expected.length,4);
 // The printed table has eight significant digits. Replays on different
 // systems may differ in near-zero residuals at the roundoff floor.
 saved.forEach((v,i)=>close(v,expected[i],5.1e-8*Math.abs(v)+2e-13));
}
// Direct cosine reconstruction independent of the chart's recurrence.
function direct(x,n){
 let v=d.coefficients[0];
 for(let i=1;i<=n;i++)v+=2*d.coefficients[i]*Math.cos(2*Math.PI*i*x/d.length);
 return v;
}
for(const [i,n] of d.cutoff.entries()){
 ui['m'+i].evt.click();
 assert.equal(ui.n.value,String(i));
 assert.equal(ui['m'+i].attrs['aria-pressed'],'true');
 assert.equal(ui.near.innerHTML,app.scientific(d.samples[i][0]));
 assert.equal(ui.far.innerHTML,app.scientific(d.samples[i][3]));
 for(const [j,x] of d.points.entries())close(app.value(x,n),d.samples[i][j],3e-14);
 for(const x of [0,.111,.2,.25,.26,.299,.305,.32,.336,.4,1,2])close(app.value(x,n),direct(x,n),3e-14);
 for(const id of ['overview','front']){
  const svg=ui[id].innerHTML;
  assert.doesNotMatch(svg,/NaN|Infinity|undefined/);
  const points=svg.match(/points="([^"]+)"/)[1].split(' ');
  assert.equal(points.length,901);
  for(const point of points){
   const [x,y]=point.split(',').map(Number);
   assert.ok(0<=x&&x<=500&&0<=y&&y<=180);
  }
 }
}
assert.ok(d.samples.at(-1)[0]<-.00607&&Math.abs(d.samples.at(-1)[3])<1e-12);
ui.n.value='0';ui.n.evt.input();
assert.equal(ui.near.innerHTML,ui.far.innerHTML);
console.log('PASS. All 12 spatial cutoffs, both readouts, 10 convergence rows, wave fronts, 21624 chart points, direct cosine checks and controls.');
