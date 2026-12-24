'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const read=f=>fs.readFileSync(path.resolve(__dirname,f),'utf8');
const M=require('./model.js');
const w=JSON.parse(read('../Depth/witness.json'));
const limits=read('../Depth/results.txt').trim().split(/\r?\n/).slice(2,10).map(line=>line.trim().split(/\s+/).map(Number));
function close(a,b,tol=3e-13){assert(Math.abs(a-b)<tol,[a,b]);}
for(let d=1;d<=8;++d){
  const r=w[d-1],total=r.weights.reduce((a,b)=>a+b,0);
  const [depth,L,U]=limits[d-1];
  assert.equal(depth,d);
  for(const [j,v] of r.weights.entries())close(v/total,M.weights[d-1][j],1e-15);
  const q=M.rows[d-1].Q;
  assert.equal(q.length,d);
  for(const [i,v] of q.entries())for(const [j,u] of q.entries())close(M.dot(v,u),+(i===j));
  const min=M.floor[d-1];
  assert(min>=L&&min<=U);
  assert.equal(M.q*min>=.3,d<=2);
  for(const j of r.queries){
    const phase=2*Math.asin(Math.sqrt(j/1e18));
    close(M.at(d,phase),min,4e-12);
  }
  for(let k=0;k<=1800;++k){
    const t=Math.PI*k/900,p=M.at(d,t);
    assert(Number.isFinite(p)&&0<=p&&p<=1);
    if(k>=300&&k<=1500)assert(p+2e-13>=min);
    close(p,M.at(d,2*Math.PI-t));
    if(d===1)close(p,M.single(t));
    if(d===8)close(p,M.eight(t));
  }
  close(M.at(d,0),0);
  close(M.at(d,Math.PI/3),min);
}
console.log('All 8 rows match the spectral witness and rational brackets. Each listed contact attains the stated floor.');
console.log('14408 phase samples passed. Symmetry, the one-step and eight-step laws, and the score comparison passed.');
for(let n=1;n<=12;++n){
  close(M.U(n),(3**n-1)/(3**n+1));
  close(M.U(n)**2,M.single(Math.PI/3,n));
}
close(M.U(8)**2,(3280/3281)**2);
close(M.floor[7],1/65536);
console.log('Bounded recurrence and Chebyshev formula agree through twelve energy gaps.');
const html=read('index.html'),ids=Array.from(html.matchAll(/ id="([^"]+)"/g),m=>m[1]);
assert.equal(ids.length,new Set(ids).size);
for(const [,id] of read('app.js').matchAll(/el\('([^']+)'\)/g))assert(ids.includes(id));
assert(!/https?:\/\//.test(html));
console.log('Offline page and control identifiers passed. The independent depth certificate covers times between samples.');
