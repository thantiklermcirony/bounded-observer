"use strict";
// Replay the page's actual script in a mock DOM with a pixel buffer.
const assert=require("node:assert/strict");
const vm=require("node:vm"),fs=require("node:fs"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,"index.html"),"utf8");
const scripts=[...html.matchAll(/<script>([\s\S]+?)<\/script>/g)];
assert.equal(scripts.length,1);
assert(!/(?:src=|https?:|fetch\(|import\()/i.test(html));
const elements={},sets={"[data-key]":[],"[data-layer]":[],"[data-at]":[]};
function item(){
 return {attrs:{},textContent:"",innerHTML:"",dataset:{},setAttribute(k,v){this.attrs[k]=String(v)}}
}
for(const [tag,id] of html.matchAll(/<[^>]*\bid="([^"]+)"[^>]*>/g)){
 assert(!elements[id]);const obj=item();elements[id]=obj;
 for(const [,key,val] of tag.matchAll(/(min|max|step|value)="([^"]+)"/g))obj[key]=Number(val)
}
for(const [tag] of html.matchAll(/<button data-[^>]*>/g)){
 const obj=item();
 for(const [,key,val] of tag.matchAll(/data-([a-z]+)="([^"]+)"/g))obj.dataset[key]=val;
 for(const k of ["key","layer","at"])if(k in obj.dataset)sets["[data-"+k+"]"].push(obj)
}
const el=id=>{assert(elements[id],id);return elements[id]};
let image;
Object.assign(el("sphere"),{width:68,setPointerCapture(){},getContext(){
 return {createImageData(w,h){return {data:new Uint8ClampedArray(4*w*h)}},putImageData(img){image=img.data}}
}});
const context=vm.createContext({Math,document:{getElementById:el,querySelectorAll:s=>sets[s]}});
vm.runInContext(scripts[0][1],context,{timeout:4000});
const {response,L,angular,field,shade,BETA}=vm.runInContext("({response,L,angular,field,shade,BETA})",context);
function close(x,y,tol=1e-11){assert(Math.abs(x-y)<tol,x+" != "+y)}
function inject(id,x){const e=el(id);assert(x>=e.min&&x<=e.max);e.value=x;e.oninput()}
const text=id=>el(id).textContent;
const click=id=>el(id).onclick();
function integrate(n){
 let sum=0;
 for(let i=0;i<n;i++){
  const z=(i+.5)/n,r=Math.sqrt(1-z*z);
  for(let j=0;j<n;j++){
   const t=(j+.5)*Math.PI/(4*n);
   sum+=angular(r*Math.cos(t),r*Math.sin(t),z)
  }
 }
 return sum/(n*n)
}
for(const n of [256,512]){
 const estimate=integrate(n);
 close(estimate,BETA,n===256?4e-9:1e-11);
 console.log("Spherical midpoint",n,"x",n,"beta",estimate.toFixed(12))
}
close(BETA**2,.3376015333,1e-10);
let max=0;
for(let i=0;i<=4000;i++){
 const s=i/1000;
 const p=response(s,2,1,1);
 assert(Number.isFinite(p)&&p>=0);
 close(response(s,-2,-1,-1),p);
 close(response(s,2,1,-1),0);
 close(response(s,0,1,1),0);
 if(s>=2.5&&s<=3.5)close(p,(2*BETA*s/3)**2);
 if(s<=2||s===4)close(p,0);
 max=Math.max(max,p)
}
assert(max>10000&&Math.log10(1+10*max)<6.1);
const f=s=>s**3*L(2*(s-2))*L(2*(4-s));
for(const s of [2.1,2.25,2.4,3,3.6,3.85]){
 const d=.0002;
 const deriv=(-f(s+2*d)+16*f(s+d)-30*f(s)+16*f(s-d)-f(s-2*d))/(12*d*d);
 close(response(s,1,1,1),(BETA*deriv/18)**2,2e-5)
}
console.log("4,001 time samples, sign and zero controls, derivative spot checks passed.");
for(let i=0;i<320;i++){
 const z=Math.cos(i+.4),r=Math.sqrt(1-z*z),x=r*Math.cos(i),y=r*Math.sin(i);
 for(const a of [1,-1])for(const b of [1,-1]){
  const u=field("CK",x,y,z,a,b);
  close(u,field("C",x,y,z,a,b)*field("K",x,y,z,a,b));
  close((u+field("CK",y,x,z,a,b))/2,(a+b)/2*angular(x,y,z))
 }
}
const pixels=new Uint8ClampedArray(460*460*4);
shade("K",1,1,27,460,pixels);
for(let c=0;c<2;c++){
 let count=0;
 for(let i=0;i<pixels.length;i+=4)if(pixels[i+c*2]>pixels[i+2-c*2]+35)count++;
 assert(count>8000)
}
assert.equal(text("reading"),"0.337602");
for(const e of sets["[data-layer]"]){e.onclick();assert.equal(e.attrs["aria-pressed"],"true");assert(image.some(x=>x>0))}
for(const e of sets["[data-key]"]){e.onclick();assert.equal(e.attrs["aria-pressed"],"true")}
assert.equal(text("reading"),"0.337602");sets["[data-key]"][0].onclick();assert.equal(text("reading"),"0");
click("reset");for(const e of sets["[data-at]"]){e.onclick();assert.equal(e.attrs["aria-pressed"],"true")}
click("window");assert.equal(text("sVal"),"3.000");click("wide");
for(let i=-20;i<=20;i++){
 inject("lambda",i/10);
 assert(!/NaN|Infinity/.test(el("curve").attrs.d));
 close(Number(text("reading")),(i*BETA/10)**2,.000001)
}
click("off");assert.equal(text("reading"),"0");inject("yaw",-180);inject("yaw",180);
const canvas=el("sphere");canvas.onpointerdown({pointerId:1,clientX:80});canvas.onpointermove({clientX:204});canvas.onpointerup();
inject("time",2.18);assert.equal(el("wide").attrs["aria-pressed"],"true");
click("reset");assert.equal(text("reading"),"0.337602");
console.log("Angular layers, full-size pixel buffer, rotation, controls and all 41 couplings passed.");
for (const [key,k] of [['negative-surface',-1],['zero-surface',0],['positive-surface',1]]) {
 click(key);
 close(+text('pratio'),(1+k*BETA)**2,.000051);close(+text('nratio'),(1-k*BETA)**2,.000051);
 close((+text('pratio')-text('nratio'))/(4*BETA),k,.00005)
}
console.log("Signed curvature comparison and recovery passed for three unit models.");
console.log("Embedded offline JavaScript executed under Node.");
