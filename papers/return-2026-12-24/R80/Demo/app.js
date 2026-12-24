'use strict';
const el=id=>document.getElementById(id);
const set=(id,x)=>el(id).textContent=x;
const fmt=x=>x.toLocaleString('en-US');
const pct=x=>(100*x).toFixed(3)+'%';
const tiles=el('tiles');
for(let i=0;i<20;i++) tiles.append(document.createElement('i'));
function source(){
  const on=el('cross').checked;
  el('bridge').setAttribute('visibility',on?'visible':'hidden');
  tiles.classList.toggle('limited',!on);
  set('known',R80.count(2,1,+on).visible);
  set('why',on?'Combine two saved halves across the cut. A single energy-conserving gate per run makes all eight missing coordinates accessible.':'Read A₁ and B together, then A₂ separately. Eight interference coordinates are invisible, even with unlimited repeats.');
  el('joint').hidden=!on;
  set('jointLabel',on?'Joint chance of a positive meter report and the selected idler projection':'Choose “One crossing gate” above to reveal the two contrasts. Separate groups see the same data at every dot.');
}
function plot(){
  const u=el('u').value/100,v=el('v').value/100;
  const {z,nearest:[x,y],tv,joint}=R80.pair(u,v);
  for (const [id,value] of Object.entries({u,v})) set(id+'v',value.toFixed(2));
  const dot=(id,x,y)=>{el(id).setAttribute('cx',100*x);el(id).setAttribute('cy',-100*y);};
  dot('target',u,v);dot('closest',x,y);
  for(const [attr,n] of Object.entries({x1:x,y1:-y,x2:u,y2:-v})) el('gap').setAttribute(attr,100*n);
  set('status','u² + v² = '+z.toFixed(4)+(z>1?' · Outside the disk':' · Two levels suffice'));
  set('error',z>1?'Even the closest two-level model misses by '+(100*tv).toFixed(4)+' percentage points on some input.':'A two-level carrier can reproduce this target exactly. Larger carriers can also fit.');
  joint.forEach((row,i)=>row.forEach((n,j)=>set('uv'[i]+j,pct(n))));
}
const pos=(L,R,k)=>{el('L').value=L;el('R').value=R;el('k').value=k;bars();};
function bars(){
  const a=['L','R','k'].map(id=>{set(id+'v',el(id).value);return +el(id).value;});
  const {terms,visible,total,required}=R80.count(...a);
  const max=Math.max(...terms.map(t=>t.size)),chart=el('chart');
  chart.replaceChildren();
  terms.forEach(({m,size,seen})=>{
    const b=document.createElement('div'),lab=document.createElement('span');
    lab.textContent=m;b.append(lab);b.className='col'+(seen?' on':'');
    b.style.height=100*Math.sqrt(size/max)+'%';b.title=fmt(size)+(seen?' visible':' hidden');chart.append(b);
  });
  set('rank',fmt(visible)+' of '+fmt(total)+' visible · '+fmt(total-visible)+' hidden');
  set('need','Full access requires '+required+' crossing gate'+(required===1?'':'s')+' per run. '+(visible===total?'This budget suffices.':'Try “Reveal all”.'));
}
const point=(u,v)=>{el('u').value=Math.round(u);el('v').value=Math.round(v);plot();};
for(const id of ['cross','local']) el(id).onchange=()=>{source();pos(2,1,+el('cross').checked);};
for(const id of ['u','v']) el(id).oninput=plot;
for(const id of ['L','R','k']) el(id).oninput=bars;
el('zero').onclick=()=>point(0,0);el('rim').onclick=()=>point(60,80);el('corner').onclick=()=>point(100,100);
el('original').onclick=()=>pos(2,1,+el('cross').checked);
el('large').onclick=()=>pos(4,4,1);
el('full').onclick=()=>pos(el('L').value,el('R').value,Math.ceil(Math.min(el('L').value,el('R').value)/2));
const svg=el('plot');
function move(event){
  const p=new DOMPoint(event.clientX,event.clientY).matrixTransform(svg.getScreenCTM().inverse());
  point(p.x,-p.y);
}
svg.onpointerdown=e=>{svg.setPointerCapture(e.pointerId);move(e);};
svg.onpointermove=e=>{if(svg.hasPointerCapture(e.pointerId)) move(e);};
source();plot();bars();
