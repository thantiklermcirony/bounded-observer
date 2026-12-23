"use strict";
const cutLab=(()=>{
  function choose(n,k){
    if(k<0||k>n)return 0n;
    let v=1n;
    for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);
    return v;
  }
  function stats(m){
    if(!Number.isInteger(m)||m<18||m>96)throw Error('half length');
    const D=choose(2*m,m), counts=Array.from({length:m+1},(_,k)=>choose(m,k)**2n);
    const before=counts.slice(0,18).reduce((a,b)=>a+b,0n);
    const count=D-before;
    const boundary=choose(m-1,17)**2n;
    return {m,D,counts,before,count,ready:Number(count)/Number(D),miss:Number(before)/Number(D),
      cap:(D/2n-1n).toString(2).length,
      disturb:Math.sqrt(Number(2n*boundary)/Number(count))};
  }
  const positions=[];
  for(let n=1;n<=17;n++)for(let x=n-17;x<=17-n;x+=2)positions.push({n,x});
  const write=1+positions.findIndex(p=>p.n===9&&p.x===8);
  function collision(mode){
    const j=31763n;
    const [p,q]=mode==='tuned'?[1092570607n,1143245659n]:[6505915187200n,6807669190977n];
    const [a,b]=mode==='pass'?[j,0n]:mode==='take'?[0n,0n]:[49815n,17941n];
    const P=x=>x*(524288n-x);
    const numerator=q*(P(a)-P(b)-P(j))+p*j*(a+b-j);
    return {a,b,numerator,gap:Number(numerator)/Number(147n*q*262144n**2n)};
  }
  return {stats,choose,positions,write,collision};
})();
if(typeof module!=='undefined')module.exports=cutLab;
