"use strict";
const $=id=>document.getElementById(id), text=(id,s)=>$(id).textContent=s;
const clock=()=>performance.now()/1000;
function draw(){
 const tau=+$("memory").value, a=Math.exp(-4/tau);
 text("tau",tau+" seconds");
 let g="";
 for(let n=0;n<=3;n++){
  const y=195-52*n;
  g+='<path d="M34 '+y+'H438" stroke="#45606a"/><text x="8" y="'+(y+5)+'">'+n+'</text>';
 }
 g+='<text x="34" y="23">Distance from reference</text><text x="34" y="222">4 s</text><text x="402" y="222">28 s</text>';
 const paths=[[1,3,2,1,.5,.5,.5],[1,.5,.5,1,2,3,.5]];
 paths.forEach((v,i)=>{
  const col=i?"#f9c785":"#7ce3c6", points=v.map((x,j)=>[40+65*j,195-52*x]);
  g+='<polyline points="'+points.map(t=>t.join(",")).join(" ")+'" stroke="'+col+'" fill="none" stroke-width="3" stroke-linejoin="round"/>';
  for(let [x,y] of points)g+='<circle cx="'+x+'" cy="'+y+'" r="'+(i?4:6)+'" fill="'+col+'"/>';
  text(i?"late":"early",v.reduce((r,x)=>a*r+(1-a)*Math.max(0,x-1),0).toFixed(3));
 });
 $("curve").innerHTML=g;
}
$("memory").oninput=draw;draw();
let phase="idle",run=null,trial=null,token=0,plan=[];
function random(n){return Math.floor(crypto.getRandomValues(new Uint32Array(1))[0]/4294967296*n)}
function schedule(){
 let order=[];
 for(let hard of [0,1])for(let target of ["L","R"])for(let odd of ["L","R"])order.push({hard,target,odd});
 for(let i=7;i>0;i--){let j=random(i+1);[order[i],order[j]]=[order[j],order[i]]}
 return order;
}
function screen(p,msg,controls,note,markup='<span class="mark">+</span>'){
 phase=p;
 for(const id of ["ratings","arrows","start","done"])$(id).hidden=controls!==id;
 $("stop").hidden=["idle","done"].includes(p);
 text("prompt",msg);text("tasknote",note);$("picture").innerHTML=markup;
 for(const id of ["left","right"])$(id).disabled=false;
}
function onFrame(name,when,fn){
 const stamp=token;
 function tick(){
   if(stamp!==token)return;
   if(clock()<when){requestAnimationFrame(tick);return}
   const now=clock();
   run.events.push({name,scheduled:when,callback:now,index:run.trials.length});
   fn(now);
 }
 requestAnimationFrame(tick);
}
function rating(){
 text("round","Round "+(run.trials.length+1)+" of "+plan.length);
 screen("rate","How ready do you feel?","ratings","1 = not ready · 5 = very ready");
}
function start(mode){
 if(phase!=="idle")return;
 token++;clearCue();$("pause").hidden=true;
 plan=schedule().slice(0,mode==="full"?8:1);
 const now=clock();
 run={version:"ida-read-1",mode,run:Array.from(crypto.getRandomValues(new Uint32Array(4))).join("-"),
      complete:false,interruptions:[],trials:[],events:[],plan,originMs:performance.timeOrigin};
 $("console").scrollIntoView({block:"center"});
 screen("setup","Starting…",null,"Escape stops the run.");
 onFrame("baseline",now,t=>{
   run.base=t;
   text("round",mode==="full"?"Baseline · 60 seconds":"Preview · short timings");
   screen("baseline","Look at the centre mark",null,"Keep your eyes open. Wait for the readiness question.");
   onFrame("rating",t+(mode==="full"?60:1.2),rating);
 });
}
function pattern(tr){
 const j=random(5)*6+random(3)+(tr.odd==="R"?3:0);
 const tilt=random(2)?1:-1;tr.pattern={j,tilt};
 let g='<svg viewBox="0 0 300 200" role="img" aria-label="Visual search, choose the half containing the odd line">';
 for(let k=0;k<30;k++){
  const x=30+k%6*46+(k%6>=3?10:0),y=20+40*Math.floor(k/6),angle=(k===j?(tr.hard?15:-35):35)*tilt;
  g+='<path d="M'+x+' '+(y-12)+'v24" stroke="#102f3a" stroke-width="5" stroke-linecap="round" transform="rotate('+angle+' '+x+' '+y+')"/>';
 }
 return g+'</svg>';
}
function rate(n){
 if(phase!=="rate")return;
 const short=run.mode==="preview";
 trial={...plan[run.trials.length],rating:n,search:null,searchRT:null,choice:null,rt:null};
 const pic=pattern(trial);
 screen("setup","Ready",null,"");
 onFrame("challenge",clock()+.35,t=>{
    trial.start=t;
    screen("search","Which half contains the odd line?","arrows","Choose once. The picture stays until the end of the interval.",pic);
    onFrame("return",t+(short?3:8),u=>{
      trial.returnAt=u;
      screen("rest","Look at the centre mark",null,"Choose the direction of the next arrow when it appears.");
      onFrame("probe",u+(short?2:20.25),p=>{
        trial.probe=p;
        screen("probe","Which way does the arrow point?","arrows","Two seconds to respond.",'<span class="mark">'+(trial.target==="L"?"←":"→")+'</span>');
        onFrame("end",p+2,finish);
      });
    });
 });
}
function respond(side){
 if(!["search","probe"].includes(phase))return;
 const search=phase==="search",field=search?"search":"choice";
 if(trial[field]!==null)return;
 const dt=clock()-(search?trial.start:trial.probe);
 if(dt>=(search?(run.mode==="preview"?3:8):2))return;
 trial[field]=side;
 trial[search?"searchRT":"rt"]=dt;
 $("left").disabled=$("right").disabled=true;
}
function finish(){
 run.trials.push(trial);
 if(run.trials.length<plan.length){rating();return}
 run.complete=true;
 summary();
}
function summary(){
 token++;$("pause").hidden=false;
 const n=run.trials.length, correct=run.trials.filter(x=>x.choice===x.target).length;
 text("round",run.complete?(run.mode==="full"?"Completed":"Preview only"):"Stopped · incomplete");
 screen("done",n?correct+" of "+n+" arrow responses correct":"No completed rounds","done",
    !run.complete?"This interrupted run is ineligible for analysis.":run.mode==="full"?"Save this log to pair it with separate sensor files. Timing and data quality still need checks.":"Preview timing is too short for the analysis.");
}
function stop(reason){
 if(!run||["idle","done"].includes(phase))return;
 run.interruptions.push({time:clock(),reason,phase});
 summary();
}
document.addEventListener("visibilitychange",()=>{if(document.hidden)stop("tab hidden")});
window.addEventListener("blur",()=>stop("window focus lost"));
document.addEventListener("keydown",e=>{
 if(e.key==="Escape")stop("manual");
 if(!e.repeat&&["ArrowLeft","ArrowRight"].includes(e.key)&&["search","probe"].includes(phase)){
    e.preventDefault();respond(e.key==="ArrowLeft"?"L":"R")
 }
});
for(let i=1;i<=5;i++){
 const b=document.createElement("button");b.textContent=String(i);b.onclick=()=>rate(i);$("ratings").append(b);
}
$("preview").onclick=()=>start("preview");$("full").onclick=()=>start("full");
$("left").onclick=()=>respond("L");$("right").onclick=()=>respond("R");
$("stop").onclick=()=>stop("manual");
$("again").onclick=()=>{run=trial=null;text("round","Ready to try");screen("idle","Choose a run","start","Nothing is uploaded. Saving the event log is optional.")};
$("save").onclick=()=>{
 const url=URL.createObjectURL(new Blob([JSON.stringify(run,null,2)],{type:"application/json"}));
 const a=document.createElement("a");a.href=url;a.download="events.json";a.click();
 setTimeout(()=>URL.revokeObjectURL(url),2000);
};
$("file").onchange=async e=>{
 const file=e.target.files[0];$("trial").hidden=true;$("trial").replaceChildren();text("sample","");text("result","");
 if(!file)return;
 try{
  if(file.size>5000000)throw Error();
  const obj=JSON.parse(await file.text());
  if(![1,12].includes(obj.sessions.length))throw Error();
  const rows=obj.sessions.flatMap(s=>s.rows);
  if(rows.length!==8*obj.sessions.length)throw Error();
  for(const x of rows){
    if(!Number.isFinite(x.y)||!Number.isInteger(x.session)||!Number.isInteger(x.trial)||!Array.isArray(x.reasons))throw Error();
    if(x.z!==null&&![x.distance,x.residue].every(a=>a.length===7&&a.every(Number.isFinite)))throw Error();
    $("trial").add(new Option("Session "+x.session+" · trial "+(x.trial+1)));
  }
  let result=rows.filter(x=>x.z!==null).length+" of "+rows.length+" trials with usable signals.";
  if(obj.report)result+="\nScreen · "+String(obj.report.status).slice(0,40);
  if(obj.report?.all_mae_s)for(let k of ["context","present","history","ordinary","shape","ida"]){
    result+="\n"+k+" · "+(obj.report.all_mae_s[k]*1000).toFixed(1)+" ms mean absolute error";
  }
  text("result",result);
  $("trial").onchange=()=>{
    const x=rows[$("trial").selectedIndex];
    text("sample",(x.z===null?"No signal estimate · "+x.reasons.join(", ").slice(0,300):
      "Distance · "+x.distance.map(d=>d.toFixed(2)).join(" → ")+"\nFinal residue · "+x.residue[6].toFixed(3))+
      "\nLater response cost · "+x.y.toFixed(3)+" s");
  };
  $("trial").hidden=false;$("trial").onchange();
 }catch{ text("result","Could not read this file. Choose the local analysis output from engine.py."); }
};

