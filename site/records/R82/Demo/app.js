"use strict";
const byId = id => document.getElementById(id);
const {predict, orders, presets} = window.Scattering;
const inputs = [
  ["x", "Single gap · x", 0.25, 3, "Exchange at u"],
  ["z", "Double gap · z", 0.25, 6, "Exchange at 2u"],
  ["h", "Bias at u · h", -1, 1, "Chance of R at u"],
  ["k", "Bias at 2u · k", -1, 1, "Chance of R at 2u"]
];
const percent = p => (100*p).toFixed(2)+"%";
const points = p => p > 0 && p < 0.00005 ? "<0.005" : (100*p).toFixed(2);
const plot = byId("plot");
const px = z => 64+(z-0.25)*478/5.75;
const py = p => 195-236*(p-0.25);

for (const [id,title,min,max,hint] of inputs) {
  if (id === "h") {
    byId("controls").insertAdjacentHTML("beforeend", '<h2 class="calibration">Phase choices</h2><p class="small">Each collision uses rule R or its complex conjugate. A bias of zero gives each an equal chance.</p>');
  }
  const group = document.createElement("div");
  group.className = "group";
  group.innerHTML = '<div class="row"><label for="'+id+'">'+title+'</label><output for="'+id+'" id="value'+id+'"></output></div>' +
    '<input type="range" id="'+id+'" min="'+min+'" max="'+max+'" step="0.01" aria-describedby="hint'+id+'">' +
    '<div class="hint" id="hint'+id+'">'+hint+' &nbsp; <b id="prob'+id+'"></b></div>';
  byId("controls").append(group);
  byId(id).addEventListener("input", refresh);
}

for (const z of [0.25,1,2,3,4,5,6]) {
  const tick = document.createElementNS("http://www.w3.org/2000/svg","text");
  tick.setAttribute("x",px(z));
  tick.setAttribute("y",224);
  tick.textContent = z;
  byId("ticks").append(tick);
}

function refresh() {
  const values = inputs.map(([id]) => Number(byId(id).value));
  const [x,z,h,k] = values;
  const m = predict(...values);
  const [l,r] = orders(...values);
  const rates = [m.p,m.q,(1+h)/2,(1+k)/2];
  inputs.forEach(([id],i) => {
    byId("value"+id).textContent = values[i].toFixed(2);
    byId("prob"+id).textContent = percent(rates[i]);
  });
  document.querySelectorAll("[data-key]").forEach(btn => {
    const selected = presets[btn.dataset.key].every((v,i) => v === values[i]);
    btn.setAttribute("aria-pressed",String(selected));
  });
  byId("L").textContent = percent(l);
  byId("R").textContent = percent(r);
  byId("mean").textContent = percent(m.mean);
  byId("meter").textContent = percent(m.meter);
  byId("excess").textContent = points(m.excess);
  m.terms.forEach((term,i) => {
    byId("t"+i).textContent = points(term);
    byId("b"+i).style.width = (100*term/0.75)+"%";
  });
  const path = [];
  for (let i=0; i<=575; i++) {
    const t = (25+i)/100;
    path.push((i?"L":"M")+px(t).toFixed(2)+" "+py(predict(x,t,h,k).mean).toFixed(2));
  }
  byId("trace").setAttribute("d",path.join(" "));
  byId("guide").setAttribute("d","M"+px(z)+" 18 V195");
  byId("marker").setAttribute("cx",px(z));
  byId("marker").setAttribute("cy",py(m.mean));
  const verdict = byId("verdict");
  verdict.classList.toggle("more",m.excess>0);
  if (!m.excess) {
    verdict.textContent = "Exactly 25%. Both gaps have a definite, matching sign and z = 2x. Reversing both signs preserves this result.";
  } else if (h === 0 && k === 0) {
    verdict.textContent = "Random swaps preserve the pair rates at these same settings. The three-spin test lifts the mean above 25%.";
  } else {
    const causes = ["single-gap mixing", "double-gap mixing", "the gap mismatch"];
    const dominant = causes[m.terms.indexOf(Math.max(...m.terms))];
    verdict.textContent = "The largest contribution comes from "+dominant+". To reach 25%, choose h = k = +1 or −1 and set z to "+(2*x).toFixed(2)+".";
  }
}

function applyPreset(key) {
  inputs.forEach(([id],i) => { byId(id).value = presets[key][i]; });
  refresh();
}
document.querySelectorAll("[data-key]").forEach(btn => {
  btn.addEventListener("click",() => applyPreset(btn.dataset.key));
});
plot.addEventListener("click",e => {
  const point = new DOMPoint(e.clientX,e.clientY).matrixTransform(plot.getScreenCTM().inverse());
  byId("z").value = Math.max(0.25, Math.min(6, (point.x-64)*5.75/478+0.25)).toFixed(2);
  refresh();
});
applyPreset("coherent");
