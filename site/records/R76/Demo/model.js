"use strict";
function compute(table,j,step,mode,split=false){
  const f=j/100, z=1-2*f, angle=Math.asin(Math.sqrt(f));
  const c=mode===2?Math.cos(4*angle):Math.cos(2*Math.atan(2*Math.tan(angle)));
  const p=table[0][0][step], q=mode===2?p:table[mode][j][step];
  const r=(p+q)/2;
  const x=split?0:(p-q*c)/2, v=(p+q*c)/2;
  return {p,q,r,z,x,v,delta:x+v-r, w:(v-x)/(2*r-x-v), expected:(5*z-3)/(5-3*z)};
}
if(typeof module!=='undefined')module.exports=compute;
