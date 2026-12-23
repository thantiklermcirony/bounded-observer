// Run node demo-check.js. All calculations are local and use only Node builtins.
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const page=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
assert.doesNotMatch(page,/<(?:script|img|iframe|link)[^>]*\s(?:src|href)\s*=|@import|url\(|fetch\(/i);
const body=[...page.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(body.length,1);
const mock=()=>({
  events:{},attrs:{},style:{},layer:{innerHTML:''},clientWidth:320,
  setAttribute(k,v){this.attrs[k]=String(v);},
  querySelector(k){assert.equal(k,'g'); return this.layer;},
  addEventListener(k,fn){this.events[k]=fn;}
});
const ui=Object.create(null);
for(const [,id] of page.matchAll(/\bid="([^"]+)"/g)){
  assert.ok(!ui[id],'duplicate ID '+id);
  ui[id]=mock();
}
const window=mock();
let nextFrame;
window.requestAnimationFrame=fn=>{nextFrame=fn;return 1;};
window.cancelAnimationFrame=()=>{nextFrame=null;};
const app=vm.createContext({window,document:{getElementById:(id)=>ui[id]}});
const run=src=>vm.runInContext(src,app,{filename:'index.html',timeout:5000});
run(body[0][1]);
const traces=run('traces');
const modes=run('modes');
const close=(x,y,eps=1e-10)=>assert.ok(Math.abs(x-y)<eps,x+' mismatches '+y);
const click=id=>ui[id].events.click();
const seek=t=>ui.time.events.input({target:{value:String(t)}});
const capture=fs.readFileSync(path.join(__dirname,'capture.txt'),'utf8').split(/\r?\n/);
const header=capture.findIndex(row=>row.startsWith('lambda=1. Proper gate endpoints'));
assert.ok(header>=0);
const endpointRows=capture.slice(header+1,header+5);
assert.equal(endpointRows.length,4);
for(const row of endpointRows){
  const [t,s,b,g,U]=row.trim().split(/\s+/).map(Number);
  const z=traces.active[Math.round(10000*t)];
  close(z.s,s);
  close(z.b,b);
  close(z.g,g);
  close(z.U,U);
}
const [lambda,active,idle,free,expected]=capture.find(row=>row.startsWith('1.00  ')).split(/\s+/).map(Number);
assert.equal(lambda,1);
const h=app.atScale(1.5);
for(const m of modes)close(h[m],({active,idle,free})[m],1e-9);
close(app.excess(h,'active'),expected,1e-7);
assert.equal(ui.benchmark.textContent,'+0.984%');
let residual=0;
for(const mode of modes){
  const states=traces[mode];
  assert.equal(states.length,3001);
  assert.ok(states[100].s<.3&&states[1000].s>2.3&&states[1100].s<2.6);
  for(const [i,z] of states.entries()){
    close(z.t,i/10000);
    assert.ok(z.Q>0 && z.Q<=1 && z.g>=0 && z.U>=z.g && z.W>=0);
    residual=Math.max(residual,Math.abs(z.U+z.W+z.radiation-1));
    if(i){
      const prev=states[i-1];
      assert.ok(z.b>prev.b && z.s>prev.s && z.W>prev.W && z.U>=prev.U);
      assert.ok(z.Q<=prev.Q && z.radiation<=prev.radiation);
    }
    if(mode!=='active')assert.equal(z.g,0);
    if(mode==='free')assert.equal(z.U,0);
    const H=app.atScale(z.b);
    close(H[mode],z.h);
    assert.ok(H.active+1e-11>=H.idle&&H.idle+1e-11>=H.free);
    assert.ok(app.excess(H,'active')<1.25);
  }
}
assert.ok(residual<1e-10);
const coarse=app.simulate('active',2);
for(let i=0;i<=3000;i++){
  for(const key of ['b','s','g','W'])close(coarse[i][key],traces.active[i][key],1e-9);
}
const geometry=()=>JSON.stringify(['scale','hActive','hIdle','hFree','radiation','stored','work','excess']
  .map(k=>ui[k].textContent).concat(['energyChart','expChart'].map(k=>ui[k].layer.innerHTML)));
for(const t of [0,.005,.01,.1,.105,.11,.30]){
  seek(t);
  const ref=geometry();
  for(const d of [1,-1])for(const e of [1,-1]){
    click(d===1?'earlyPlus':'earlyMinus');
    click(e===1?'latePlus':'lateMinus');
    assert.equal(geometry(),ref);
    for(const [key,start,sign] of [['early',0,d],['late',.1,e]]){
      const slot=app.read(t,start,sign,'active');
      if(t<=start){
        assert.equal(slot.value,null);
        assert.equal(ui[key+'Record'].textContent,'Unknown');
      }else {
        const done=t>=start+.01;
        const v=sign*(done ? .25 : .125);
        close(slot.value,v);
        assert.equal(ui[key+'Record'].textContent,(sign>0?'+':'−')+Math.abs(v).toFixed(3));
        assert.equal(ui[key+'State'].textContent,done?'Stored':'Writing');
      }
    }
  }
}
for(const m of ['idle','free']){
  click(m);
  for(const key of ['early','late']){
    assert.equal(ui[key+'Record'].textContent,'Unknown');
    assert.equal(ui[key+'State'].textContent,'Gate off');
  }
  assert.equal(ui.stored.textContent,m==='idle'?'4.85%':'0.00%');
}
click('active');
for(const [id,t] of [['end',.30],['first',.01],['second',.11],['start',0]]){
  click(id);
  assert.equal(ui.timeNow.textContent,t.toFixed(4));
}
click('play');
nextFrame(100);
nextFrame(730);
assert.equal(ui.timeNow.textContent,'0.0105');
click('play');
assert.equal(nextFrame,null);
click('play');
nextFrame(880);
nextFrame(19000);
assert.equal(ui.timeNow.textContent,'0.3000');
assert.equal(ui.play.textContent,'Replay');
click('play');
nextFrame(21000);
assert.equal(ui.timeNow.textContent,'0.0000');
click('play');
for(const w of [252,328,540,820]){
  ui.energyChart.clientWidth=ui.expChart.clientWidth=w;
  window.events.resize();
  for(const k of ['energyChart','expChart']){
    assert.equal(+ui[k].attrs.viewBox.split(' ')[2],w);
    assert.doesNotMatch(ui[k].innerHTML+ui[k].layer.innerHTML,/undefined|NaN|Infinity/);
  }
}
console.log('PASS: four Python reference times and the b=1.5 comparison at lambda=1.');
console.log('PASS: 9,003 snapshots, energy accounting, step refinement, signs, controls, chart widths.');
console.log('Max |Q/b + U + W - 1| = '+residual.toExponential(3));
