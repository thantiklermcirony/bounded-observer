'use strict';
const ClockModel=(()=>{
  const weights=[
    [0.18073758000609572,0.33160621761658027,0.25358122523620846,0.1560499847607437,0.07802499238037185],
    [0.17740871478932893,0.302804507757515,0.24034060341738028,0.15972996490822922,0.11971620912754656],
    [0.0681260451298094,0.28677206026721797,0.349245582680151,0.10473160354601381,0.19112470837680787],
    [0.26468272991257563,0,0.20416881831138767,0.31652668456122884,0.21462176721480788],
    [0.0024974776896172263,0.48335353115178425,0.021334234356402335,0.35250178340207,0.14031297340012625],
    [0.17660131499902124,0.001669221641402429,0.423436362537005,0.32266530667628573,0.0756277941462856],
    [0.000045792438141959994,0.39998168624020974,0.39998168120730554,0.17142072011797982,0.02857011999636282],
    [0.2734375,0.4375,0.21875,0.0625,0.0078125]
  ];
  const floor=[(3280/3281)**2,.98480706450906,.82478474962099,.35895860900734,
               .09428479046637,.01070829772497,.00061222620360,1/65536];
  const omega=[-4,-3,-2,-1,0,1,2,3,4], q=Math.sqrt(3/32);
  const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
  function orthogonal(d){
    const root=omega.map(j=>Math.sqrt(weights[d-1][Math.abs(j)]/(j===0?1:2)));
    const Q=[];
    for(let k=0;k<d;++k){
      let v=root.map((w,j)=>w*omega[j]**k);
      for(let pass=0;pass<2;++pass)for(const col of Q){
        const c=dot(col,v);
        v=v.map((x,j)=>x-c*col[j]);
      }
      const n=Math.hypot(...v);
      if(n<1e-13)throw Error('singular depth');
      Q.push(v.map(x=>x/n));
    }
    return {root,Q};
  }
  const rows=weights.map((_,i)=>orthogonal(i+1));
  function at(d,theta){
    const {root,Q}=rows[d-1];
    const re=root.map((x,j)=>x*Math.cos(omega[j]*theta));
    const im=root.map((x,j)=>x*Math.sin(omega[j]*theta));
    let p=1;
    for(const col of Q)p-=dot(re,col)**2+dot(im,col)**2;
    return Math.max(0,Math.min(p,1));
  }
  function U(n,r=.5){
    let u=0;
    for(let k=0;k<n;++k)u=(u+r)/(1+r*u);
    return u;
  }
  function T(n,x){
    let a=1,b=x;
    for(let j=1;j<n;++j)[a,b]=[b,2*x*b-a];
    return n>0?b:1;
  }
  const single=(theta,n=8)=>1-(T(n,Math.cos(theta/2)/Math.cos(Math.PI/6))/T(n,1/Math.cos(Math.PI/6)))**2;
  const eight=theta=>Math.sin(theta/2)**16;
  return {weights,floor,q,rows,dot,at,U,T,single,eight};
})();
if(typeof module!=='undefined')module.exports=ClockModel;
