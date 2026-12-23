/* Node-only check. No third-party packages required. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync(__dirname+'/index.html','utf-8').split('<script>')[1].split('</script>')[0];
const mock={};
const context={document:{getElementById(id){return mock[id]??={value:'2',checked:false,setAttribute(k,v){this[k]=v}}},querySelectorAll(){return []}}};
vm.runInNewContext(source,context);
assert.equal(mock.chance.textContent,'50.0%');
for(const swap of [true,false])for(const cut of [true,false]){
  for(let i=100;i<=300;i++){
    const t=i/100,{p,prob}=context.model(t,swap,cut);
    assert.ok(p>=.5&&p<=1);
    const n=cut?Math.min(t-1,1):t-1;
    const m=[52,16,8,4],h=[53,19,13,11];
    const angle=m.map((v,j)=>Math.PI/4*((h[j]-v)*n+2*j*(swap?-1:1)));
    const c2=(Math.pow(angle.reduce((v,a)=>v+Math.cos(a),0),2)+Math.pow(angle.reduce((v,a)=>v+Math.sin(a),0),2))/16;
    assert.ok(Math.abs((2*p-1)**2-(1-c2))<1e-12);
    for(let x=0;x<2;x++){
      assert.ok(Math.abs(prob[x].reduce((a,b)=>a+b,0)-1)<1e-12);
      if(t%1===0)assert.ok(prob[x][(x^Number(swap))+n*x]>1-1e-12);
    }
  }
}
mock.step.value='3';mock.step.oninput();assert.equal(mock.chance.textContent,'100.0%');
mock.cut.checked=true;mock.cut.onchange();assert.equal(mock.chance.textContent,'50.0%');
mock.clean.onclick();assert.equal(mock.chance.textContent,'100.0%');
console.log('804 time and control combinations and all decision paths passed.');
