const compute=require('./model'), table=require('./curves'), test=require('node:assert/strict');
let n=0;
for(let j=0;j<=40;j++)for(let i=0;i<33;i++)for(let mode=0;mode<3;mode++)for(const split of [true,false]){
 const a=compute(table,j,i,mode,split), f=j/100;
 const eq=(x,y)=>test(Math.abs(x-y)<2e-9);
 eq(a.p,Math.cos((i-16)/360)**648);
 test(a.r>0&&a.r<=1&&Math.abs(a.v)<=a.r+1e-9&&Math.abs(a.x)<=a.r+1e-9);
 if(split){eq(a.x,0);test(a.delta<1e-9);}
 else{
   eq(a.x+a.v,a.p);
   eq(a.w,mode<2?(100-5*j)/(100+3*j):1-8*f*(1-f));
   if(mode===2)eq(a.r,a.p);else eq(a.w,a.expected);
 }
 n++;
}
let a=compute(table,20,16,0);
test(a.delta>.08&&Math.abs(a.x-a.v)<1e-10);
test(Math.abs(a.r-.91344480464237)<1e-9);
console.log(n,'offline settings checked. The 20% crossing, two-axis witness, reference and rival rules passed.');
