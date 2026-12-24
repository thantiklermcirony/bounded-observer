'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const model=require('./model.js');
const read=p=>fs.readFileSync(path.join(__dirname,p),'utf8');
function table(file){
  return new Map(read(file).trim().split(/\r?\n/).filter(line=>/^\s*\d+\s/.test(line))
    .map(line=>line.trim().split(/\s+/).map(Number)).map(([D,...rest])=>[D,rest]));
}
function close(a,b,err=1e-11){assert.ok(Math.abs(a-b)<err,'Expected '+b+' got '+a);}
const prices=table('../Second/results.txt');
const balance=new Map(read('../Second/frontier.txt').split('Independent supports')[0].trim().split(/\r?\n/).slice(1)
  .map(line=>line.trim().split(/\s+/).map(Number)).map(([D,...rest])=>[D,rest]));
for(const D of model.levels){
  const [g,h,u,v]=prices.get(D),[,m,z]=balance.get(D);
  const first=model.pair(D), equal=model.pair(D,'q');
  close(first.first,g);close(first.next,h);close(first.both,m);
  close(equal.first,u);close(equal.next,v);close(equal.both,z,1e-8);
  assert(first.first>first.both && first.both>first.next);
  assert(equal.first>equal.both && equal.both>equal.next);
}
assert.throws(()=>model.pair(9),RangeError);
assert.throws(()=>model.pair(3,'wrong'),RangeError);
console.log('Two readings matched 11 sizes and both metrics against Second/results.txt and Second/frontier.txt.');
const returns=table('../Return/results.txt');
const h=model.history();
for(const [t,col] of [[0,0],[1,1],[10,2],[100,3],[64,4]])close(h[t].v,returns.get(8)[col],6e-9);
assert.equal(h.findIndex(p=>p.v<=h[0].v/2),28);
for(let i=0;i<h.length;i++){
  const v=h[i];
  close(9*v.p,1);close(v.a,1/Math.sqrt(3));close(v.v,v.c.reduce((s,u)=>u+s,0)/Math.sqrt(3));
  assert(v.c.every(x=>x>0&&x<=v.p));
  if(i>0)assert(v.v<h[i-1].v);
  for(let j=0;j<8;j++)close(v.c[j],v.c[7-j]);
  const budget=v.c.reduce((s,c,j)=>s+c*(2*j*(7-j)+8*(2+Math.SQRT2)),0);
  if(i>0)close(h[i-1].budget-budget,h[i-1].v*Math.sqrt(3));
  v.budget=budget;
}
console.log('All 101 points passed the independent response-budget check. Half of the initial phase response is crossed after 28 uses.');
const html=read('index.html');
const nodes=new Map();
function node(){return {style:{},listeners:{},children:[],setAttribute(k,v){this[k]=v;},
  addEventListener(k,f){this.listeners[k]=f;},appendChild(c){this.children.push(c);}};}
for(const m of html.matchAll(/\bid="([^"]+)"/g)){assert(!nodes.has(m[1]));nodes.set(m[1],node());}
const get=id=>{assert(nodes.has(id),'Missing '+id);return nodes.get(id);};
const options={kind:{value:'X'},strategy:{value:'now'}};
const document={getElementById:get,querySelector:s=>options[s.match(/name="([^"]+)"/)[1]],
  querySelectorAll:()=>[get('size')],createElementNS:node,createElement:node};
get('size').value='0';get('uses').value='28';get('split').value='30';
vm.runInNewContext(read('app.js'),{readings:model,document});
assert.equal(get('bars').children.length,9);
for(let idx=0;idx<model.levels.length;idx++)for(const kind of ['X','q'])for(const strategy of ['now','equal','fresh']){
  get('size').value=String(idx);options.kind.value=kind;options.strategy.value=strategy;
  get('size').listeners.input();
  const {first,both,next}=model.pair(model.levels[idx],kind);
  const expected={now:[first,next],equal:[both,both],fresh:[first,first]}[strategy];
  assert.equal(get('summary').textContent,expected.map(x=>x.toFixed(5)).join('  →  '));
  assert.equal(get('read')['data-focus'],strategy);
  const y=parseFloat(get('leftB').style.top);
  assert(y>5&&y<91);
}
for(let j=0;j<=100;j++){
  get('uses').value=String(j);get('uses').listeners.input();
  assert.equal(get('phase').textContent,h[j].v.toFixed(5));
}
console.log('Display logic passed for 66 strategy and size combinations plus every prior-use setting.');

for(let k=0;k<=90;k++){
  get('split').value=String(k);get('split').listeners.input();
  const {first,second,low,high}=model.trace(k);
  close(low+high,1);close((low-high),second*(1-8*second*second));
  close(8*first*first,1-(16*second*second-1)**2);
  assert.equal(get('qA').textContent,first.toFixed(5));
  assert.equal(get('qB').textContent,second.toFixed(5));
}
get('both').listeners.click();
assert.equal(get('qA').textContent,get('qB').textContent);
const pair=read('../bridge.txt').match(/Reused sign-plus probabilities ([\d.]+) ([\d.]+)\. Reset/);
close(model.trace(30).low,Number(pair[1]),1e-10);
close(model.trace(30).high,Number(pair[2]),1e-10);
console.log('All 91 joint allocations passed. The balanced display matches the full channel calculation.');
