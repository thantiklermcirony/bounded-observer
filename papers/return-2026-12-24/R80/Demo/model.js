'use strict';
const R80 = (() => {
  function choose(n,r) {
    if (r < 0 || r > n) return 0;
    let z=1;
    for(let j=1;j<=Math.min(r,n-r);j++) z=z*(n-j+1)/j;
    return z;
  }
  // n <= 20 keeps all coordinate counts exact as JavaScript integers.
  function count(L,R,k) {
    if (![L,R,k].every(Number.isInteger)||L<1||R<1||L+R>20||k<0) throw RangeError('Unsupported cut');
    let visible=0;
    const terms=[], s=Math.min(L,R);
    for (let m=-s;m<=s;m++) {
      const size=choose(2*L,L+m)*choose(2*R,R+m), seen=Math.abs(m)<=2*k;
      terms.push({m,size,seen});
      if (seen) visible+=size;
    }
    return {terms,visible,total:choose(2*(L+R),L+R),required:Math.ceil(s/2)};
  }
  function pair(u,v) {
    if (![u,v].every(x=>Number.isFinite(x)&&Math.abs(x)<=1)) throw RangeError('Contrast outside square');
    const z=u*u+v*v;
    // Smallest square around the target meeting the unit disk.
    const d=z>1?(Math.abs(u)+Math.abs(v)-Math.sqrt(2-(Math.abs(u)-Math.abs(v))**2))/2:0;
    const nearest=[u,v].map(x=>Math.sign(x)*Math.max(0,Math.abs(x)-d));
    // Unnormalized probabilities of outcome + and either +/- idler superposition.
    const joint=[u,v].map(x=>[(1+x)/16,(1-x)/16]);
    return {z,nearest,tv:d/2,joint};
  }
  return {count,pair};
})();
if(typeof module !== 'undefined') module.exports=R80;
