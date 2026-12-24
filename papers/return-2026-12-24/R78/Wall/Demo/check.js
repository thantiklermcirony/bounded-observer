/* node check.js. No dependencies, network, browser or file writes. */
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const {K,S,C,cap,wall,margin,plot,targets,prepare}=require('./model.js');
const near=(x,y,eps=2e-12)=>assert.ok(Number.isFinite(x) && Math.abs(x-y)<eps,x+' versus '+y);

// Recover K independently from the tangency equation.
let lo=Math.PI/2, hi=Math.PI;
for (let i=0;i<64;i++) {
  const m=(lo+hi)/2;
  if (Math.tan(m)+Math.tanh(m)<0) lo=m;
  else hi=m;
}
const d=(lo+hi)/2;
near(K,-Math.cosh(d)/Math.cos(d));
near(K*Math.sin(d),Math.sinh(d));
near(cap,0.48016860448761484);
near(wall(cap),cap);
const pathPair=t=>[Math.tanh(t),Math.sin(t)/Math.cosh(t)];
const contact1=pathPair(d-Math.PI/2), contact2=pathPair(-d-Math.PI/2);
near(margin(...contact1),0);
near(margin(...contact2),0);
const weight=(cap-contact2[0])/(contact1[0]-contact2[0]);
assert.ok(weight>0 && weight<1);
near(weight*contact1[1]+(1-weight)*contact2[1],cap);
for (let i=-2048;i<=2048;i++) {
  const t=i/64;
  const [a,b]=pathPair(t);
  const gap=(Math.cosh(t+Math.PI/2)+K*Math.cos(t+Math.PI/2))/Math.cosh(t);
  near(margin(a,b),-gap);
  assert.ok(gap>=-2e-14);
}

// Independently calculate the four joint outcome probabilities for each of six
// input kets. Project the signal onto each X outcome, retaining both flag
// amplitudes. Dephasing multiplies only the flag's off-diagonal entries.
const mul=([x,y],[r,s])=>[x*r-y*s,x*s+y*r];
const norm2=([x,y])=>x*x+y*y;
const inv=Math.SQRT1_2;
let jointCount=0;
function readout({u,h,k},gamma) {
  function input(axis,sign) {
    if (axis==='Z') return sign===1 ? [[1,0],[0,0]] : [[0,0],[1,0]];
    return [[inv,0],axis==='X' ? [sign*inv,0] : [0,sign*inv]];
  }
  function detector(axis,sign) {
    const ket=input(axis,sign);
    let total=0, a=0, b=0, v=0;
    for (const r of [-1,1]) {
      function flag(j) {
        function filtered(i) {
          const phase=j*(1-2*i)*u/2;
          const c=Math.exp(phase)/Math.sqrt(2*Math.cosh(u));
          return mul(ket[i],[c*Math.cos(phase),c*Math.sin(phase)]);
        }
        const l=filtered(0), right=filtered(1);
        return [inv*(l[0]+r*right[0]),inv*(l[1]+r*right[1])];
      }
      const plus=flag(1), minus=flag(-1);
      const imaginary=plus[0]*minus[1]-plus[1]*minus[0];
      for (const s of [-1,1]) {
        const p=((1+s*h)*norm2(plus)+(1-s*h)*norm2(minus)+2*s*gamma*k*imaginary)/2;
        jointCount++;
        assert.ok(p>=-1e-14 && p<=1+1e-14);
        total+=p;
        a+=s*p;
        b+=s*r*p;
        v+=r*p;
      }
    }
    near(total,1);
    return {a,b,v};
  }
  const half=(axis,key)=>(detector(axis,1)[key]-detector(axis,-1)[key])/2;
  return [half('Z','a'),half('Y','b'),half('X','v')];
}

