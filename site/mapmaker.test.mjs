import { test } from 'node:test';
import assert from 'node:assert/strict';
import planMap from './mapmaker.js';

test('Matches the two horizon examples in SelfMap.txt', () => {
  assert.deepEqual(planMap(15, 20), {best:87.5, skip:73.5, choices:[5]});
  assert.deepEqual(planMap(15, 6), {best:7.35, skip:7.35, choices:[6]});
});

test('Each menu combination agrees with the closed formula, including ties', () => {
  for (const t of [6,10,20,40]) for (const p of [0,5,10,15,25,50]) {
    const W = n => n*(n+1)/2;
    const skip = (50-p)*W(t);
    const scores = [[t,skip]];
    for (let k=0; k<=t-2; k++) {
      scores.push([k,(50-p)*(W(k)+k)+50*(W(t-2)-W(k-1))]);
    }
    const best = Math.max(...scores.map(pair=>pair[1]));
    assert.deepEqual(planMap(p,t), {best:best/100,skip:skip/100,
      choices:scores.filter(pair=>pair[1]===best).map(pair=>pair[0])});
  }
});
