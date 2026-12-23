"use strict";
const $=id=>document.getElementById(id);
let mode=0;
function redraw(){
 const f=+$("flip").value,t=+$("time").value,i=t+16,split=$("split").checked;
 const a=compute(curves,f,i,mode,split), pct=x=>(x*100).toFixed(2)+"%", fmt=x=>Math.abs(x)<.00005?"0.000":x.toFixed(3);
 document.querySelectorAll("[data-mode]").forEach(b=>b.setAttribute("aria-pressed",String(+b.dataset.mode===mode)));
 $("tp").textContent=t===0?"Nominal":(t>0?"+":"")+(t/20).toFixed(2);
 $("fp").textContent=f+"%";
 $("title").textContent=Math.abs(a.x-a.v)<1e-9?"The two readings agree":a.x>a.v?"The X reading is larger":"The Z reading is larger";
 for(const [axis,val] of [["x",a.x],["z",a.v]]){
   $("b"+axis).style.width=(100*Math.abs(val))+"%";$("e"+axis).textContent=fmt(val);
 }
 $("ready").textContent=pct(a.r);$("pred").textContent=fmt(a.expected);$("seen").textContent=fmt(a.w);
 $("rule").textContent="Sum of readings "+fmt(a.x+a.v)+"   ·   Ready without probes "+fmt(a.p);
 const message=split?"Independent signs erase the shared reference. The forecast assumes a common sign.":(Math.abs(a.w-a.expected)<1e-7?"The paired contrast matches the forecast.":"This interaction misses the UHL forecast.");
 $("note").textContent=message+" "+(a.delta>1e-8?"The sum exceeds readiness by "+fmt(a.delta)+". The two-axis test detects entanglement.":"The two-axis test is inconclusive here.");
 const X=n=>54+n*16.6,Y=p=>156-138*p;
 const list=Array.from({length:33},(_,j)=>compute(curves,f,j,mode,split));
 const poly=k=>list.map((o,j)=>X(j)+","+Y(o[k])).join(" ");
 $("chart").innerHTML=[0,.5,1].map(v=>'<path d="M54 '+Y(v)+'H590" stroke="#dde4e2"/><text x="45" y="'+(Y(v)+5)+'" text-anchor="end" fill="#536970" font-size="14">'+100*v+'%</text>').join("")+
 '<polyline points="'+poly("r")+'" stroke="#167d70" stroke-width="4" fill="none"/><polyline points="'+poly("p")+'" stroke="#52707b" stroke-dasharray="6 5" stroke-width="2" fill="none"/>'+
 '<path d="M'+X(i)+' 12V158" stroke="#192d33" stroke-width="1.5"/><circle cx="'+X(i)+'" cy="'+Y(a.r)+'" fill="#167d70" stroke="white" stroke-width="2" r="6"/>'+
 '<g font-size="14" fill="#536970"><text x="54" y="178">Earlier</text><text x="320" y="178" text-anchor="middle">Nominal</text><text x="590" y="178" text-anchor="end">Later</text></g>';
}
for(const b of document.querySelectorAll("[data-mode]"))b.onclick=()=>{mode=+b.dataset.mode;redraw()};
for(const id of ["time","flip","split"])$(id).oninput=redraw;
$("reset").onclick=()=>{mode=0;$("flip").value=20;$("time").value=0;$("split").checked=false;redraw()};
redraw();