const suggestions={quiet:"Let the screen go. Take whatever quiet time you want. You can stop here.",
note:"If something feels unfinished, use your own paper to write one small next step and when you might return to it. Leave the details off this screen. You can stop at any time.",
stay:"Keep going with the activity you chose. No interruption is needed."};
function clearCue(){
 text("cue","Choose a pause or carry on. There is no timer or score.");
 $("dismiss").hidden=true;
}
$("dismiss").onclick=clearCue;
for(const id of Object.keys(suggestions))$(id).onclick=()=>{
 if(!["idle","done"].includes(phase))return;
 text("cue",suggestions[id]);$("dismiss").hidden=false;
};

// Archive comparisons stay independent of live trials, timing, and export.
{
 const leads=Array.from($("leads").children);
 // Mask bits in button order. The aggregate frequencies are in coverage/audit.txt.
 const sets=[[0,86],[1,1],[7,16],[4,1],[2,2],[6,2],[22,1]];
 function coverage(){
   const mask=leads.reduce((m,b,i)=>b.getAttribute("aria-pressed")==="true"?m|(1<<i):m,0);
   const groups=new Array(32).fill(0);
   for(const [code,count] of sets)groups[code&mask]+=count;
   const n=109-groups[0];
   const units=groups.slice(1).reduce((total,x)=>total+Math.floor(x/2),0);
   $("passgrid").replaceChildren(...Array.from({length:109},(_,i)=>{
     const dot=document.createElement("i");
     if(i<n)dot.className="ok";
     return dot;
   }));
   text("passes",n+" with a reference");
   text("without",(109-n)+" without");
   text("maxgain",units+" of 109");
   text("gainpoints",(100*units/109).toFixed(2));
 }
 for(const b of leads)b.onclick=()=>{
   b.setAttribute("aria-pressed",String(b.getAttribute("aria-pressed")!=="true"));
   coverage();
 };
 // Each row reproduces an aggregate comparison in coverage/pairs.txt.
 const cases=[
   [40,61,8,"The fallback ranks the run with fewer accepted windows as closed. The direction was chosen after seeing earlier results."],
   [43,60,6,"The fallback already got eight eligible pairs right. Alpha recovered the remaining 2.5 points and got all 11 right."],
   [43,60,6,"Swapping in the true answer for every eligible pair adds nothing over simple alpha here. The other 98 pairs stay with the fallback."],
   [107,0,2,"The contrast survives without filtering. This does not establish that discarded windows are reliable or justify removing quality checks."]
 ];
 function rankPair(){
   const row=cases[$("method").selectedIndex];
   text("points",(row[0]+row[1]/2)+" of 109");
   const labels=["correct","tied","wrong"];
   $("split").replaceChildren(...labels.map((label,i)=>{
     $("stack").children[i].style.width=(100*row[i]/109)+"%";
     const entry=document.createElement("span");
     entry.textContent=row[i]+" "+label;
     return entry;
   }));
   text("reason",row[3]);
 }
 $("method").onchange=rankPair;
 rankPair();
 coverage();
}

