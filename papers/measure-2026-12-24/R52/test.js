// Replay the standalone page. Run node test.js. Uses only Node builtins.
'use strict';
const fs=require('node:fs'), path=require('node:path'), vm=require('node:vm');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const page=read('index.html');
assert.doesNotMatch(page,/<(?:script|link|iframe|img)\b[^>]*(?:src|href)=|fetch\(|url\(|@import/i);
const tags=[...page.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(tags.length,1);
const ui=Object.create(null);
function register(html) {
  for(const [,name] of html.matchAll(/\bid="([^"]+)"/g)){
    assert.ok(!ui[name],name);
    ui[name]={
      attrs:{},evt:{},textContent:'',value:'',
      setAttribute(k,v){this.attrs[k]=String(v);},
      addEventListener(k,f){this.evt[k]=f;},
      set innerHTML(s){this.html=s;register(s);},
      get innerHTML(){return this.html;}
    };
  }
}
register(page.split('<script>')[0]);
const app=vm.createContext({document:{getElementById(id){assert.ok(ui[id],id);return ui[id];}}});
const run=s=>vm.runInContext(s,app,{timeout:2000,filename:'index.html'});
run(tags[0][1]);
const samples=run('samples');
const choose=i=>ui['s'+i].evt.click();
const press=id=>ui[id].evt.click();
const close=(x,y,eps=1e-9)=>assert.ok(x===y||Math.abs(x-y)<eps,x+' differs from '+y);
assert.equal(ui.sample.value,'3');
assert.equal(ui.t0ptr.textContent,'+1');
assert.equal(ui.t1ptr.textContent,'0');
assert.equal(ui.high.attrs['aria-pressed'],'true');
const groups=read('fine.txt').split(/^load /m).slice(1);
assert.equal(groups.length,2);
// Independently compute all probabilities with exact integer numerators at
// the decimal p in fine.txt, retaining tails too small for binary64.
function weights(p){
  const a=BigInt(Math.round(p*1e8)), b=100000000n-a;
  let c=1n;
  const v=[];
  for(let n=0n;n<=128n;n++){
    v.push(c*a**n*b**(128n-n));
    c=c*(128n-n)/(n+1n);
  }
  assert.equal(sum(v),10n**1024n);
  return v;
}
const sum=v=>v.reduce((a,b)=>a+b,0n);
function logpr(n) {
  if(n===0n)return -Infinity;
  const digits=n.toString();
  return Math.log(Number(digits.slice(0,16)))+(Math.max(digits.length-16,0)-1024)*Math.LN10;
}
const view=()=>['scale','time','e','h','q','mean'].map(k=>ui[k].textContent).concat(ui.hist.innerHTML,ui.tracks.innerHTML);
for(const [j,g] of groups.entries()) {
  const lambda=[.25,1][j];
  press(j?'high':'low');
  const file=g.split(/\r?\n/).filter(l=>/^0\.\d{8} /.test(l)).map(l=>l.split(/\s+/).slice(0,5).map(Number));
  assert.equal(Number(g.split(' ')[0]),lambda);
  assert.equal(file.length,8);
  assert.deepEqual(JSON.parse(JSON.stringify(samples[j])),[[1,0,0,1,Math.sqrt(4+lambda)],...file]);
  for(const [i,[x,t,p,e,h]] of samples[j].entries()) {
    choose(i);
    assert.equal(ui.sample.value,String(i));
    assert.equal(ui['s'+i].attrs['aria-pressed'],'true');
    close(h,Math.sqrt((1+x**3)**2+lambda*x**3*e),2e-8);
    assert.equal(ui.q.textContent,(p/2).toFixed(6));
    assert.equal(ui.h.textContent,h.toFixed(6));
    assert.equal(ui.time.textContent,t.toFixed(5));
    assert.equal(ui.e.textContent,e.toFixed(6));
    assert.equal((ui.hist.innerHTML.match(/<rect /g)||[]).length,129);
    const v=app.binomial(p), exact=weights(p);
    for(let n=0;n<=128;n++)close(v[n],logpr(exact[n]),3e-11);
    const original=view();
    for(const [k,d] of [10,60].entries()) {
      const total=[sum(exact.slice(0,d)),sum(exact.slice(d,128-d)),sum(exact.slice(128-d))];
      const probs=app.pointer(v,d);
      probs.forEach((l,n)=>close(l,logpr(total[n]),3e-11));
      const id='t'+k;
      assert.doesNotMatch(ui[id+'probs'].innerHTML+ui[id+'risk'].innerHTML,/NaN|Infinity|undefined/);
      if(p>0)assert.doesNotMatch(ui[id+'probs'].innerHTML,/<dd>0%/);
      for(const s of [1,-1]){
        press(id+(s===1?'p':'m'));
        assert.deepEqual(view(),original);
        const mode=total.indexOf(total.reduce((a,b)=>a>b?a:b));
        assert.equal(ui[id+'ptr'].textContent,app.signed(mode*s));
      }
    }
  }
  const hits=g.match(/Early sign not there (\S+), late sign there (\S+)/);
  const late=g.match(/At scale 4, first return absent (\S+), second absent (\S+)/);
  const v=app.binomial(samples[j][3][2]), w=app.binomial(samples[j][7][2]);
  const found=[app.sumLogs(v.slice(0,10)),app.sumLogs(v.slice(60)),app.sumLogs(w.slice(0,118)),app.sumLogs(w.slice(0,68))];
  // fine.txt tail checks use full p internally. Its printed rows round to 8 places.
  found.forEach((f,i)=>close(f,Math.log(Number([hits[1],hits[2],late[1],late[2]][i])),.0002));
}
choose(0);assert.equal(ui.prev.disabled,true);
press('next');assert.equal(ui.sample.value,'1');
press('prev');assert.equal(ui.sample.value,'0');
ui.sample.value='8';ui.sample.evt.change();
assert.equal(ui.next.disabled,true);
assert.equal(ui.t0ptr.textContent,'−2');
assert.equal(ui.t1ptr.textContent,'−2');
assert.match(ui.t0probs.innerHTML,/10<sup>−3\d\d/);
console.log('PASS. Two loads, 18 snapshots, all 2322 binomial weights and 108 pointer probabilities checked against exact decimal-input integer weights.');
console.log('PASS. Printed tail checks, expansion constraint, all selectors and independent signs with invariant background and transport charts.');
