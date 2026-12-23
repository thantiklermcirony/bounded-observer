// Run node test.js. Local source only, no external dependencies.
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
assert.doesNotMatch(html,/https?:|url\(|@import|fetch\(|<script src/i);
for(const target of ['../Balance.md','../index.html'])assert.ok(html.includes('href="'+target+'"'));
const nodes={};
for(const [,id] of html.matchAll(/\bid="([^"]+)"/g)){
 assert.ok(!nodes[id],id);
 nodes[id]={style:{},attrs:{},events:{},addEventListener(k,v){this.events[k]=v;},setAttribute(k,v){this.attrs[k]=v;}};
}
nodes.area.value=html.match(/id="area" min="0" max="200" step="1" value="(\d+)"/)[1];
const app=vm.createContext({document:{getElementById(id){assert.ok(nodes[id],id);return nodes[id];}}});
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],app);
const close=(x,y,tol=1e-13)=>assert.ok(Math.abs(x-y)<tol,x+' versus '+y);
const click=id=>nodes[id].events.click();
const p0=-Math.exp(-34299.85497/36000000)*Math.sin(-614.567534*46/18000);
const p1=-Math.exp(-37961318/4e10)*Math.sin(-13369.5615*23.5/200000);
assert.equal(nodes.area.value,'100');
assert.equal(nodes.plus.textContent,nodes.minus.textContent);
assert.equal(nodes.fixed.textContent,'50.000%');
assert.equal(nodes.best.textContent,'50.000%');
assert.equal(nodes.new.textContent,'99.953%');
for(const [button,value] of [['clean',0],['flip',200],['blind',100]]){
 click(button);
 assert.equal(+nodes.area.value,value);
 assert.equal(nodes[button].attrs['aria-pressed'],'true');
}
for(let i=0;i<=200;i++){
 nodes.area.value=String(i);nodes.area.events.input();
 const r=app.forecast(i/100),a=i*Math.PI/200;
 close(r.angle,-a); close(r.epsilon,3e-19*Math.PI*i/100,1e-32);
 close(r.plus-r.minus,p0*Math.cos(a));
 close(r.fixed,(1+p0*Math.cos(a))/2);
 close(r.best,(1+Math.abs(p0*Math.cos(a)))/2);
 close(r.tuned,(1+p1)/2);
 for(const [id,x] of [['fixed',r.fixed],['best',r.best],['new',r.tuned],['plus',r.plus],['minus',r.minus]]){
  assert.equal(nodes[id].textContent,(100*x).toFixed(3)+'%');
  if(nodes[id+'Dot'])close(parseFloat(nodes[id+'Dot'].style.top),100*(1-x));
 }
}
// Radial differential identity and independent Simpson volume integrals.
let s=0,t=0;
const n=2000;
for(let i=0;i<=n;i++){
 const u=i/n,w=u*u,[a,b]=app.profile(u,false),[h,g]=app.profile(u,true);
 const lap=-36*(1-w)**5+120*w*(1-w)**4;
 close(a,(1-w)**6);close(36*b,-lap);close(h,16*w*a);close(g,24*w*b);
 const q=(i===0||i===n?1:i%2?4:2)/(3*n);
 s+=q*h/16;t+=q*g*36/24;
}
close(s,1024/45045);close(t,0);
for(const button of ['shape','shell']){
 click(button);assert.equal(nodes[button].attrs['aria-pressed'],'true');
 for(const id of ['newShape','oldShape','fixedLine','bestLine','balancedLine']){
  const d=nodes[id].attrs.d;
  assert.doesNotMatch(d,/NaN|undefined|Infinity/);
  assert.equal(d.split('L').length,401);
 }
}
console.log('PASS. All 201 offsets, labels and phase, three presets, radial derivative, volume integrals and both plot modes.');
