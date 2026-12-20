// SelfMap.md, equal weights and one perfect two-step orientation check.
// Score in hundredths of a point above blind guessing. A check finishes
// before scoring on its second step and corrects every old entry.
function planMap(risk, steps) {
  function score(k) {
    let total = 0;
    for (let t = 1; t <= steps; t++) {
      if (t <= k) total += (50 - risk) * t;
      else if (t === k + 1) total += (50 - risk) * k;
      else total += 50 * (t - 2);
    }
    return total;
  }
  const skip = score(steps);
  let best = skip, choices = [steps];
  for (let k = 0; k <= steps - 2; k++) {
    const gain = score(k);
    if (gain > best) { best = gain; choices = [k]; }
    else if (gain === best) choices.push(k);
  }
  return { best: best / 100, skip: skip / 100, choices };
}

if (typeof module !== "undefined") module.exports = planMap;
if (typeof document !== "undefined") {
  const el = id => document.getElementById(id);
  const risk = el("risk"), horizon = el("horizon");
  function updateMap() {
    const steps = Number(horizon.value), p = Number(risk.value);
    const result = planMap(p, steps);
    const describe = k => k === steps ? "skip the check" : k === 0 ?
      "check immediately" : "check after " + k + (k === 1 ? " reading" : " readings");
    const label = result.choices.map(describe).join(" or ");
    el("map-choice").textContent = label.charAt(0).toUpperCase() + label.slice(1);
    el("map-score").textContent = "At " + p + "% risk with " + steps +
      " steps, the best plan earns " + result.best +
      " expected points above guessing. Skipping the check earns " + result.skip +
      "." + (result.choices.length > 1 ? " The diagram shows the first tied plan." : "");
    const strip = el("map-strip");
    strip.replaceChildren();
    const k = result.choices[0];
    for (let i = 0; i < steps; i++) {
      const step = document.createElement("span");
      const check = i >= k && i < k + 2;
      if (check) step.className = "reference-step";
      step.textContent = check ? "◆" : "●";
      strip.appendChild(step);
    }
  }
  risk.addEventListener("change", updateMap);
  horizon.addEventListener("change", updateMap);
  el("map-reset").addEventListener("click", () => {
    risk.value = "15";
    horizon.value = "20";
    updateMap();
  });
  updateMap();
  el("map-controls").hidden = false;
}
