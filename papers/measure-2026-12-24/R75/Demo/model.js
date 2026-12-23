"use strict";
const lab=(()=>{
const baseline={"1":[8.672313022448086e-05,26419],"0":[7.93892204060398e-05,18826],"-1":[7.310118247347286e-05,14180],"-2":[6.765620047596843e-05,11091]};
const bands=[[1,.686,.717],[0,.534,.558],[-1,.434,.459],[-2,.364,.391]];
const p=.008,pg=.0005,J=65536,d=2/147,e=2/161;
let c=1;
for(let j=74;j<=80;j++)c*=2*j/(2*j+1);
const K=d*(1-c),H=d/2*(d/e*c*c-1);
function decode(bin,late){
  let v=bin*pg/J;
  if(v<=0)return {ratio:null,label:null};
  let f=Math.min(.25,2*v/(K+Math.sqrt(K*K+4*H*v)));
  let ratio=late*p/(J*4*p*f);
  let row=bands.find(b=>b[1]<=ratio&&ratio<=b[2]);
  return {ratio,label:row?row[0]:null};
}
function measure(q,sign,j,t,pilot){
  const [base,late]=baseline[q];
  const g=base-2e-8*sign;
  const shift=(800*j-50800)/4e8;
  const raw=g+shift+t/4e8;
  const corrected=raw-(pilot?shift:0);
  const bin=Math.round(2*Math.tanh(corrected/2)*J/pg);
  return {base,g,shift,raw,corrected,bin,...decode(bin,late)};
}
const b=.00021,omega=1/2048-5e-8/4;
const ceiling=4*omega**2/((4*b)**2+4*omega**2);
const time=9*Math.PI/(omega-b);
return {measure,bands,ceiling,time};
})();
if(typeof module!=='undefined')module.exports=lab;
