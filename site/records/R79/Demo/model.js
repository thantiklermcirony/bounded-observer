'use strict';
const readings=(()=>{
  // Certified finite optimizations, rounded as in Second/frontier.txt.
  const balance=new Map([[2,.43301270],[3,.65751424],[4,.77642068],
    [5,.84449507],[6,.88633036],[7,.91359838],[8,.93224821],
    [10,.95527283],[12,.96834166],[16,.98179469],[20,.98820343]]);
  const levels=Object.freeze([...balance.keys()]);
  function pair(D,kind='X'){
    if(!balance.has(D)||!['X','q'].includes(kind)) throw RangeError('Choose a listed size and reading.');
    const x=Math.PI/(D+1), g=Math.cos(x);
    const w=Array.from({length:D},(_,k)=>2*g*Math.sin((k+1)*x)**2/(D+1));
    let lo=0,hi=Math.min(...w);
    for(let i=0;i<64;i++){
      const mid=(lo+hi)/2;
      if(w.reduce((sum,u)=>sum+Math.asin(mid/u),0)<Math.PI/2) lo=mid;
      else hi=mid;
    }
    const h=w.reduce((sum,u)=>sum+Math.sqrt(u*u-lo*lo),0);
    const convert=t=>kind==='X'?t:t/Math.sqrt(2+t*t);
    return {first:convert(g),next:convert(h),both:convert(balance.get(D)),D,kind};
  }
  function history(D=9,length=100){
    if(!Number.isInteger(D)||D<2||D>65||!Number.isInteger(length)||length<0||length>2000)
      throw RangeError('Invalid history length or level count.');
    let c=Array(D-1).fill(1/D);
    const a=1/Math.sqrt(3), bonus=(Math.SQRT2-1)/4, data=[];
    for(let j=0;j<=length;j++){
      data.push({v:a*c.reduce((sum,u)=>sum+u,0),a,c,p:1/D});
      c=c.map((u,i)=>u*(.5+bonus*((i===0)+(i===D-2)))+((c[i-1]||0)+(c[i+1]||0))/4);
    }
    return data;
  }
  function trace(deg){
    if(!(deg>=0&&deg<=90))throw RangeError('Allocation outside the model.');
    const d=deg*Math.PI/180,a=Math.PI/4-d/2;
    const first=Math.cos(d)/Math.sqrt(8),second=Math.cos(a)/Math.sqrt(8);
    const diff=second*Math.sin(a)**2;
    return {first,second,low:(1+diff)/2,high:(1-diff)/2};
  }
  return Object.freeze({pair,levels,history,trace});
})();
if(typeof module!=='undefined') module.exports=readings;
