'use strict';
// Replay the embedded browser program. Only Node built-ins are required.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length,1);
assert.doesNotMatch(html,/<script [^>]*src=|<link [^>]*stylesheet|@import/);
for(const name of ['README.md','Wave.md','Sound.md'])assert.ok(html.includes('href="'+name+'"'));
const elements=Object.create(null),frames=new Map();
let serial=0;
for(const [tag,id] of html.matchAll(/<[^>]*\bid="([^"]+)"[^>]*>/g)){
  assert.equal(elements[id],undefined);
  const attributes=Object.fromEntries([...tag.matchAll(/([\w-]+)="([^"]*)"/g)].map(a=>[a[1],a[2]]));
  elements[id]={...attributes,style:{},setAttribute(key,value){this[key]=String(value)}};
}
function get(id){assert.ok(elements[id],id);return elements[id]}
function tick(t){
  assert.equal(frames.size,1);
  const [id,fn]=frames.entries().next().value;
  frames.delete(id);fn(t);
}
const browser={Math,document:{getElementById:get},
  requestAnimationFrame(fn){frames.set(++serial,fn);return serial},
  cancelAnimationFrame(id){frames.delete(id)}
};
vm.runInNewContext(scripts[0][1],browser,{filename:'index.html'});
function near(x,y,eps=1e-9){assert.ok(Math.abs(x-y)<eps,x+' differs from '+y)}
function read(id){return Number(get(id).textContent.replace('−','-'))}
function press(id){get(id).onclick()}
function slide(v){get('density').value=v.toFixed(4);get('density').oninput()}
// Reference constants from 50-point Gaussian quadrature and 4096 RK steps.
near(browser.frequency(),26.17703181597414,1e-11);
near(browser.crossing(),.7146676450132645,2e-10);
const rows=[
  // density, scaled X and P, P/Pi, flux magnitude, predicted spin tilt
  [1,0,4,1,0,0],
  [.9,1.7885822398988813,3.4447932479127807,.8919811296837469,.9804734866142176,.1808414364205302],
  [.8,3.345590033193498,1.9532868134700174,.5260286088152054,1.935890362321484,.374301278229233],
  [.75,3.8374949989551705,.8685994072181789,.23900433758895206,2.283969578444448,.47624645871843285],
  [.7,4.006154627056909,-.3768093724838479,-.10609518927280474,2.4544790393915736,.5819582742204634],
  [.6,2.99775239359571,-2.8702858281450903,-.8507750370084989,1.9514450062728306,.8056621026284195],
  [.5,.02566921653482432,-3.9994986534180628,-1.2597631356169043,.017823865472486218,1.047586367125784]
];
for(const [z,x,p,ratio,flux,tilt] of rows){
  const r=browser.response(z);
  near(r.x,x,5e-9);near(r.p,p,5e-9);near(r.ratio,ratio);near(r.flux,flux,3e-9);near(r.tilt,tilt,1e-13);
}
function display(z,mixed){
  const {ratio,flux,tilt}=browser.response(z);
  near(read('densityOut'),z,5.001e-5);
  near(read('detected'),mixed?ratio:0,5.001e-5);
  near(read('ratio'),ratio,5.001e-5);near(read('tilt'),tilt,5.001e-7);
  near(read('flux'),mixed?Math.abs(flux):0,5.001e-5);
  for(const id of ['excess','deficit','topArrow','bottomArrow','cosPath','sinPath']){
    assert.doesNotMatch(get(id).d,/NaN|Infinity|undefined/);
  }
  assert.equal(get('mixed')['aria-pressed'],String(mixed));
  assert.equal(get('clock')['aria-pressed'],String(!mixed));
  assert.equal(+get('flowArrows').opacity>0,mixed&&flux>0);
  if(!mixed||Math.abs(ratio)<.002){
    assert.equal(get('excess').d+get('deficit').d,'');
  }else{
    assert.ok(get('excess').d.length>0&&get('deficit').d.length>0);
    assert.equal(get('rightSign').textContent,ratio>0?'+':'−');
  }
}
display(.6,true);
let former=1.001;
for(let i=0;i<=100;i++){
  const z=1-i/200;
  press('mixed');slide(z);display(z,true);
  const field=get('cosPath').d;
  press('clock');display(z,false);assert.equal(get('cosPath').d,field);
  const {ratio,flux}=browser.response(z);
  assert.ok(ratio<former);former=ratio;
  if(i>0&&i<100){
    // Continuity on the ring requires d(P/Pi)/d alpha = -2 pi flux.
    const eps=1e-6;
    const d=(browser.response(z*Math.exp(-3*eps)).ratio-
             browser.response(z*Math.exp(3*eps)).ratio)/(2*eps);
    near(d,-2*Math.PI*flux,1e-7);
  }
}
press('mixed');press('zero');display(browser.crossing(),true);
assert.equal(read('detected'),0);assert.ok(read('flux')>2.42);
press('start');display(1,true);press('end');display(.5,true);
press('play');tick(200);display(1,true);tick(4700);display(Math.SQRT1_2,true);
press('clock');tick(9200);display(.5,false);
assert.equal(frames.size,0);assert.equal(get('play').textContent,'Play');
press('play');tick(9500);press('play');assert.equal(frames.size,0);
press('play');slide(.93);assert.equal(frames.size,0);display(.93,false);
console.log('7 reference settings, 202 detector readings, 99 continuity checks, zero crossing, playback and controls passed.');
