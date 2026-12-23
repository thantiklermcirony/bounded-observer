"use strict";
const $=id=>document.getElementById(id);
const pct=x=>(100*x).toFixed(2)+"%";
function update(){
  const h=+$("h").value/100, m=+$("mode").value;
  const a=scaleModel.run(m,.5,1),b=scaleModel.run(m,h,.5/h);
  const answer=scaleModel.infer(b);
  $("strength").textContent=h.toFixed(2);
  $("gain").textContent=(.5/h).toFixed(2);
  $("first").textContent=h===.5?"Both clocks now have identical settings.":m===2?"Both clocks give the same three readings at each setting.":"The detector already sees a difference in this mode.";
  $("readings").innerHTML=["0.25","0.50","0.75 · test"].map((x,i)=>
    "<tr><td>"+x+"</td><td>"+pct(a.opposed[i][0])+"</td><td>"+pct(b.opposed[i][0])+"</td></tr>").join("");
  for(const [key,item] of Object.entries({a,b})){
    item.common.forEach((p,i)=>{
      $(key+i).textContent=pct(p);
      $("b"+key+i).style.width=pct(p);
    });
  }
  $("result").textContent="From the readings alone, B has strength "+answer.h.toFixed(2)+" and gain "+answer.gain.toFixed(2)+".";
  $("residual").textContent="Fitted product for B = "+answer.t.toFixed(3)+". The relative error in the held-out complex response is "+(answer.residual<1e-12?"below 10⁻¹².":answer.residual.toExponential(3)+".");
}
$("mode").addEventListener("change",update);
$("h").addEventListener("input",update);
$("reset").addEventListener("click",()=>{$("mode").value="2";$("h").value="25";update();});
update();