// Session 2 aggregate matrices. Rows are mentions and columns are correct targets.
{
 const cells={"E3-1":[[12,1,1,0,0],[4,3,2,2,1],[6,2,1,1,1],[3,3,1,0,0],[3,2,4,1,1]],"E3-2":[[3,2,4,7,11],[1,0,2,1,5],[0,0,2,0,5],[0,0,1,3,4],[0,0,1,2,2]],"E3-3":[[3,2,4,12,14],[0,1,1,4,3],[0,0,0,0,3],[0,0,0,0,2],[0,1,0,1,1]],"E4-1":[[10,3,5,3,1],[4,2,2,3,0],[2,0,3,1,0],[1,1,0,0,0],[5,4,2,1,0]],"E4-2":[[17,0,3,2,0],[7,1,3,2,0],[2,0,1,2,0],[5,1,0,1,0],[3,0,2,1,0]],"E4-3":[[29,2,2,3,1],[4,0,1,0,1],[4,0,0,1,0],[0,1,0,0,0],[1,0,1,0,0]]};
 function reportStudy(){
   const cap=+$("mentions").value, goal=+$("targets").value, group=$("promise").value;
   text("mentions-val",cap);
   text("targets-val",goal);
   $("joint-rows").replaceChildren();
   for(const source of ["E3","E4"]){
     const m=cells[source+"-"+group];
     let n=0, within=0, both=0;
     m.forEach((row,i)=>row.forEach((x,j)=>{
       n+=x;
       if(i<=cap){ within+=x; if(j>=goal)both+=x; }
     }));
     const head=document.createElement("div"), total=document.createElement("b");
     head.className="line";
     head.textContent=source==="E3"?"Reminder shown":"Reminder absent";
     total.textContent=both+" / "+n+" · "+(100*both/n).toFixed(1)+"%";
     head.append(total);
     const strip=document.createElement("div"), desc=document.createElement("p");
     strip.className="return-band";
     strip.setAttribute("aria-hidden","true");
     for(const v of [both,within-both,n-within]){
       const mark=document.createElement("i");
       mark.style.width=(100*v/n)+"%";
       strip.append(mark);
     }
     desc.textContent=within+" met the mention limit. Of those, "+(within-both)+" fell short on answers.";
     $("joint-rows").append(head,strip,desc);
   }
   text("joint-note",group==="3"?
     "With a promised reminder, the group that received it scored higher on both criteria together at every slider setting. These are 20 views of the same data.":
     "With the reminder shown, the 50% and 100% groups got about 75% of answers right. They mentioned the second job on 29.9% and 15.9% of checks respectively.");
 }
 $("promise").onchange=$("mentions").oninput=$("targets").oninput=reportStudy;
 $("reset-study").onclick=()=>{
   $("mentions").value=0;
   $("targets").value=3;
   $("promise").value="3";
   reportStudy();
 };
 reportStudy();
}
;(() => {
  const by = id => document.getElementById(id);
  const board = by('outcomes');
  if (!board) return;
  let apart = false;
  function draw() {
    const a = +by('offerRate').value, b = +by('quietRate').value;
    const both = apart ? Math.max(0, a+b-100) : Math.min(a,b);
    const best = Math.max(a,b), oracle = a+b-both, gain = oracle-best;
    const counts = [both,a-both,b-both,100-oracle];
    const names = ['both','offer','quiet','none'];
    board.replaceChildren();
    counts.forEach((n,j) => {
      by(['both','onlyOffer','onlyQuiet','neither'][j]).textContent = n;
      for(let i=0; i<n; i++){
        const tile = document.createElement('i');
        tile.className='ida-'+names[j];
        board.append(tile);
      }
    });
    by('offerCount').textContent=a+'%';
    by('quietCount').textContent=b+'%';
    by('nested').setAttribute('aria-pressed',String(!apart));
    by('splitChoice').setAttribute('aria-pressed',String(apart));
    by('lift').textContent=gain+' more '+(gain===1 ? 'person' : 'people')+' out of 100';
    by('explainChoice').textContent='The better fixed choice reaches '+best+'. Perfect selection reaches '+oracle+' in this example. '+(gain ? 'A real device must show it can identify who benefits.' : 'Even knowing both responses would add nothing here.');
  }
  by('nested').onclick=()=>{apart=false;draw();};
  by('splitChoice').onclick=()=>{apart=true;draw();};
  by('offerRate').oninput=by('quietRate').oninput=draw;
  by('highRates').onclick=()=>{apart=true;by('offerRate').value=95;by('quietRate').value=94;draw();};
  by('resetChoice').onclick=()=>{apart=false;by('offerRate').value=by('quietRate').value=50;draw();};
  draw();
})();

