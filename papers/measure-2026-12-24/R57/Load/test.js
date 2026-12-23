// Run node test.js with the supplied HTML and results.txt. No browser or packages.
'use strict';
const assert=require('node:assert/strict'),vm=require('node:vm');
const fs=require('node:fs'),path=require('node:path');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const html=read('index.html');
assert.doesNotMatch(html,/https?:|fetch\(|@import|url\(|\bsrc\s*=/i);
assert.ok(read('results.txt').includes('one field with charge balance, Ricci scalar plus < -0.13, minus > +0.17'));
for(const [,f] of html.matchAll(/href="([^"]+)"/g))assert.ok(fs.statSync(path.join(__dirname,f)).isFile());
const ui={};
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!ui[id],id);
 ui[id]={attr:{},events:{},setAttribute(k,v){this.attr[k]=String(v);},
  addEventListener(k,f){this.events[k]=f;},getBoundingClientRect(){return {width:310,left:13};}};
}
let tick=null;
const app=vm.createContext({
 document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}},
 setInterval(f){assert.equal(tick,null);tick=f;return 1;},clearInterval(){tick=null;}
});
const scripts=Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g));
assert.equal(scripts.length,1);
vm.runInContext(scripts[0][1],app,{filename:'index.html'});
const max=Math.max,abs=Math.abs,mu=256/1575;
const near=(x,y,tol)=>assert.ok(abs(x-y)<tol,x+' vs '+y+' tolerance '+tol);

