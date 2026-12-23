"use strict";
const $=id=>document.getElementById(id);
let q=-1,s=1;
const word=x=>x===1?"+1":String(x).replace("-","−");
function scale(x){
   return (x>0?"+":"")+(x*1e6).toFixed(5).replace("-","−");
}
function plot(r){
   const X=v=>18+432*(v-.3)/.5;
   let g='<rect x="18" y="37" width="432" height="19" rx="3" fill="#e7edea"/>';
   for(const [a,lo,hi] of lab.bands){
     g+='<rect x="'+X(lo)+'" y="37" width="'+(X(hi)-X(lo))+'" height="19" rx="2" fill="#16887e"/>';
     g+='<text x="'+X((lo+hi)/2)+'" y="23" text-anchor="middle" fill="#075d59" font-weight="700">q '+word(a)+'</text>';
   }
   for(let k=3;k<=8;k++)g+='<text x="'+X(k/10)+'" y="81" class="bar" text-anchor="middle">'+(k/10).toFixed(1)+'</text>';
   if(r!==null){
     const x=Math.max(18,Math.min(450,X(r)));
     g+='<path d="M'+x+' 30v33" stroke="#ae421e" stroke-width="3"/><circle cx="'+x+'" cy="46.5" r="5" fill="#ae421e" stroke="#fffefa" stroke-width="1.5"/>';
     if(r<.3||r>.8)g+='<text x="235" y="102" text-anchor="middle" class="bar">Ratio outside this scale</text>';
   }
   $('plot').innerHTML=g;
}
function draw(){
   const j=+$("j").value,t=+$("t").value,show=$("pilot").checked;
   const row=lab.measure(q,s,j,t,show);
   for(const b of document.querySelectorAll("button")){
     b.setAttribute("aria-pressed",String(b.dataset.s!==undefined?+b.dataset.s===s:+b.dataset.q===q));
   }
   $("bits").innerHTML=[...j.toString(2).padStart(7,"0")].map(d=>'<span class="'+(d==="1"&&show?"lit":"")+'">'+(show?d:"·")+'</span>').join("");
   $("word").textContent=j+" / 127";
   $("fine").textContent=(t*2.5).toFixed(1)+" billionths";
   $("raw").textContent=scale(row.raw);
   $("removed").textContent=show?scale(-row.shift):"Off";
   $("fixed").textContent=scale(row.corrected);
   $("ratio").textContent=row.ratio===null?"Unavailable":row.ratio.toFixed(6);
   plot(row.ratio);
   const ok=row.label===q;
   $("result").className=ok?"":"miss";
   $("result").textContent=row.label===null?"No matching geometry":(ok?"Correct":"Incorrect")+" label, q = "+word(row.label);
   $("explain").textContent=show?"The observer removes the shared part of the disturbance. The unknown fine shift remains within tolerance.":ok?"The raw value happens to land in the correct band. Move the disturbance slider to test its limits.":row.label===null?"The receiver rejects this reading. Try restoring the seven-bit message.":"The raw value falls in another band. Restore the message to see the corrected reading.";
}
for(const b of document.querySelectorAll("button"))b.onclick=()=>{
  if(b.dataset.q!==undefined)q=+b.dataset.q;else s=+b.dataset.s;draw();
};
for(const el of document.querySelectorAll("input"))el.oninput=draw;
draw();
