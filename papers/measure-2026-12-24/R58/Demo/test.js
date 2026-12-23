// Execute the embedded solver and controls without dependencies. Run node test.js.
'use strict';
const assert=require('node:assert/strict'), fs=require('node:fs'), path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
assert.doesNotMatch(html,/https?:|@import|url\s*\(|\bsrc=|fetch\s*\(/i);
const ui={};
for(const [tag,id] of html.matchAll(/<[^<>]*?\bid="([^"]+)"[^<>]*>/g)){
 assert.ok(!ui[id]);
 ui[id]={value:tag.match(/value="([^"]+)"/)?.[1],style:{},attrs:{},events:{},
  setAttribute(k,v){this.attrs[k]=String(v);},addEventListener(k,v){this.events[k]=v;}};
}
let timer;
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length,1);
const app=new Function('document','setTimeout','clearTimeout',
 scripts[0][1]+'\nreturn {simulate,sides,readout,makeTurn,turn,stops,start,finish,plateau};')(
 {getElementById(id){assert.ok(ui[id],id);return ui[id];}},
 f=>{timer=f;return 1;},()=>{timer=null;});
function near(a,b,eps=1e-12){
 assert.ok(Number.isFinite(a)&&Math.abs(a-b)<eps,a+' vs '+b);
}
function click(id){ui[id].events.click();}
const num=x=>x.toExponential(6);
for(const [p,q] of [[.0085,.015],[.0105,.0195]]){
 const f=[];
 app.plateau(p,p,q,f);near(f[0],1);near(f[1],0);
 app.plateau(-q,p,q,f);near(f[0],0);near(f[1],0);
 app.plateau((p+q)/2,p,q,f);near(f[0],.5);near(f[1],-140/64/(q-p));
}
near(app.turn.at(-1).angle,Math.PI/6);
const finer=app.makeTurn(8192);
for(const key of ['Y','b'])near(app.turn.at(-1)[key],finer.at(-1)[key],1e-10);
console.log('Cartesian marker. Fourth-order centered space and RK4. dt = 1/(2n).');
console.log('sign n N(1.25) Qv(1.27) min_signed_v_from_1.77 station_v(2.24) output_b(2.24)');
const launch=app.sides.plus.frames[0], neg=app.sides.minus.frames[0];
assert.deepEqual(launch.load,neg.load);
for(let i=0;i<200;i++){
 if(i<=40||i>=160&&i<171)near(launch.wave[i],neg.wave[i]);
 if(i>40&&i<60)near(launch.wave[i],0);
}
near(launch.wave[0],1);near(launch.wave[100],1);near(neg.wave[100],-1);
near(launch.wave[150],-4);near(neg.wave[150],4);
for(const key of ['plus','minus']){
 const sign=key==='plus'?1:-1;
 const runs=[app.simulate(400,sign),app.sides[key],app.simulate(1600,sign)];
 for(const {frames,stat} of runs){
  const final=frames.at(-1),out=app.readout(final);
  assert.equal(frames.length,249);
  near(stat.launchQ,256/1575,1e-8);
  assert.ok(stat.minimum>=6e-7&&stat.maxWrite<.000024&&stat.maxDrift<1e-16);
  assert.ok(stat.maxGateError<4e-7&&stat.maxKick>1e-8);
  assert.ok(sign*frames[50].N>.34&&sign*frames[54].Q>3.3456e-6);
  assert.ok(out.U-app.finish>.09&&out.U-app.finish<.11);
  assert.ok(sign>0?out.b>.0447:out.b===0);
  near(out.frac,sign>0?.25:0);
  const metrics=[frames[50].N,frames[54].Q,stat.minimum,final.v,out.b];
  console.log(key,stat.n,...metrics.map(num));
  let previous=-1;
  for(const f of frames){
   const res=app.readout(f);
   assert.ok(res.U>previous);previous=res.U;
   if(f.t<1.23)near(f.v,0);
   if(f.t<=1.98)near(res.frac,0);
   if(f.t>=2.02)near(res.frac,sign>0?.25:0);
   assert.ok(Math.max(...f.load)<10&&Math.min(...f.load)>=0);
   assert.ok(Math.max(...f.memory.map(Math.abs))<12);
   assert.ok(Math.max(...f.wave.map(Math.abs))<=4);
  }
 }
 const errors=[];
 for(let pair=0;pair<2;pair++){
  let dv=0,dw=0,dq=0,dd=0;
  const a=runs[pair].frames,b=runs[pair+1].frames;
  for(let i=0;i<a.length;i++){
   dq=Math.max(dq,Math.abs(a[i].Q-b[i].Q));
   dd=Math.max(dd,Math.abs(app.readout(a[i]).b-app.readout(b[i]).b));
   for(let j=0;j<200;j++){
    dv=Math.max(dv,1e-6*Math.abs(a[i].memory[j]-b[i].memory[j]));
    dw=Math.max(dw,Math.abs(a[i].wave[j]-b[i].wave[j]));
   }
  }
  errors.push([dv,dw,dq,dd]);
  console.log('max grid change v,w_t,Qv,station b',runs[pair].stat.n,'to',runs[pair+1].stat.n,
   ...errors[pair].map(num));
 }
 for(let j=0;j<4;j++){
  if(j===3&&sign===-1){assert.equal(errors[0][j],0);assert.equal(errors[1][j],0);}
  else assert.ok(errors[1][j]<errors[0][j]);
 }
 assert.ok(errors[1][0]<1e-7&&errors[1][1]<.01);
 click(key);
 for(const mode of ['energy','signal']){
  click(mode);
  for(let i=0;i<=248;i++){
   ui.time.value=String(i);ui.time.events.input();
   assert.doesNotMatch(ui.plot.innerHTML,/undefined|NaN|Infinity/);
   assert.ok(ui.now.textContent.endsWith((1+i/200).toFixed(3)));
  }
 }
 for(const [name,i] of Object.entries(app.stops)){
  click(name);assert.equal(ui.time.value,String(i));
  assert.equal(ui[name].attrs['aria-pressed'],'true');
 }
 assert.equal(ui.verdict.textContent,'Readout · '+(sign===1?'Plus':'Minus'));
 assert.equal(ui.share.style.width,sign===1?'25%':'0%');
}
click('launch');click('play');assert.equal(ui.time.value,'1');timer();
assert.equal(ui.time.value,'2');click('play');assert.equal(timer,null);
click('read');click('play');assert.equal(ui.time.value,'1');click('play');
console.log('Passed 996 display states, presets, playback, timing and matched launch checks.');
console.log('Grid differences diagnose numerical convergence. They are not rigorous error bounds.');
