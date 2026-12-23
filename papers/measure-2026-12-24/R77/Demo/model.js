"use strict";
const scaleModel = (() => {
  // All energies in units of the hidden gap. Fixed orientation z = -1.
  const k=1/20000, xs=[.25,.5,.75];
  function run(mode,h,gain) {
    const t=gain*h, u=1-h*h, v=1+t*t;
    const w2=1e-4/[1,u*u,u][mode], d2=1.25/[1,v*v,v][mode];
    const opposed=xs.map(e=>{
      const a=d2*(1-t*t)-e*e, b=-2*d2*t, scale=e*w2*u/(a*a+b*b);
      const z=-a*scale, y=b*scale, n=z*z+y*y, den=n+k*k;
      return [n/den,.5+k*z/den,.5+k*y/den];
    });
    const common=[1,-1].map(s=>{
      const q=.5*w2*(1-s*h)**2/(d2*v-.25);
      return q*q/(q*q+k*k);
    });
    return {opposed,common};
  }
  // Inference has no access to the chosen strength, gain or normalization.
  function infer({opposed,common}) {
    const line=opposed.map(([p,r,s],i)=>{
      const a=2*r-1, b=2*s-1, t=-xs[i]*2*(1-p)/(k*(a*a+b*b));
      return [t*a,-t*b];
    });
    const slope=line[0].map((a,j)=>(a-line[1][j])/(xs[1]**2-xs[0]**2));
    const A=line[0].map((a,j)=>a+slope[j]*xs[0]**2);
    const residual=Math.hypot(...A.map((a,j)=>a-slope[j]*xs[2]**2-line[2][j]))/Math.hypot(...line[2]);
    const t=-A[1]/(Math.hypot(...A)+A[0]);
    const [q,p]=common, r=(p*(1-q)/(q*(1-p)))**.25;
    const h=(r-1)/(r+1);
    return {h,gain:t/h,t,residual,contrast:(p-q)/(p+q-2*p*q)};
  }
  return {run,infer};
})();
if (typeof module!=='undefined') module.exports=scaleModel;
