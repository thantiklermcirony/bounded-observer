/* A fictional one-choice illustration. No device access, inference from personal
   information, persistence or network. Constants mirror observatory/ida/virtual_study.py. */
(function(){
  'use strict';
  const scenes=[
    {name:'Going in circles',phone:true,band:true,weak:true,
      context:'Sam has read one paragraph several times and reports making no progress. They previously asked for occasional check-ins.',
      trace:'A weak positive clue. The same reading occurs in Deep focus.',
      words:'Still finding new ideas, or going over the same ground?',
      offer:'Keep going, save a note for later, or take a quiet pause.'},
    {name:'Deep focus',phone:false,band:true,weak:true,
      context:'Sam has read the paragraph several times and reports working out a useful argument. The band gives exactly the same reading.',
      trace:'The same weak positive clue as Going in circles. Only the context changes.',
      words:'Is this concentration useful to you?',offer:'Keep working or pause when you choose.'},
    {name:'Under strain',phone:true,band:true,weak:false,
      context:'After a demanding call, Sam reports tension and trouble resuming a task. They have opted into a brief check-in.',
      trace:'A strong positive clue in this invented example. A real sensor cannot tell us what caused it.',
      words:'Would a moment away from this task help?',offer:'Continue, mute reminders or take a quiet pause.'},
    {name:'Running low',phone:true,band:null,weak:false,
      context:'Sam reports feeling worn out and is making more corrections than usual. The band is off. The phone can still offer a choice.',
      trace:'No band reading. Only the ordinary record is available.',
      words:'Would you like to finish here and rest?',offer:'Rest, keep going or stop reminders.'},
    {name:'Noisy signal',phone:false,band:null,weak:false,
      context:'Sam shifts in the chair and the band loses contact. There is no independent reason for a phone reminder.',
      trace:'Signal missing. A gap supplies no evidence of either strain or recovery.',
      words:'Would a pause help?',offer:'Decide for yourself.'}
  ];
  function decide(row,previous,useBand,allowed) {
    let p=row.phone ? .68 : .32;
    const seen=useBand && row.band!==null;
    if(seen){
      const q=row.weak ? .65 : .90;
      const likelihood=row.band ? q : 1-q;
      p=p*likelihood/(p*likelihood+(1-p)*(1-likelihood));
    }
    const gain=4*(2*p-1),price=.35+.10*previous,threshold=price+.30;
    return {seen,p,gain,price,threshold,ask:allowed&&gain>threshold};
  }
  function bounds(cap){
    const lowA=Math.max(0,78-cap),lowB=Math.max(0,64-cap);
    return {lowA,lowB,highA:82,highB:70,min:lowA-70,max:82-lowB};
  }
  if(typeof module!=='undefined'&&module.exports) module.exports={decide,scenes,bounds};
  if(typeof document==='undefined')return;
  const $=id=>document.getElementById(id);
  let active=0;
  const controls=[...document.querySelectorAll('[data-scene]')];
  function render(){
    const row=scenes[active],n=Number($('count').value),band=$('band').checked,allow=$('allow').checked;
    const model=decide(row,n,band,allow);
    for(const b of controls)b.setAttribute('aria-pressed',String(Number(b.dataset.scene)===active));
    $('n').textContent=n;
    $('story').textContent=row.context;
    $('clue').textContent=band?row.trace:'Band ignored. The rule has only the ordinary record.';
    $('trace').dataset.signal=!model.seen?'absent':row.weak?'weak':'strong';
    $('mode').textContent=!allow?'Reminders muted':model.ask?'One optional check-in':'No interruption';
    $('prompt').textContent=!allow?'Sam has the last word.':model.ask?row.words:'Leave the moment alone.';
    $('offer').textContent=!allow?'No message is sent. A preference takes priority over the calculation.':model.ask?row.offer:'Nothing appears on the phone. Sam can still choose a break.';
    $('origin').textContent=model.seen?'Phone + band':'Phone alone';
    $('numbers').textContent=!allow?'Muted by choice. No decision required.':
      'Expected benefit '+model.gain.toFixed(2)+(model.ask?' > ':' ≤ ')+'threshold '+model.threshold.toFixed(2)+' (cost '+model.price.toFixed(2)+' + margin 0.30).';
    $('test').textContent=!allow?'Turn reminders back on to compare rules.':active===2&&n>=8?
      (band?'Turn off the band. The phone alone would stay quiet.':'Turn on the band. Its extra clue would change the decision.'):
      !band&&active<2?'The phone is deciding without a band reading.':active===0?'Now try Deep focus. Only the ordinary record changes.':active===1?'The same band clue can accompany productive thinking.':active===2?'Set earlier reminders to 8, then switch the band off. Compare the decision.':active===3?'Raise earlier reminders to 8. Repeating a prompt has a cost.':'Bad contact is a reason to ignore the signal.';
  }
  controls.forEach(b=>b.addEventListener('click',()=>{active=Number(b.dataset.scene);render()}));
  for(const k of ['count','band','allow'])$(k).addEventListener('input',render);
  $('reset').addEventListener('click',()=>{active=0;$('count').value=1;$('band').checked=true;$('allow').checked=true;render()});
  function forecast(){
    const cap=Number($('cap').value), b=bounds(cap);
    $('capN').textContent=cap;
    for(const key of ['A','B']){
      const lo=b['low'+key],hi=b['high'+key],bar=$(key.toLowerCase()+'Bar');
      $('span'+key).textContent=lo+' to '+hi;
      bar.style.left=lo+'%';
      bar.style.width=(hi-lo)+'%';
    }
    const signed=v=>v>0?'+'+v:v<0?'−'+(-v):'0';
    $('difference').textContent=signed(b.min)+' to '+signed(b.max)+' points';
    $('conclusion').textContent=b.min>0?'A stays ahead under this assumption.':
      b.min===0?'A tie becomes possible.':'Either group could lead.';
  }
  $('cap').addEventListener('input',forecast);
  render();
  forecast();
})();
