// Run node test.js. Standard Node modules only.
'use strict';
const assert=require('node:assert/strict'),vm=require('node:vm');
const fs=require('node:fs'),path=require('node:path');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const html=read('index.html'),log=read('results.txt');
assert.doesNotMatch(html,/https?:|@import|fetch\(|url\(|\bsrc\s*=/i);
for(const [,href] of html.matchAll(/href="([^"]+)"/g)){
 assert.ok(fs.statSync(path.join(__dirname,href)).isFile());
}
assert.match(log,/Volume rate squared 4\/9 variance 1\/36 variance-only prediction 5\/12/);
assert.match(log,/Relative underestimate 0\.0625/);
assert.match(html,/min="0" max="90" value="60" step="1"/);
const ui={};
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!ui[id],id);
 ui[id]={events:{},attr:{},style:{},setAttribute(k,v){this.attr[k]=v;},addEventListener(k,f){this.events[k]=f;}};
}
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],app);
function near(a,b,e=3e-13){assert.ok(Math.abs(a-b)<e,a+' vs '+b);}
function choose(id){
 ui[id].events.click();
 assert.equal(ui[id].attr['aria-pressed'],'true');
}
function defaults(){
 assert.equal(ui.strength.value,'60');
 assert.equal(ui.loss.textContent,'6.25% low');
 assert.equal(ui.false.textContent,'0.41667');
 assert.equal(ui.density.textContent,'4.00×');
 near(app.model(.6).variance,1/36);
 near(app.model(.6).falseRate,5/12);
 near(app.model(.6).clock,10/Math.sqrt(91));
}
defaults();
choose('even');assert.equal(ui.loss.textContent,'No error');
choose('strong');assert.equal(ui.strength.value,'90');
choose('example');defaults();
let previous=-1;
const N=1024;
// Independent midpoint quadrature of the proper-volume averages at t=1.
for(let n=0;n<=90;n++){
 ui.strength.value=String(n);ui.strength.events.input();
 const u=n/100,m=app.model(u);
 let volume=0,mass=0,h1=0,h2=0,sh=0,clock=0,sMin=Infinity,sMax=-Infinity,last=-1;
 for(let i=0;i<N;i++){
  const x=2*Math.PI*(i+.5)/N,p=app.local(u,x);
  const f=u*Math.cos(x),dV=(1+f)/N;
  const rates=[(2-f)/(3*(1+f)),2/3,2/3],h=rates.reduce((a,b)=>a+b)/3;
  const sigma=rates.reduce((s,v)=>s+(v-h)**2,0);
  near(p.weight,dV*N);near(p.axis,rates[0]);near(p.h,h);near(p.shear,sigma);
  near(p.s,x+u*Math.sin(x));assert.ok(p.s>last);last=p.s;
  near(h*h,4*p.rho/9+sigma/6);
  volume+=dV;mass+=dV*p.rho;h1+=dV*h;h2+=dV*h*h;sh+=dV*sigma/6;clock+=dV/h;
  sMin=Math.min(sMin,h);sMax=Math.max(sMax,h);
 }
 near(volume,1);near(mass,1);near(h1,2/3);near(h1*h1,4/9);
 near(h2-h1*h1,m.variance);near(sh,m.variance);near(h1*clock,m.clock);
 near(m.falseRate,4*mass/9-m.variance);
 near(m.loss,100*(1-m.falseRate/(4/9)));
 near(m.ratio,(1+u)/(1-u));
 assert.ok(m.low<=sMin+1e-14&&m.high>=sMax-1e-14);
 assert.ok(m.variance>previous);previous=m.variance;
 assert.equal(ui.false.textContent,m.falseRate.toFixed(5));
 assert.equal(+ui.reading.textContent,u);
 assert.equal(ui.minus.style.width,ui.plus.style.width);
 assert.ok(parseFloat(ui.plus.style.width)<=50.000001);
 assert.equal(ui.negative.textContent.replace('−',''),ui.positive.textContent.replace('+',''));
 assert.equal(ui.dust.innerHTML.match(/M/g).length,110);
 assert.equal(ui.profile.innerHTML.match(/<circle/g).length,3);
 assert.doesNotMatch(ui.profile.innerHTML+ui.dust.innerHTML+ui.loss.textContent+ui.time.textContent,/NaN|Infinity|undefined/);
}
console.log('PASS. All 91 settings, 93,184 proper-volume quadrature samples, directional rates, shear, clock ratio, volume and mass, all presets, 6.25% default error and offline links.');
