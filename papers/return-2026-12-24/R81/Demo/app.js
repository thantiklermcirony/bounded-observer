'use strict';
const M=ClockModel;
const el=id=>document.getElementById(id);
const pct=p=>p.toFixed(13)==='1.0000000000000'?'100%':(p*100).toFixed(p<.001||p>.9999?6:4)+'%';
const val=p=>p.toFixed(7);
const pi=Math.PI;
let d=2;
function add(tag,attrs,label){
  const s=document.createElementNS('http://www.w3.org/2000/svg',tag);
  for(const [key,v] of Object.entries(attrs))s.setAttribute(key,v);
  if(label)s.textContent=label;
  el('axes').append(s);
}
const X=deg=>44+498*deg/360;
const Y=p=>240-210*p;
for(const p of [0,.25,.5,.75,1]){
  add('line',{x1:44,x2:542,y1:Y(p),y2:Y(p),class:'grid'});
  add('text',{x:37,y:Y(p)+5,'text-anchor':'end'},p*100+'%');
}
for(const [deg,label] of [[0,'0'],[60,'π/3'],[180,'π'],[300,'5π/3'],[360,'2π']]){
  const x=X(deg);
  add('line',{x1:x,x2:x,y1:30,y2:240,class:'grid'});
  add('text',{x,y:264,'text-anchor':'middle'},label);
}
function graph(f){
  let p='';
  for(let k=0;k<=720;k++){
    const x=X(k/2),y=Y(f(k*pi/360));
    p+=(k?'L':'M')+x.toFixed(3)+' '+y.toFixed(3);
  }
  return p;
}
function read(){
  const deg=+el('phase').value,theta=deg*pi/180;
  const p=M.at(d,theta),x=X(deg);
  el('here').textContent=pct(p);
  el('score').textContent=val(M.q*p);
  el('phaseOut').textContent=({0:'0',60:'π/3',90:'π/2',120:'2π/3',180:'π',240:'4π/3',270:'3π/2',300:'5π/3',360:'2π'})[deg]||(deg/180).toFixed(4)+'π';
  el('phase').setAttribute('aria-valuetext',el('phaseOut').textContent+' radians');
  el('marker').setAttribute('cx',x);
  el('marker').setAttribute('cy',Y(p));
  for(const k of ['x1','x2'])el('cursor').setAttribute(k,x);
  el('where').textContent=(deg<60||deg>300?'Outside the window. ':deg===60||deg===300?'At the window edge. ':'Inside the window. ')+(M.q*p>=.30?'The score clears 0.30 here.':'The score is below 0.30 here.');
}
function draw(i){
  d=i;
  el('depthOut').textContent=d+' of 8';
  el('explain').textContent=d===1?'The whole operation may fit on one link. Every later position can hold the answer.':d===8?'All eight links must be crossed. Only the last position counts as ready.':'The clock must complete at least '+d+' transitions. It can hold the answer beyond that point.';
  for(const b of document.querySelectorAll('[data-depth]')){
    const current=+b.dataset.depth===d;
    b.setAttribute('aria-pressed',String(current));
    if(b.closest('tr'))b.closest('tr').classList.toggle('sel',current);
  }
  const f=M.floor[d-1],score=f*M.q;
  el('minimum').textContent=pct(f);
  el('worst').textContent=val(score);
  el('verdict').classList.toggle('low',score<.30);
  el('verdict').textContent=score>=.30?'Clears 0.30 throughout the window. The smallest margin is '+(score-.30).toFixed(6)+'.':'Falls short of 0.30 at some required times. The worst shortfall is '+(.30-score).toFixed(6)+'.';
  el('line').setAttribute('d',graph(t=>M.at(d,t)));
  el('other').setAttribute('d',graph(d===8?M.single:M.eight));
  el('compare').textContent=d===8?'┄ One step':'┄ Eight steps';
  el('limit').setAttribute('d','M44 '+Y(.3/M.q)+' H542');
  read();
}
function button(i){
  const b=document.createElement('button');
  b.dataset.depth=i;
  b.textContent=i;
  b.setAttribute('aria-label',i+(i===1?' required transition':' required transitions'));
  b.addEventListener('click',()=>draw(i));
  return b;
}
for(let i=1;i<=8;++i){
  el('depths').append(button(i));
  const r=el('table').insertRow();
  r.insertCell().append(button(i));
  r.insertCell().textContent=pct(M.floor[i-1]);
  const c=r.insertCell(),s=M.floor[i-1]*M.q;
  c.textContent=val(s);
  if(s<.3)c.classList.add('gain');
}
function gaps(){
  const n=+el('gaps').value;
  const u=M.U(n);
  el('gapOut').textContent=n+(n===1?' gap':' gaps');
  el('uhl').textContent=(100*u*u).toFixed(7)+'%';
  el('rangebars').replaceChildren();
  for(let j=0;j<12;++j){
    const b=document.createElement('i');
    if(j<n)b.className='on';
    el('rangebars').append(b);
  }
  el('uhlNote').textContent='With '+(n+1)+' consecutive levels, u = '+((3**n-1)/2)+'/'+((3**n+1)/2)+'. The minimum score for one operation is '+val(u*u*M.q)+'.';
}
function seek(e){
  const s=el('plot'),p=s.createSVGPoint();
  p.x=e.clientX;p.y=e.clientY;
  const x=p.matrixTransform(s.getScreenCTM().inverse()).x;
  el('phase').value=String(Math.min(360,Math.max(0,360*(x-44)/498)));
  read();
}
el('plot').addEventListener('pointerdown',seek);
el('plot').addEventListener('pointermove',e=>{if(e.buttons===1)seek(e);});
el('phase').addEventListener('input',read);
el('gaps').addEventListener('input',gaps);
el('edge').addEventListener('click',()=>{el('phase').value=60;draw(8);});
el('peak').addEventListener('click',()=>{el('phase').value=180;draw(8);});
draw(d);gaps();