// Precomputed integer lower limits, independently regenerated by Match/exact.py.
(() => {
  const at = id => document.getElementById(id);
  const limits = [-20,-19,-18,-17,-16,-15,-13,-12,-10,-9,-7,-6,-4,-2,-1,1,4,6,9,12,15];
  const format = j => (100*j/218).toFixed(2);
  const presets = {halfSigns:10,highSigns:19,allSigns:20};
  function refresh() {
    const k = Number(at('signs').value), low = limits[k], high = -limits[20-k];
    at('sign-n').textContent = k;
    at('signs-grid').replaceChildren(...Array.from({length:20},(_,i)=>{
      const tile = document.createElement('i');
      tile.className=i<k?'matched':'';
      tile.textContent=i<k?'+':'−';
      return tile;
    }));
    at('match-points').textContent = format(2*k-20)+' percentage points';
    at('sign-range').textContent = 'Exact 95% interval from '+format(low)+' to '+format(high)+' points';
    at('five').textContent = low*100>5*218 ? 'Clears an illustrative five-point target in this example.' :
      high*100<5*218 ? 'Falls short of five points under this design.' : 'The interval still includes five points.';
    for (const [id,n] of Object.entries(presets)) at(id).setAttribute('aria-pressed',String(k===n));
  }
  for (const [id,n] of Object.entries(presets)) at(id).onclick=()=>{ at('signs').value=n; refresh(); };
  at('signs').oninput=refresh;
  refresh();
})();

