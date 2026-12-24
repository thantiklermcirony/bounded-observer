/* Run with node check.js. No libraries, browser, network or file writes needed. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {calculate} = require('./model.js');
const b = Math.log(2);
function near(x,y) {
  assert.ok(Number.isFinite(x) && Math.abs(x-y) < 2e-10, x+' versus '+y);
}
const mul = ([x,y],[a,c]) => [x*a-y*c, x*c+y*a];
const conj = ([x,y]) => [x,-y];
const unit = angle => [Math.cos(angle),Math.sin(angle)];
const add = ([x,y],[a,c]) => [x+a,y+c];
const diff = ([x,y],[a,c]) => [x-a,y-c];
const scale = (z,[x,y]) => [z*x,z*y];
const power = ([x,y]) => x*x+y*y;

// Balance section 4. Build individual line contrasts, six triangles and five ratios.
// Deliberately perturb vertex phases and multiply different lines by different gains.
function thermalD(gain,m) {
  function line(j,gap) {
    const phase = .11*j*j-.11*(j+gap)**2 + (gap===1 ? .54 : -.47);
    const x = j - 3.5 + gap/2 + .37;
    return scale(1+.08*j,mul([x,-gap*gain*m/2],unit(phase)));
  }
  const T = Array.from({length:6}, (_,j) =>
    mul(mul(line(j,1),line(j+1,1)),conj(line(j,2))));
  let K = T.slice(1).map((t,j) => {
    const [x,y] = mul(conj(T[j]),t);
    return x/y;
  });
  while (K.length > 1) K = K.slice(1).map((k,i) => k-K[i]);
  return K[0];
}

// Frame section 5. Simulate the eight scalar readings with unequal arm amplitudes.
function frameP(gain,h) {
  function arm(sign) {
    const read = angle => 2.2+sign*.4-(.75+.11*sign)*
      Math.cos(angle-.27+sign*h*b-sign*gain*b);
    return [read(Math.PI)-read(0),read(-Math.PI/2)-read(Math.PI/2)];
  }
  const [x,y] = mul(arm(1),conj(arm(-1)));
  return Math.atan2(y,x);
}

// Return section 2. Two label launches, two states, and two dephased states.
// The hidden rotation is either common after all addresses or tied to each site.
function parked(gain,h,common) {
  function address(j) {
    const f = j===1 ? 1 : .5, g = j===-1 ? 1 : .5;
    const efficiency = .74+.12*j;
    const A = efficiency*f*f/2, B = efficiency*g*g/2;
    const rotation = (common ? 1 : j)*h*b;
    return [[.5,0],[0,.5]].map(z => {
      const dephased = (A+B)/2;
      const raw = dephased+efficiency*f*g*mul(z,unit(rotation-j*gain*b))[0];
      assert.ok(0<=raw && raw<=1);
      return (raw-dephased)/(2*Math.sqrt(A*B));
    });
  }
  const [plus,minus,zero] = [1,-1,0].map(address);
  const C = (plus[0]+minus[0])/(2*zero[0]);
  near(plus[1]+minus[1],2*C*zero[1]);
  return C;
}

// Reference sections 3 and 4. Form both switched intensities from two unequal
// real-linear sensors and an unknown reference. No gain enters the ratio step.
function swapped(gain,m,swappable) {
  function tone(j,s) {
    const centre = (2*j-1)*(2.5-s)+.25+.25*s*s;
    const A = ([x,y]) => [.7*x-.21*y,.13*x+.47*y];
    const B = ([x,y]) => scale(swappable ? m : 1,[.31*x+.64*y,-.27*x+.38*y]);
    const reference = [.3+.1*j,-.24];
    function intensity(eta) {
      const energy = scale(centre,eta);
      const current = mul([0,-gain*(swappable ? 1 : m)/2],eta);
      return power(add(reference,add(A(energy),B(current)))) +
             power(add(reference,add(A(current),B(energy))));
    }
    return [(intensity([1,0])-intensity([-1,0]))/4,
            (intensity([0,-1])-intensity([0,1]))/4];
  }
  function single(j) {
    const F = tone(j,1);
    const [x,y] = mul(F,conj(diff(tone(j,0),F)));
    return -x/y;
  }
  return single(1)-single(0);
}

const flags = [false,true];
let cases = 0;
for (const scenario of ['unit','meter','signal'])
for (const thermal of flags) for (const drift of flags)
for (const park of flags) for (const swap of flags) {
  const x = calculate({scenario,thermal,drift,park,swap});
  const clean = scenario==='unit', after = scenario==='meter';
  const gain = clean ? 1 : 2;
  const m = !clean && thermal ? .5 : 1;
  const h = !clean && drift ? 1 : 0;
  const gt = m*gain, gf = gain-h;
  near(x.b,b);
  near(x.D,thermalD(gain,m));
  near(x.P,frameP(gain,h));
  assert.ok(Math.abs(x.P)<Math.PI);
  if (park) near(x.C,parked(gain,h,after));
  else assert.equal(x.C,null);
  if (swap) near(x.Q,swapped(gain,m,after));
  else assert.equal(x.Q,null);
  near(x.cross, gf*(1+gf**2)/(gt*(1+gt**2)));
  assert.equal(x.agree,gf===gt);
  assert.equal(x.count,2+Number(park)+Number(swap));
  const gains = [gt,gf,park ? (after ? gain : gf) : null,swap ? (after ? gain : gt) : null];
  assert.equal(x.separates.length,gains.filter(g=>g===2).length);
  ['D','P','C','Q'].forEach((key,i) => {
    assert.equal(x.separates.includes(key),gains[i]===2);
    if (gains[i]===null) assert.equal(x.implied[key],null);
    else near(x.implied[key],gains[i]);
  });
  cases++;
}
assert.equal(cases,48);
const ordinary = calculate({scenario:'unit'});
const upstream = calculate({scenario:'signal'});
const exposed = calculate();
for (const key of ['D','P','C','Q','cross']) near(ordinary[key],upstream[key]);
for (const key of ['D','P','cross']) near(ordinary[key],exposed[key]);
near(ordinary.D,16);
near(ordinary.P,2*Math.log(2));
assert.equal(ordinary.C.toFixed(6),'0.769239');
assert.equal(exposed.C.toFixed(6),'0.183457');
near(ordinary.Q,6);
near(exposed.Q,3);
assert.throws(() => calculate({scenario:'invalid'}), RangeError);

// Also check local asset paths and the two browser scripts in a minimal event harness.
const source = file => fs.readFileSync(path.join(__dirname,file),'utf8');
const html = source('index.html');
assert.ok(html.includes("connect-src 'none'"));
assert.deepEqual(Array.from(html.matchAll(/<script defer src="(.+?)"/g),m=>m[1]),
                 ['model.js','app.js']);
for (const [,link] of html.matchAll(/(?:src|href)="([^"]+)"/g)) {
  assert.ok(!/^(?:[a-z]+:|\/)/i.test(link));
  // Chapter links are optional for a standalone copy. Both script files must exist.
  if (!link.startsWith('../')) assert.ok(fs.existsSync(path.join(__dirname,link)));
}
function element() {
  const listeners = {};
  const tokens = new Set();
  return {checked:false, disabled:false, textContent:'',
    addEventListener:(name,fn)=>{listeners[name] = fn;},
    change:()=>listeners.change(),
    classList:{toggle:(name,on)=>on ? tokens.add(name):tokens.delete(name),tokens}};
}
const ids = new Map(Array.from(html.matchAll(/ id="([^"]+)"/g),m=>[m[1],element()]));
const radios = Array.from(html.matchAll(/name="scenario" value="([^"]+)"/g),m=>
  ({...element(),name:'scenario',value:m[1]}));
const rows = Array.from(html.matchAll(/class="test" data-key="(.)"/g),m=>{
  const cells = {'.value':element(),'.rate':element()};
  return {...element(),dataset:{key:m[1]},querySelector:key=>cells[key]};
});
assert.equal(rows.length,4);
const inputs = ['thermal','drift','park','swap'].map(id=>ids.get(id));
for (const input of inputs) input.checked = true;
radios[1].checked=true;
const ui = vm.createContext({window:element(),document:{
  getElementById:id=>ids.get(id),
  querySelector:()=>radios.find(el=>el.checked),
  querySelectorAll:q=>q==='.test'?rows:[...radios,...inputs]
}});
vm.runInContext(source('model.js'),ui);
vm.runInContext(source('app.js'),ui);
function rates() {
  return rows.map(r=>r.querySelector('.rate').textContent).join(' ');
}
assert.equal(rates(),'1× 1× 2× 2×');
function choose(i) {
  radios.forEach((r,j)=>{r.checked=i===j;});
  radios[i].change();
}
function toggle(id) {
  const input=ids.get(id);
  input.checked=!input.checked;
  input.change();
}
toggle('park'); toggle('swap');
assert.equal(rates(),'1× 1× — —');
toggle('thermal');
assert.equal(rates(),'2× 1× — —');
assert.equal(ids.get('agreement').textContent,'Disagree');
choose(2);
toggle('park'); toggle('swap');
assert.equal(rates(),'1× 1× 1× 1×');
assert.ok(ids.get('verdict').textContent.includes('tie'));
choose(0);
assert.ok(ids.get('adjust').disabled);
choose(1);
assert.equal(rates(),'1× 1× 2× 2×');
console.log('48 input combinations matched independent triangle, arm, parked-site and swap calculations.');
console.log('Unit and upstream rival coincide. Meter rival changes C from 0.769239 to 0.183457 and Q from 6 to 3.');
console.log('Offline scripts, controls, inactive readings and model transitions passed.');