for (const [name,q] of Object.entries(targets)) {
  const t=prepare(q);
  near(Math.cos(t.u)/Math.cosh(t.u),q);
  assert.ok(t.u>0 && t.u<Math.PI/2 && t.k>0);
  near(t.A*t.A+t.B*t.B,1-q*q);
  near(t.h*t.h+t.k*t.k,2*q*q/(1-q*q));
  assert.ok(t.h*t.h+t.k*t.k<=1+2e-14);
  near(t.end.a,q); near(t.end.b,q);
  near(t.crossing,name==='root' ? .0449219416947586 : .8212617524714251);
  near(t.start.gap,name==='root' ? -.023885909335602307 : -.4761624799091182);
  near(t.end.gap,name==='root' ? .507834413394554 : .1036313294046618);
  assert.equal(t.at(t.crossing).side,0);
  assert.equal(t.at(t.crossing-1e-7).side,-1);
  assert.equal(t.at(t.crossing+1e-7).side,1);
  for (const invalid of [NaN,Infinity,-.01,1.01,null,'1']) assert.throws(()=>t.at(invalid),RangeError);
  for (let i=0;i<=1000;i++) {
    const gamma=i/1000, p=t.at(gamma);
    near(p.v,q);
    near(p.gap,(1-gamma)*t.start.gap+gamma*t.end.gap);
    near(p.gap,K*(p.b-wall(p.a)));
    assert.equal(p.side,Math.sign(gamma-t.crossing));
    assert.ok(p.a*p.a+p.b*p.b+p.v*p.v<1+2e-14);
    if (gamma<1) assert.ok(p.a>p.b);
    assert.ok(plot.x(p.a)>=68 && plot.x(p.a)<=608 && plot.y(p.b)>=34 && plot.y(p.b)<=430);
  }
  for (const gamma of [0,.02,.12,.5,.95,t.crossing,1]) {
    const p=t.at(gamma), independent=readout(t,gamma);
    [p.a,p.b,p.v].forEach((v,i)=>near(v,independent[i]));
  }
  console.log(name+' target. Zero margin at '+(100*t.crossing).toFixed(6)+'% visibility. Endpoint margins '+
              t.start.gap.toFixed(6)+' and +'+t.end.gap.toFixed(6)+'.');
}
assert.equal(jointCount,336);
assert.throws(()=>prepare(.7),RangeError);
near(plot.x(.4),68);near(plot.x(.7),608);
near(plot.y(.4),430);near(plot.y(.62),34);
near(plot.x(.55)-plot.x(.5),plot.y(.5)-plot.y(.55));
console.log('4097 path values, two contacts, 2002 slider settings and 336 joint probabilities checked.');

// Exercise the browser entry points without depending on a GUI or a network.
const source=file=>fs.readFileSync(path.join(__dirname,file),'utf8');
const html=source('index.html');
assert.ok(html.includes("connect-src 'none'"));
assert.deepEqual(Array.from(html.matchAll(/<script defer src="([^"]+)"/g),m=>m[1]),['model.js','app.js']);
for (const [,link] of html.matchAll(/(?:href|src)="([^"]+)"/g))
  assert.ok(['app.js','model.js','../README.md'].includes(link));
function element() {
  const events={},attr={};
  return {addEventListener:(name,fn)=>{events[name]=fn;},
          setAttribute:(name,value)=>{attr[name]=String(value);},
          attr,dispatch:name=>events[name](),textContent:'',value:''};
}
const ids=new Map();
for (const [,id] of html.matchAll(/ id="([^"]+)"/g)) {
  assert.ok(!ids.has(id));
  ids.set(id,element());
}
const el=id=>ids.get(id);
const options=Array.from(html.matchAll(/name="target" value="([^"]+)"/g),
                        m=>Object.assign(element(),{value:m[1]}));
assert.equal(options.length,2);
let selected=0;
el('visibility').value='1';
const ui=vm.createContext({window:element(),document:{getElementById:el,
  querySelector:()=>options[selected],querySelectorAll:()=>options}});
vm.runInContext(source('model.js'),ui);
vm.runInContext(source('app.js'),ui);
assert.equal(el('percent').textContent,'100%');
assert.equal(el('a').textContent,'0.577350');
assert.equal(el('wall').attr.x1,'68');
near(Number(el('wall').attr.y2),plot.y(wall(.70)));
assert.equal(el('excluded').attr.points,el('hatching').attr.points);
for (selected of [0,1]) {
  options[selected].dispatch('change');
  const t=prepare(selected ? .5 : targets.root);
  el('dephase').dispatch('click');
  assert.equal(el('percent').textContent,'0%');
  assert.equal(el('status').attr['data-side'],'-1');
  assert.equal(el('current').attr.transform,el('start').attr.transform);
  el('visibility').value='.5';
  el('visibility').dispatch('input');
  assert.equal(el('percent').textContent,'50%');
  assert.equal(el('status').attr['data-side'],selected ? '-1' : '1');
  assert.equal(el('v').textContent,t.q.toFixed(6));
  assert.equal(el('b').textContent,t.at(.5).b.toFixed(6));
  el('boundary').dispatch('click');
  near(Number(el('visibility').value),t.crossing);
  assert.equal(el('margin').textContent,'0.000000');
  assert.equal(el('status').attr['data-side'],'0');
  el('cohere').dispatch('click');
  assert.equal(el('current').attr.transform,el('end').attr.transform);
  assert.equal(el('status').attr['data-side'],'1');
}
console.log('Offline assets, control events, point coordinates and margin updates passed.');