/* Synthetic intention and behaviour comparison. No storage, sensing or delivery. */
;(() => {
  const at = key => document.getElementById("tw-"+key);
  const sets = {a:[80,80,0], b:[80,40,0], c:[75,55,15]};
  const keys = ['leave','stay','missing'];
  function render(){
    const m = +at('missing').value;
    at('m').textContent=m;
    for (const k of keys.slice(0,2)){
      at(k).max=100-m;
      const n = +at(k).value;
      at(k[0]).textContent=n+' / 100';
      const bar = at(k+'-bar');
      bar.style.width=n+'%';
      bar.nextElementSibling.style.width=m+'%';
    }
    const counts = keys.map(k=>+at(k).value);
    const lo = Math.min(counts[0],counts[1])-60, hi = lo+m;
    const signed = x => (x>0?'+':'')+x;
    at('delta').textContent=signed(lo)+(m?' to '+signed(hi):'')+' percentage '+(!m && Math.abs(lo)===1?'point':'points');
    at('answer').textContent = lo>0 ? 'Both groups do better in these counts.' :
      hi<0 ? 'At least one group does worse.' :
      hi===0 ? 'These counts rule out improvement in both groups together.' :
      'Missing answers could change the conclusion.';
    for(const [k,s] of Object.entries(sets)) at(k).setAttribute('aria-pressed',String(s.every((n,i)=>n===counts[i])));
  }
  for(const [k,s] of Object.entries(sets)) at(k).onclick=()=>{
    at('missing').value=s[2];
    for(const [i,t] of keys.slice(0,2).entries()){
      at(t).max=100-s[2];
      at(t).value=s[i];
    }
    render();
  };
  for(const k of keys) at(k).oninput=render;
  render();
})();
// Chen et al. Experiment 2. Aggregate ratings only. See ReturnEvidence/paired.txt.
{
  const scores=[
    [[11.88,15,1,6,1,2],[8.04,12,4,3,1,5]],
    [[2,9,0,5,0,11],[1.88,9,0,0,4,12]]
  ];
  let session=0;
  function pairedCues(){
    const other=$("nc-vs").selectedIndex;
    const [difference,up,tie,down,flat,worse]=scores[session][other];
    const count=up+tie+down;
    text("nc-work",count+" of 25 rated workload lower, "+flat+" the same and "+worse+" higher. The average was "+difference.toFixed(2)+" points lower.");
    text("nc-both","Among those "+count+", awareness was higher for "+up+", unchanged for "+tie+" and lower for "+down+".");
    text("nc-other","Green shows higher awareness with lower workload, cream unchanged awareness and orange lower awareness. Grey covers everyone else.");
    [...$("nc-bar").children].forEach((bar,i)=>bar.style.width=[up,tie,down,flat+worse][i]*4+"%");
    text("nc-max",other?"These are comparisons between two cues on the same people. The conditions can differ in how many arrows appear.":"Even knowing the scores in advance, selectively withholding the cue could save at most "+(session?"2.96":"0.28")+" additional workload points on average on these rows.");
    ["nc-fat","nc-rest"].forEach((id,i)=>$(id).setAttribute("aria-pressed",String(i===session)));
  }
  ["nc-fat","nc-rest"].forEach((id,i)=>$(id).onclick=()=>{session=i;pairedCues()});
  $("nc-vs").onchange=pairedCues;
  pairedCues();
}
