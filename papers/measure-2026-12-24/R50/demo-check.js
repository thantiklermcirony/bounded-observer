// Run with node demo-check.js. Uses only the standard library. No files written.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const page = fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
assert.doesNotMatch(page, /<(?:script|img|link|iframe)[^>]*\s(?:src|href)\s*=|@import|url\(/i);
const scripts = [...page.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length,1);
function mock() {
  return {
    clientWidth:328, attrs:{}, events:{}, textContent:'', innerHTML:'',
    addEventListener(name,fn){ this.events[name]=fn; },
    setAttribute(key,value){ this.attrs[key]=String(value); }
  };
}
const ui = Object.create(null);
for(const [,id] of page.matchAll(/\bid="([^"]+)"/g)) {
  assert.ok(!ui[id], 'Duplicate ID '+id);
  ui[id]=mock();
}
const window = mock();
const app = vm.createContext({document:{getElementById:id=>ui[id]},window});
vm.runInContext(scripts[0][1], app, {filename:'index.html',timeout:3000});
const close = (a,b,tol=1e-11) => assert.ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),a+' vs '+b);
const numeric = str => Number(str.replace(/[^0-9.]/g,''));
const drag = r => ui.radius.events.input({target:{value:String(r)}});
const click = id => {
  assert.ok(!ui[id].disabled, 'Disabled button '+id);
  ui[id].events.click();
};
const chartCheck = () => {
  for(const id of ['timePlot','costPlot']) {
    assert.equal(+ui[id].attrs.viewBox.split(' ')[2],ui[id].clientWidth);
    assert.doesNotMatch(ui[id].innerHTML,/NaN|Infinity|undefined/);
  }
};
assert.equal(ui.radius.value,'0.25');
click('halve');
assert.equal(ui.factor.textContent,'256×');
click('halve');
assert.equal(ui.radius.value,'0.0625');
assert.ok(ui.halve.disabled);
click('double');
assert.equal(ui.radius.value,'0.125');
click('reset');
assert.equal(ui.radius.value,'0.25');
click('double');
assert.ok(ui.double.disabled);
let prevented=false;
ui.radius.events.keydown({key:'ArrowLeft',preventDefault(){prevented=true;}});
assert.ok(prevented);
assert.equal(ui.radius.value,'0.495');
for(const width of [260,328,600,998]) {
  ui.timePlot.clientWidth=ui.costPlot.clientWidth=width;
  window.events.resize();
  chartCheck();
}
for(let i=50;i<=500;i++) {
  const r=i/1000, m=app.model(r), r2=r*r;
  drag(r);
  assert.equal(ui.halve.disabled,r<0.1);
  assert.equal(ui.double.disabled,r>0.25);
  close(+ui.disc.attrs.r,120*r);
  close(+ui.radius.value,r);
  close(m.p*r2,2048);
  close(m.energy*r2*r2,26.177031815974*2**21);
  close(m.factor,m.energy/app.model(0.5).energy);
  if(r>=0.1) close(app.model(r/2).energy,16*m.energy);
  close(m.signal*r2,330);
  close(m.noise**2*r2*r2,3062.5);
  close(m.rounding*r2,10);
  close((m.signal-m.rounding)/m.noise,320/Math.sqrt(3062.5));
  assert.ok((m.signal-m.rounding)>5.78*m.noise);
  close(m.early[0],0);
  close(m.early[1],0.6*r);
  close(m.late[0],2.6-0.6*r);
  close(m.late[1],2.6);
  close(m.arrival,m.late[1]+r);
  close(m.slack,Math.PI-m.arrival);
  assert.ok(m.slack>0.04 && m.late[0]>m.early[1]);
  assert.match(ui.positive.textContent,/≥ \+/);
  assert.match(ui.negative.textContent,/≤ −/);
  const sig=numeric(ui.positive.textContent);
  assert.equal(sig,numeric(ui.negative.textContent));
  for(const diff of [m.signal-sig,numeric(ui.rounding.textContent)-m.rounding,
      numeric(ui.noise.textContent)-m.noise]) assert.ok(diff>=-1e-9 && diff<0.100000001);
  close(numeric(ui.arrival.textContent),m.arrival);
  const [,coeff,power]=ui.energy.innerHTML.match(/^([\d.]+) × 10<sup>(\d+)<\/sup>$/);
  close(+coeff*10**(+power),m.energy,0.0005);
  chartCheck();
  const rects=[...ui.timePlot.innerHTML.matchAll(/<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"/g)];
  assert.equal(rects.length,3);
  const scale=(ui.timePlot.clientWidth-20)/Math.PI;
  for (const [j,start,length] of [[0,2.6,r],[1,0,0.6*r],[2,2.6-0.6*r,0.6*r]]) {
    close(+rects[j][1],10+scale*start);
    close(+rects[j][3],scale*length);
  }
  assert.ok(+rects[1][2]<+rects[2][2]);
}
console.log('PASS: offline display, controls, SVG geometry, 451 radii and 401 halvings.');
console.log('Minimum light-only time left:',app.model(0.5).slack.toFixed(8));
console.log('In-range noise margin:',(320/Math.sqrt(3062.5)).toFixed(6));
