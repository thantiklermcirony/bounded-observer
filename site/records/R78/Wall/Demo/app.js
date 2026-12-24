(function () {
  'use strict';
  const {plot,wall,cap,targets,prepare,K,S} = ClockWall;
  const $ = id => document.getElementById(id);
  const text = (id,value) => { $(id).textContent = value; };
  const {x,y,left,right,top,bottom} = plot;
  const slider = $('visibility');
  const pct = g => (100*g).toFixed(3).replace(/\.?0+$/, '') + '%';
  const signed = value => Math.abs(value)<3e-14 ? '0.000000' :
    (value>0 ? '+' : '−') + (Math.abs(value)<1e-6 ? Math.abs(value).toExponential(2) : Math.abs(value).toFixed(6));
  const coord = (a,b) => x(a)+','+y(b);
  function line(id,a,b,c,d) {
    const attr={x1:x(a),y1:y(b),x2:x(c),y2:y(d)};
    for (const [name,value] of Object.entries(attr)) $(id).setAttribute(name,value);
  }
  function place(id,p) {
    $(id).setAttribute('transform','translate('+coord(p.a,p.b)+')');
  }
  line('diagonal',left,bottom,top,top);
  line('wall',left,wall(left),right,wall(right));
  const region = [coord(left,top),coord(right,top),coord(right,wall(right)),
                  coord(left,wall(left))].join(' ');
  for (const id of ['excluded','hatching']) $(id).setAttribute('points',region);
  place('cap',{a:cap,b:cap});
  text('limit',cap.toFixed(6));

  let clock;
  function show(gamma) {
    const p=clock.at(gamma);
    slider.value=String(gamma);
    slider.setAttribute('aria-valuetext',pct(gamma)+' visibility');
    text('percent',pct(gamma));
    for (const key of ['a','b','v']) text(key,p[key].toFixed(6));
    text('margin',signed(p.gap));
    const relation=p.side>0 ? 'Above' : p.side<0 ? 'Below' : 'On';
    text('position',relation+' wall · '+signed(p.gap));
    place('current',p);
    $('status').setAttribute('data-side',p.side);

    let title,reason;
    if (p.side>0) {
      title='Beyond the recorded limit';
      reason=gamma===1 ?
        'The three readings coincide above the equal-pair limit. No mixture of the stated recorded filters reproduces this result.' :
        'The pair is unequal, but its positive margin still excludes every mixture of the stated recorded filters.';
      // Round down, to avoid overstating a sufficient error bound.
      const error=Math.floor(1e4*p.gap/(K+S))/1e4;
      text('tolerance',error>0 ?
        'The positive sign survives absolute errors up to '+error.toFixed(4)+' on each of a and b.' :
        'With a very small positive margin the sign is sensitive to measurement error.');
    } else if (p.side===0) {
      title='On the wall';
      reason='At '+pct(clock.crossing)+' visibility the two contrasts just meet the bound. The point is off the diagonal. A test using the third contrast could still exclude a recorded mixture.';
      text('tolerance','The wall alone does not establish membership of the recorded family.');
    } else {
      title=gamma===0 ? 'The paths are dephased' : 'Below this wall';
      reason=gamma===0 ?
        'There is no interference. The model is an ordinary mixture of opposite paths. The unequal pair satisfies the bound even though v exceeds the equal-pair limit.' :
        'The margin is negative. This projection alone cannot tell whether a recorded mixture could reproduce the three readings.';
      text('tolerance','For this fixed readout the margin turns positive above '+pct(clock.crossing)+' visibility.');
    }
    text('verdict',title);
    text('reason',reason);
    text('description','Horizontal contrast a is '+p.a.toFixed(6)+
      '. Vertical contrast b is '+p.b.toFixed(6)+'. '+title+
      '. The white path joins zero and full visibility. The dashed diagonal crosses the wall at '+cap.toFixed(6)+'.');
  }

  function choose() {
    const target=document.querySelector('input[name="target"]:checked').value;
    clock=prepare(targets[target]);
    const {start,end,crossing,u,h,k}=clock;
    for (const name of ['track','trackUnder']) line(name,start.a,start.b,end.a,end.b);
    place('start',start);
    const half=target==='half';
    $('leadZero').setAttribute('d',half?'M9 -7L31 -29H40':'M9 7L31 29H40');
    $('labelZero').setAttribute('y',half?-22:36);
    place('end',end);
    text('parameters','u = '+u.toFixed(6)+' · h = '+h.toFixed(6)+' · k = '+k.toFixed(6));
    text('endpoints','Endpoint margins · '+signed(start.gap)+' and '+signed(end.gap));
    text('threshold','Zero margin at γ ≈ '+crossing.toFixed(9));
    text('boundary','Wall · '+pct(crossing));
    show(Number(slider.value));
  }

  slider.addEventListener('input',()=>show(Number(slider.value)));
  $('dephase').addEventListener('click',()=>show(0));
  $('cohere').addEventListener('click',()=>show(1));
  $('boundary').addEventListener('click',()=>show(clock.crossing));
  document.querySelectorAll('input[name="target"]').forEach(el=>el.addEventListener('change',choose));
  window.addEventListener('pageshow',event=>{if (event.persisted) choose();});
  choose();
})();
