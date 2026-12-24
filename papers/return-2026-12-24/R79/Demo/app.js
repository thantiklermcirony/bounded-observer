'use strict';
(()=>{
  const get=id=>document.getElementById(id);
  const write=(id,text)=>{get(id).textContent=text;};
  const attr=(id,fields)=>{for(const [k,v] of Object.entries(fields))get(id).setAttribute(k,String(v));};
  const active=name=>document.querySelector('input[name="'+name+'"]:checked').value;
  const fmt=t=>t.toFixed(5);
  function refresh(){
    const D=readings.levels[Number(get('size').value)], kind=active('kind'), strategy=active('strategy');
    const {first,next,both}=readings.pair(D,kind);
    const caption=kind==='X'?'X visibility':'Equal contrast q';
    const mid=(first-both)/(first-next)*100;
    const second={now:next,equal:both,fresh:first}[strategy];
    write('metric',caption+' · '+D+' levels');
    write('count',D+' levels');
    attr('size',{'aria-valuetext':D+' energy levels'});
    attr('read',{'data-focus':strategy});
    for(const [id,value] of Object.entries({first,top:first,leftB:both,rightB:both,next,optNow:next,optFresh:first,optEqual:both}))
      write(id,fmt(value));
    for(const id of ['leftB','rightB','lowL','lowR'])get(id).style.top=mid+'%';
    attr('equalLine',{d:'M0 '+mid+'H100'});
    attr('graph',{'aria-label':caption+'. Maximize the first, '+fmt(first)+' then '+fmt(next)+'. Balance both, '+fmt(both)+' twice. Fresh supply, '+fmt(first)+' twice.'});
    const drop=first-next;
    write('zoom','Zoomed vertical scale · '+fmt(next)+' to '+fmt(first)+'. The chart rescales at each size. The dashed line uses a second prepared reference.');
    write('summary',fmt(strategy==='equal'?both:first)+'  →  '+fmt(second));
    const messages={
      now:'Taking the strongest first reading costs '+(100*drop/first).toFixed(2)+'% of the response on the next one, even with the best return operation.',
      equal:'Give up '+fmt(first-both)+' on the first reading to gain '+fmt(both-next)+' on the second. This maximizes the weaker of the two.',
      fresh:'A new, identically prepared reference restores '+fmt(drop)+' on the second reading. Both readings now use a fresh supply.'
    };
    write('explain',messages[strategy]);
    write('definition',kind==='X'?'X visibility measures how well the meter distinguishes two opposite phases. Zero means the same average answer for either input. One means perfect discrimination.':
      'Equal contrast q is the common strength of three calibrated responses in the R78 model. Each conversion assumes a separately tuned readout. Its ideal limit is 1/√3 ≈ 0.57735.');
  }
  const history=readings.history();
  const x=t=>55+4.59*t, y=v=>211-310*v;
  function draw(){
    const layer=get('grid');
    function svg(tag,fields,text=''){
      const node=document.createElementNS('http://www.w3.org/2000/svg',tag);
      for(const [name,value] of Object.entries(fields))node.setAttribute(name,String(value));
      node.textContent=text;
      layer.appendChild(node);
    }
    for(const v of [0,.2,.4,.6]){
      svg('path',{d:'M55 '+y(v)+'H514',class:'tick'});
      svg('text',{x:40,y:y(v)+5,'text-anchor':'end'},v.toFixed(1));
    }
    for(const j of [0,25,50,75,100])svg('text',{x:x(j),y:236,'text-anchor':'middle'},String(j));
    attr('curve',{d:history.map((item,j)=>(j?'L':'M')+x(j)+' '+y(item.v)).join(' ')});
    attr('steady',{d:'M55 '+y(history[0].a)+'H514'});
    for(let j=0;j<9;j++){
      const span=document.createElement('span');
      span.textContent=String(j);
      get('bars').appendChild(span);
    }
  }
  function move(){
    const j=Number(get('uses').value), {a,v}=history[j];
    write('prior',String(j)); write('energy',fmt(a)); write('phase',fmt(v));
    write('fraction',(100*v/history[0].v).toFixed(1)+'%');
    attr('cursor',{d:'M'+x(j)+' 14V211'});
    attr('aDot',{cx:x(j),cy:y(a)}); attr('vDot',{cx:x(j),cy:y(v)});
  }
  for(const el of document.querySelectorAll('input[type=radio],#size'))el.addEventListener('input',refresh);
  get('uses').addEventListener('input',move);
  function adjust(){
    const deg=Number(get('split').value);
    const {first,second,low,high}=readings.trace(deg);
    const percent=p=>(100*p).toFixed(2)+'%';
    write('degree',deg+'°');write('lowChance',percent(low));write('highChance',percent(high));
    write('qA',fmt(first));write('qB',fmt(second));write('diff',(100*(low-high)).toFixed(2)+' pts');
    get('barL').style.width=percent(low);get('barH').style.width=percent(high);
  }
  get('split').addEventListener('input',adjust);
  get('both').addEventListener('click',()=>{get('split').value='30';adjust();});
  adjust();
  draw();refresh();move();
})();
