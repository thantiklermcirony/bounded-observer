const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(__dirname+'/index.html','utf8');
const nodes={};
function node(){return {setAttribute(k,v){this[k]=v}}}
for(const a of src.matchAll(/ id="([^"]+)"/g))nodes[a[1]]=node();
const $=id=>nodes[id];
const buttons=Array.from(src.matchAll(/<button data-power="([^"]+)"/g),m=>Object.assign(node(),{dataset:{power:m[1]}}));
const {size,transfer}=vm.runInNewContext(src.split('<script>')[1].split('</script>')[0]+'\n;({size,transfer})',{document:{getElementById:$,querySelectorAll:()=>buttons}});
const near=(a,b,tol)=>assert(Math.abs(a-b)<tol,a+' vs '+b);
assert.equal(buttons.length,4);
for(let n=0;n<=16;n++)for(const btn of buttons){
 const s=btn.dataset.power;btn.onclick();$('n').value=n;$('n').oninput();
 const z=size(n,s);
 near(2**z,s==='log'?n+1:(2**s/256)**n,1e-10);
 assert.equal(btn['aria-pressed'],'true');
 assert.equal($('lineChart').innerHTML.match(/<circle/g).length,17)
}
console.log('68 power settings and graph positions passed.');
const expected=[.041902098,.018906273,.009185647,.0045501873,.0022672528,.0011320094];
let maxRadius=0;
for(let i=0;i<=6;i++){
 let peak=0;
 for(let j=1;j<=16;j++){
   const n=2**i,k=j/4,r=transfer(n,k),t=transfer(n,k,2);
   near(r.a*r.d-r.b*r.c,1,1e-9);near(r.gap,t.gap,2.e-8);near(r.over,t.over,1.e-9);
   near(r.over,(1+(r.l+1/r.l-2)/4)**(-.25),1e-9);
   assert(r.gap>0&&r.over>0&&r.over<=1);
   maxRadius=Math.max(maxRadius,72*(1+3*(Math.sqrt(r.l)-1)));
   assert(1+3*(1/Math.sqrt(r.l)-1)>0);
   if(j%2===0&&j<=8)peak=Math.max(peak,r.gap);
   $('cycles').value=i;$('wave').value=j;$('wave').oninput();
   near(+$('gap').textContent,t.gap,.00000053);
   assert(!/NaN|undefined/.test($('curve').innerHTML+$('gauss').innerHTML))
 }
 if(i>0)near(peak,expected[i-1],2.e-8);
}
console.log('112 wave settings, determinant, overlap, doubled resolution and SciPy comparison passed.');
console.log('Maximum illustrated radius',maxRadius.toFixed(3));
assert(maxRadius<130);
$('reset').onclick();assert.equal($('cycles').value,3);assert.equal($('wave').value,8);
assert.equal($('result').textContent,'Exactly on the boundary');
console.log('Reset passed.');
