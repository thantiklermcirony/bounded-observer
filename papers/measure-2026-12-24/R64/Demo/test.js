'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const src=html.split('<script>')[1].split('</script>')[0];
const nodes={},element=()=>({setAttribute(k,v){this[k]=v},setPointerCapture(){},getBoundingClientRect(){return {left:0,width:630}}});
for(const m of html.matchAll(/ id="([^"]+)"/g))nodes[m[1]]=element();
const $=id=>nodes[id];
for(const id of ['seek','model','bias']){
 const code=html.split('id="'+id+'"')[1].split('</div>')[0];
 const buttons=code.match(/<button/g).map(element);
 $(id).querySelectorAll=()=>buttons;
}
let callback;
const {trace,limit,events,cost,corrected,weights,exaggerate}=vm.runInNewContext(src+'\n;({trace,limit,events,cost,corrected,weights,exaggerate})',{
 document:{getElementById:$},requestAnimationFrame:cb=>{callback=cb;return 1},cancelAnimationFrame:()=>{callback=null}
});
const near=(a,b,tol=1e-12)=>assert(Math.abs(a-b)<tol,a+' vs '+b);
for(let n=0;n<=10000;n++){
 const s=n/10000,q=trace(s,0);
 const z=s**4*(1-s)**4*(s-.46179257768758751);
 near(q[0],z*(1/32+3.2397412e-7),1e-18);near(q[1],-z*3.2397412e-7,1e-18);near(q[2],-z/32,1e-18);
 for(let i=0;i<3;i++){
  const p=trace(s,i);
  near(p.reduce((a,v)=>a+v,0),0,1e-19);
  near(p.reduce((a,v)=>a*Math.exp(exaggerate*v),1),1);
  for(let j=0;j<3;j++)near(q[(i+j)%3],p[j],1e-20);
 }
}
for(const s of [0,events[2],1])assert(trace(s,0).every(x=>x===0));
for(const s of [events[1],events[3]]){
 const v=trace(s,0)[0];
 assert(Math.abs(v)>Math.abs(trace(s+1e-5,0)[0]));
 assert(Math.abs(v)>Math.abs(trace(s-1e-5,0)[0]));
}
console.log('10,001 volume steps: cyclic permutation, zero trace, unit illustrated volume and path landmarks passed.');
for(let K=-1;K<=1;K++)for(let d=-180;d<=180;d++){
 const {phases,P}=limit(K,d);
 near(P.reduce((s,x)=>s+x,0),1);
 for(let k=-1;k<=1;k++){
  let re=0,im=0;
  phases.forEach((p,i)=>{const a=p-2*Math.PI*(i-1)*k/3;re+=Math.cos(a)/3;im+=Math.sin(a)/3});
  near(re*re+im*im,P[k+1]);
 }
 if(d===0)near(P[K+1],1);
}
const eye=limit(-1,0),mimic=limit(0,-120);
for(let i=0;i<3;i++){near(eye.phases[i],mimic.phases[i]);near(eye.P[i],mimic.P[i])}
for(let i=1;i<=10;i++)near(cost(i)/cost(i-1),16);
for(let i=0;i<=10;i++){
 const v=corrected(i);
 assert(v/cost(i)>833 && v/cost(i)<835);
}
console.log('1,083 phase settings: complex amplitudes, normalization, calibrated labels, false UHL and cost scaling passed.');
// Independent numerical check of the rounded limiting constants, using RK4 in V.
function response(N){
 const step=1/N;
 function f(s,y){
  const V=1+s,F=(1-s)**3,rho=1/Math.sqrt(3*V**3*(15+F)/16),g=V**(4/3)*y[0]**2;
  const [x0,x1,x2]=trace(s,0),z=-32*x2;
  return [rho,1.5*V*F*s*s*z*rho,...[x0,x1,x2].map(x=>g*rho*Math.expm1(-2*x)/2)];
 }
 let y=[0,0,0,0,0];
 const inc=(q,v)=>y.map((u,i)=>u+q[i]*v*step);
 for(let j=0;j<N;j++){
  const s=j/N;
  const a=f(s,y),b=f(s+.5*step,inc(a,.5)),c=f(s+.5*step,inc(b,.5)),d=f(s+step,inc(c,1));
  y=y.map((u,i)=>u+step*(a[i]+2*b[i]+2*c[i]+d[i])/6);
 }
 return y;
}
const u=response(512),v=response(1024);
for(let i=0;i<5;i++)near(u[i],v[i],1e-11);
near(v[1],0,1e-16);
const gap=v[4]-v[3];
near(v[3]-v[2],gap,1e-18);
near(gap,1.312615369716e-7,1e-18);
near(2*Math.PI/(3*gap),cost(0),.0001);
console.log('RK4 with rounded inputs: phase spacing '+gap.toExponential(9)+', epsilon^4 / h = '+(2*Math.PI/(3*gap)).toFixed(4)+'.');
const btn=(id,i)=>$(id).querySelectorAll()[i];
assert.equal($('charts').innerHTML.match(/<svg/g).length,3);
const probs=$('probabilities').innerHTML;
for(let i=0;i<5;i++){btn('seek',i).onclick();assert(btn('seek',i)['aria-pressed']);assert.equal($('probabilities').innerHTML,probs)}
$('play').onclick();callback(400);callback(5400);near(+$('volume').value,5000);callback(10400);assert.equal(callback,null);
$('curves').onpointerdown({clientX:315});near(+$('volume').value,5000);$('curves').onlostpointercapture();
$('fool').onclick();assert.match($('reason').textContent,/actual surface is flat/);
btn('model',2).onclick();btn('bias',1).onclick();assert.match($('heading').textContent,/Spherical leads/);
$('delta').value=60;$('delta').oninput();assert.match($('heading').textContent,/tie/);
$('size').value=10;$('size').oninput();assert.match($('ratio').innerHTML,/19/);
$('reset').onclick();assert.equal($('probabilities').innerHTML,probs);
for(const el of Object.values(nodes))assert(!/NaN|undefined/.test(el.innerHTML||''));
console.log('Simulated browser controls, chart, playback, endpoint isolation and reset passed.');
