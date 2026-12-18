// Offline numerical tests on the exact decision function embedded in Start.html.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync(new URL('ida-return.html',import.meta.url),'utf8');
const js=html.split('<script>')[1].split('</script>')[0];
const calc=vm.runInNewContext(js+'\nevaluateCase;',{}, {timeout:1000});
const start={base:.6,rich:.9,cost:1,load:12,effect:2/3,flipped:false,failed:false};
const near=(x,y)=>assert.ok(Math.abs(x-y)<1e-8, x+' vs '+y);
const trials=[[{},1.7],[{base:.9},-1],[{load:0},-1],[{rich:.65},-.55],[{flipped:true},-5.5],[{failed:true},-1],[{effect:0},-1],[{base:1,rich:1},-1]];
for(const [params,target] of trials)near(calc({...start,...params}).net,target);
let n=0;
for(let a=50;a<=100;a+=5)for(let b=a;b<=100;b+=5)for(let cost of [0,1,6])for(let load of [0,4,12,20])for(let effect of [0,.1,.3,2/3,.8]){
 const m=calc({...start,base:a/100,rich:b/100,cost,load,effect});
 const candidates=[m.basic.mean,m.actual.mean,m.ideal.mean];
 assert.ok(candidates.every(x=>x>=0&&x<=100));
 assert.ok(m.possible>=-1e-8&&m.possible<=m.perfect+1e-8);
 near(m.possible-cost,m.net);
 // Independent brute-force comparison across all four signal-dependent rules.
 const [u,v]=m.cases;
 for(const [obs,p] of [[m.basic,a/100],[m.ideal,b/100]]){
  const scores=[];
  for(let x of ['audio','quiet'])for(let y of ['audio','quiet'])
    scores.push((p*u[x]+(1-p)*v[x]+p*v[y]+(1-p)*u[y])/2);
  near(obs.mean,Math.min(...scores));
 }
 n++;
}
console.log(n+' scenarios and '+trials.length+' exact examples passed. No human outcomes.');
