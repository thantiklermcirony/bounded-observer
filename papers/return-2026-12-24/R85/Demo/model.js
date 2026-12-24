"use strict";
function predictions(k) {
  if(!(k>=0&&Number.isFinite(k)))throw RangeError("Use a nonnegative momentum.");
  const E=k*k,H=1.5*Math.asinh(.75*k)/Math.log(2),a=11*E-25,b=14*E-35;
  const f=k*(4408+422*E)/(2715+505*E);
  return {target:1/(1+H*H),bare:1/(1+2.25*E),pole:a*a/(a*a+E*b*b),moving:1/(1+f*f)};
}
function clock(spin,base,added) {
  if(!Number.isFinite(spin)||Math.abs(spin)>1||!Number.isFinite(base)||!Number.isFinite(added))
    throw RangeError("Check the spin and time inputs.");
  const Z=Math.abs(spin)/2-base-added;
  return {Z,total:base+added};
}
if(typeof module!=="undefined")module.exports={predictions,clock};