// Independent reconstruction of curvature at t=1.25 from A alone.
// The given system implies R = exp(-2A) (2 A_tt - 2 A_xx - 1/(2t^2)).
function check(n,sign){
 const data=[],timeBand=[];
 const frames=app.evolve(n,sign,true,(v,N,i,t)=>{
  if(abs(i-n/2)<=2)data.push(v.slice());
  if(abs(i-n/2)<=n/100)timeBand.push({v:v.slice(),t});
 });
 assert.equal(frames.length,105);
 assert.equal(data.length,5);
 let moment=0,totalFlux=0,stat=0,drift=0,charge0,field=0,leak=0;
 for(const {v,t,R} of frames){
  let charge=0,flux=0;
  for(let j=0;j<n;j++){
   function D(b){
    return (n/12)*(8*(v[b+(j+1)%n]-v[b+(j+n-1)%n])-(v[b+(j+2)%n]-v[b+(j+n-2)%n]));
   }
   charge+=v[j]/n;
   flux+=v[j]*v[n+j]/n;
   moment=max(moment,abs(D(3*n)-v[j]*v[n+j]));
   field=max(field,abs(D(2*n)-v[n+j]));
   const metric=Math.exp(-v[3*n+j]);
   assert.ok(metric*max(abs(v[j]/t),abs(v[n+j]))<4.1,'Spatial chart range');
  }
  if(t===1)charge0=charge;
  drift=max(drift,abs(charge-charge0));
  totalFlux=max(totalFlux,abs(flux));
  if(t<=1.05)leak=max(leak,abs(R));
 }
 near(charge0,mu,9e-10);
 assert.ok(drift<5e-14&&totalFlux<1e-13&&field<1e-11&&leak<1e-10);
 for(const {t,v} of timeBand){
  for(let j=n/4-n/200;j<=n/4+n/200;j++){
   const {q,g,R}=app.sample(v,n,j,t);
   assert.ok(sign===1?R<-.13:R>.17);
   if(j===n/4)stat=max(stat,abs(sign===1?g:q));
  }
 }
 assert.ok(stat<1e-5);
 const v=data[2],t=1.25;
 let energy=0,all=0,station=0;
 function second(m2,m1,b,p1,p2,s){return (-p2+16*p1-30*b+16*m1-m2)*s*s/12;}
 for(let j=0;j<n;j++){
  const a=3*n+j;
  const At=(8*(data[3][a]-data[1][a])-(data[4][a]-data[0][a]))*(2*n)/12;
  const Att=second(...data.map(w=>w[a]),2*n);
  const Axx=second(...[-2,-1,0,1,2].map(i=>v[3*n+(j+i+n)%n]),n);
  const matter=app.sample(v,n,j,t).R;
  const metric=Math.exp(-2*v[a])*(2*(Att-Axx)-1/(2*t*t));
  const residual=abs(At-v[j]*v[j]/(2*t)-t*v[n+j]*v[n+j]/2+1/(4*t));
  energy=max(energy,residual);
  if(j===n/4)station=abs(metric-matter);
  all=max(all,abs(metric-matter));
 }
 const R=frames[100].R;
 console.log(sign===1?'+':'-',n,'R',R.toFixed(10),'Ax residual',moment.toExponential(3),
  'At residual',energy.toExponential(3),'station metric error',station.toExponential(3));
 if(n===800){
  // Removing the charge-balancing pulse affects the global charge but is
  // outside the station's backward cone for this entire display.
  const pair=app.evolve(n,sign,false);
  const unbalanced=pair[0].v.slice(0,n).reduce((s,x)=>s+x/n,0);
  near(unbalanced,sign===1?2*mu:0,1e-11);
  for(let i=0;i<frames.length;i++)near(frames[i].R,pair[i].R,1e-7);
 }
 return {R,moment,energy,station,all,chargeError:abs(charge0-mu)};
}
for(const n of [400,800,1600]){
 const plus=app.launch(n,1),minus=app.launch(n,-1);
 for(let i=0;i<n;i++)assert.equal(plus[i]**2,minus[i]**2,'Initial stress');
 near(plus[0],1,1e-14);near(plus[n/2],1,1e-14);near(plus[3*n/4],-4,1e-14);
 near(minus[0],1,1e-14);near(minus[n/2],-1,1e-14);near(minus[3*n/4],4,1e-14);
}
for(const sign of [1,-1]){
 const [a,b,c]=[400,800,1600].map(n=>check(n,sign));
 assert.ok(abs(c.R-b.R)<abs(b.R-a.R)/4&&abs(c.R-b.R)<6e-9);
 for(const k of ['moment','energy','all','chargeError']){
  assert.ok(c[k]<b[k]/7&&b[k]<a[k]/7,k);
 }
 assert.ok(c.station<1.2e-7&&c.all<.00061&&c.moment<3e-6&&c.energy<1.6e-7);
}
function click(id,e){ui[id].events.click(e);}
assert.equal(ui.rp.textContent,'−0.78762');
assert.equal(ui.rm.textContent,'+0.83978');
assert.equal(ui.range.textContent,'0.0000 to 0.5000');
click('start');assert.equal(ui.rp.textContent,'0.00000');assert.equal(ui.rm.textContent,'0.00000');
click('arrival');assert.equal(ui.time.textContent,'1.0500');
click('history',{clientX:13+(56+542/2)/2});assert.equal(ui.scrub.value,'52');
click('read');click('play');assert.equal(ui.scrub.value,'0');
for(let k=0;k<30;k++)tick();
click('play');assert.equal(tick,null);
click('play');for(let k=30;k<100;k++)tick();
assert.equal(tick,null);assert.equal(ui.scrub.value,'100');
for(const mode of ['initial','velocity','gradient']){
 click(mode);assert.equal(ui[mode].attr['aria-pressed'],'true');
 for(let k=0;k<=104;k++){
  ui.scrub.value=String(k);ui.scrub.events.input();
  near(+ui.time.textContent,1+k/400,1e-12);
  assert.doesNotMatch(ui.history.innerHTML+ui.space.innerHTML+ui.rp.textContent+ui.rm.textContent,/NaN|Infinity|undefined/);
  assert.equal(ui.history.innerHTML.match(/<polyline/g).length,2);
  assert.equal(ui.space.innerHTML.match(/<polyline/g).length,2);
 }
}
console.log('PASS. Launch, charge, flux, spatial and time constraints, metric curvature, sampled read window, three-grid convergence, 315 display states and playback.');
