'use strict';
// Run with node demo-check.js. Test the actual embedded program with a small
// model of its DOM. Browser layout and graphics rendering are separate checks.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const parts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(parts.length,1);
assert.doesNotMatch(html,/<script [^>]*src=|<link [^>]*stylesheet|@import/);
for(const link of ['README.md','Pairs.md','Convex/README.md'])assert.ok(html.includes('href="'+link+'"'));
const elements=Object.create(null);
for(const [tag,id] of html.matchAll(/<[^>]*\bid="([^"]+)"[^>]*>/g)){
  assert.equal(elements[id],undefined);
  const attrs=Object.fromEntries([...tag.matchAll(/([\w-]+)="([^"]*)"/g)].map(a=>[a[1],a[2]]));
  const obj={...attrs,style:{setProperty(k,v){this[k]=v}},setAttribute(k,v){this[k]=String(v)}};
  if(attrs.type==='range'){
    let top=Number(attrs.max),val=Number(attrs.value);
    Object.defineProperties(obj,{
      value:{get(){return String(val)},set(t){val=Math.min(top,Math.max(Number(attrs.min),Number(t))) }},
      max:{get(){return String(top)},set(t){top=Number(t);val=Math.min(top,val)}}
    });
  }
  elements[id]=obj;
}
const get=id=>{assert.ok(elements[id],id);return elements[id]};
const browser={document:{getElementById:get},Math};
vm.runInNewContext(parts[0][1],browser,{filename:'index.html'});
const read=id=>Number(get(id).textContent.replace('−','-'));
function near(x,y,tol=2e-12){assert.ok(Math.abs(x-y)<=tol,x+' vs '+y)}
function set(id,t){get(id).value=String(t);get(id).oninput()}
function press(id){get(id).onclick()}
// Independent double precision references using 48 Gauss nodes and a
// center-out binomial sum, with the two laws evaluated separately.
const refs=[
// n, final density, baseline yy, baseline yz, convex yy, convex yz
 [2,0,3.0436365393279068e-05,-.06873124690014928,.0007933264491712258,.584162525343092],
 [5,.25,.0020732048464967567,-.02619478455106522,.07404457780245001,.1547264647068459],
 [32,.25,.0004973315345860812,-.004068743890503874,.018868328583453452,.02505960553093105],
 [32,0,.0005464265307433347,-.004265067558762963,.043778779757708684,.03815865299102835],
 [64,.5,.00016149242329374503,-.0016131764265339763,.0033662898995647354,.007365389817813531],
 [256,.75,1.2996666824675354e-05,-.0002261680540140014,.00016962614215037348,.0008170771306839084],
 [256,0,7.203381978021449e-05,-.0005324946146493071,.0060193534576872595,.00486788039625973]
];
const laws=['base','free','convex'];
function display(n,m,z,i,expected){
  assert.equal(read('nOut'),n);assert.equal(read('mOut'),m);
  assert.equal(Number(get('reach').max),n);assert.equal(read('zOut'),z);
  near(read('theta'),4*Math.log(2/(1+z)),5.0001e-5);
  near(read('pair'+i),expected,5.0001e-7);
  near(read('cross'),(m-1)*expected,5.0001e-7);
  near(+get('contact').cx,228+94*(m-1)*expected,1e-8);
  for(let j=0;j<3;j++)assert.equal(get(laws[j])['aria-pressed'],String(j===i));
  for(const id of ['area','guide','arc'])assert.doesNotMatch(get(id).d,/NaN|Infinity|undefined/);
  assert.match(get('area').d,/^M.+Z$/);
}
display(32,32,.25,2,refs[2][5]);
for(const [n,z,yy0,yz0,yy2,yz2] of refs){
  set('total',n);set('density',z);press('all');
  for(let i=0;i<3;i++){
    const expected=[yz0,0,yz2][i];
    const moment=browser.evaluate(n,z,i);
    near(moment.yy,[yy0,0,yy2][i]);near(moment.yz,expected);
    press('all');press(laws[i]);display(n,n,z,i,expected);
    press('one');display(n,1,z,i,expected);
    set('reach',Math.ceil(n/2));display(n,Math.ceil(n/2),z,i,expected);
  }
}
press('reset');set('total',256);assert.equal(read('mOut'),256);
set('reach',17);set('total',128);assert.equal(read('mOut'),17);
set('total',6);assert.equal(read('mOut'),6);
set('total',2);set('density',1);
for(const [i,id] of laws.entries()){press(id);display(2,2,1,i,0)}
set('density',0);press('reset');display(32,32,.25,2,refs[2][5]);
let count=0;
for(let n=2;n<=256;n++)for(const z of [0,.25,.5,.75,.95,1]){
  for(let i=0;i<3;i++){
    const {yy,yz,theta}=browser.evaluate(n,z,i);
    near(theta,4*Math.log(2/(1+z)));
    if(z===1||i===1){assert.equal(yy,0);assert.equal(yz,0)}
    else assert.ok(i===2?yz>0:yz<0);
    const a=1+(n-1)*yy,b=(n-1)*yz;
    assert.ok(a>=1&&a<4&&a>b*b);
    count++;
  }
}
console.log(count+' moment and sign checks, '+refs.length+' reference settings, law switches, access, chart coordinates and reset passed.');
