import test from 'node:test';
import assert from 'node:assert/strict';
import models from './ida.js';
const {decide,scenes}=models;
test('same band clue, opposing contextual decisions',()=>{
  assert.equal(scenes[0].band,scenes[1].band);
  assert.equal(scenes[0].weak,scenes[1].weak);
  assert.equal(decide(scenes[0],1,true,true).ask,true);
  assert.equal(decide(scenes[1],1,true,true).ask,false);
});
test('fallback, user veto and cost of interruption',()=>{
  assert.equal(decide(scenes[3],7,true,true).ask,true);
  assert.equal(decide(scenes[3],8,true,true).ask,false);
  assert.equal(decide(scenes[4],0,true,true).ask,false);
  for (const row of scenes)for(let n=0;n<=23;n++){
    for(const b of [true,false]){
      assert(!decide(row,n,b,false).ask);
      if(row.band===null)assert.deepEqual(decide(row,n,true,true),decide(row,n,false,true));
      if(!decide(row,n,b,true).ask)assert(!decide(row,n+1,b,true).ask);
    }
  }
});
test('direct sums over a balanced population give the same decision as the screen',()=>{
  for(const phone of [true,false])for(const band of [true,false,null])for(const weak of [true,false]){
    const m=decide({phone,band,weak},0,true,true);
    const mass=[true,false].map(good=>(phone===good?68:32)*(band===null?100:(band===good?(weak?65:90):(weak?35:10))));
    const e=4*(mass[0]-mass[1])/(mass[0]+mass[1]);
    assert(Math.abs(m.gain-e)<1e-12);
    assert.equal(m.ask,e>.65);
  }
});
test('a strong clue can change a decision even when reminders are costly',()=>{
  assert.equal(decide(scenes[2],8,true,true).ask,true);
  assert.equal(decide(scenes[2],8,false,true).ask,false);
});
test('both numerical bounds attained across all 79 caps',()=>{
  for(let cap=0;cap<=78;cap++){
    const b=models.bounds(cap);
    const reachable=(f,m)=>{
      const outcomes=new Set();
      for(let lost=0;lost<=cap&&lost<=f;lost++)
        for(let recovered=0;recovered<=m;recovered++)outcomes.add(f-lost+recovered);
      return [...outcomes];
    };
    const a=reachable(78,4),r=reachable(64,6);
    const deltas=a.flatMap(x=>r.map(y=>x-y));
    assert.equal(Math.min(...deltas),b.min);
    assert.equal(Math.max(...deltas),b.max);
    assert.deepEqual([Math.min(...a),Math.max(...a),Math.min(...r),Math.max(...r)],
                     [b.lowA,b.highA,b.lowB,b.highB]);
  }
});
