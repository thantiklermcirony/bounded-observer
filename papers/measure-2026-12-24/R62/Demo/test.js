'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const js=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0];
let image,draws=0;
const canvas={createImageData:(x,y)=>({data:new Uint8ClampedArray(x*y*4)}),putImageData:out=>{draws++;image=out.data}};
const elems={};
const el=()=>({style:{},width:96,setAttribute(k,v){this[k]=v},getContext(){return canvas},setPointerCapture(){}});
const $=id=>elems[id]??=el(),buttons=Array.from({length:5},el);
let cb;
const run=vm.runInNewContext(js+'\n;({source,solve,eigen,presets})',{document:{getElementById:$,querySelectorAll:()=>buttons},requestAnimationFrame:f=>cb=f,cancelAnimationFrame(){}});
const {source,solve,eigen}=run;
const near=(a,b)=>assert(Math.abs(a-b)<1e-10,[a,b].join(' vs '));
let count=0;
for(const k of [-2,-1,0,.05,1,2])for(const t of [-1,-.45,0,.025,.5,1])for(const d of [0,.025,.7,2])for(let w=0;w<=360;w+=3){
 const b=2*t*t,a=k-b,r=Math.hypot(a-b,2*d),E=eigen(source(k,t,d,w,false)),ref=[(k-r)/2,a,(k+r)/2];
 E.forEach((x,i)=>near(x,ref[i]));
 const S=solve(E,0);assert(S.ok);near(S.lo,k);near(S.hi,k);near(S.b,b);
 count++;
}
console.log(count,'rotated matrices agree with independent quadratic roots and exact reconstruction.');
// Construct witness eigenvalues at both interval endpoints, using rational eighths.
count=0;let rejected=0;
for(let i=-10;i<=10;i++)for(let j=i;j<=10;j++)for(let l=j;l<=10;l++)for(const e of [0,.125,.25,.5]){
 const L=i/8,A=j/8,H=l/8,S=solve([L,A,H],e);
 // Independent necessary and sufficient check by maximizing b.
 const bmax=H+e-Math.max(0,A-L-2*e);
 assert.equal(S.ok,bmax>=0);
 if(!S.ok){rejected++;continue}
 for(const k of [S.lo,S.hi]){
  const x=Math.max(L-e,k-H-e),z=k-x,y=Math.max(x,A-e);
  assert(x<=y&&y<=z&&k-y>=0);
  assert(Math.max(Math.abs(x-L),Math.abs(y-A),Math.abs(z-H))<=e);
  const E=eigen(source(k,Math.sqrt((k-y)/2),Math.sqrt((y-x)*(z-y)),53,false));
  E.forEach((v,p)=>near(v,[x,y,z][p]));
  count++;
 }
}
console.log(count,'feasible endpoint witnesses and',rejected,'rejected interval cases passed.');
buttons.forEach((el,i)=>{el.onclick();assert.equal($('kind').textContent,['Hyperbolic','Flat','Spherical','Spherical','Incompatible'][i]);assert(image.some(x=>x>0))});
$('err').value=.42;$('err').oninput();assert.equal($('kind').textContent,'Spherical');
$('err').value=.5;$('err').oninput();assert.equal($('kind').textContent,'Undecided');
$('reset').onclick();const before=$('mat').innerHTML,old=image.slice();
$('angle').value=144;$('angle').oninput();assert.notEqual($('mat').innerHTML,before);assert.notDeepEqual(old,image);
$('spin').onclick();cb(80);assert.equal($('angle').value,145);$('spin').onclick();
$('orb').onpointerdown({clientX:20});$('orb').onpointermove({clientX:120});assert.equal($('angle').value,210);$('orb').onlostpointercapture();
for(const key of ['k','t','d']){$(key).value=.5;$(key).oninput()}
console.log('Five presets, tolerance, reset, spin, drag and sliders passed in a simulated DOM ('+draws+' renders).');
