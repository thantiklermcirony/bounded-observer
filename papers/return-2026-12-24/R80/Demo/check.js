'use strict';
const assert=require('node:assert/strict'),{count,pair}=require('./model.js');
const close=(a,b)=>assert(Math.abs(a-b)<1e-12);
const weight=x=>x.toString(2).replace(/0/g,'').length;
let tests=0;
for(let L=1;L<=10;L++)for(let R=1;R<=10;R++){
  let actual;
  if(L+R<=8){
    actual=Array(9).fill(0);
    for(let i=0;i<2**(L+R);i++)for(let j=0;j<2**(L+R);j++)
      if(weight(i)===weight(j)) actual[Math.abs(weight(i>>R)-weight(j>>R))]++;
  }
  for(let k=0;k<=5;k++){
    const {visible,total,terms,required}=count(L,R,k);
    assert.equal(terms.reduce((a,b)=>a+b.size,0),total);
    assert.equal(k>=required,visible===total);
    assert.equal(visible,count(R,L,k).visible);
    if(actual) assert.equal(visible,actual.slice(0,2*k+1).reduce((a,b)=>a+b,0));
    tests++;
  }
}
assert.equal(count(2,1,0).visible,12);assert.equal(count(2,1,1).visible,20);
console.log(tests+' cut settings passed. Independent basis enumeration through eight modes. Three pairs give 12 then 20.');
for(let i=-100;i<=100;i++)for(let j=-100;j<=100;j++){
  const u=i/100,v=j/100,{nearest:[x,y],tv,joint}=pair(u,v);
  close(tv,Math.max(Math.abs(u-x),Math.abs(v-y))/2);
  assert(x*x+y*y<=1+1e-12);assert(tv>=0);
  if(tv>0){
    close(x*x+y*y,1);
    close(Math.abs(u-x),Math.abs(v-y));
    close(1+2*tv*(Math.abs(x)+Math.abs(y)),x*u+y*v);
  }
  joint.forEach(([a,b],k)=>{close(a+b,1/8);close(8*(a-b),k?v:u);});
}
close(pair(1,1).tv,(1-Math.SQRT1_2)/2);
console.log('40401 target settings passed. Joint laws and supporting planes checked. Corner TV '+pair(1,1).tv.toFixed(10)+'.');
assert.throws(()=>pair(0,2));assert.throws(()=>count(1,2,-1));
const fs=require('node:fs'),read=f=>fs.readFileSync(require('node:path').join(__dirname,f),'utf8');
const html=read('index.html'),ids=Array.from(html.matchAll(/ id="([^"]+)"/g),m=>m[1]);
assert.equal(ids.length,new Set(ids).size);
for(const [,id] of read('app.js').matchAll(/(?:el|set)\('([^']+)'/g))assert(ids.includes(id));
assert(!/https?:\/\//.test(html));
console.log('Page references and control identifiers passed.');
