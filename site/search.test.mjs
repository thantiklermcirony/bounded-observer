import {readFileSync} from 'node:fs';
import test from 'node:test';
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
const {matchRecords}=createRequire(import.meta.url)('./search.js');
function load(page){
  const html=readFileSync(new URL(page+'.html',import.meta.url),'utf8');
  const {items}=JSON.parse(html.match(/<script type="application\/json" id="records">([\s\S]*?)<\/script>/)[1]);
  return items.map(r=>({...r,_search:Object.values(r).join(' ').toLowerCase()}));
}
const declarations=load('proofs'),claims=load('claims');
test('Only the public proof directory appears in results',()=>{
  const idx=JSON.parse(readFileSync(new URL('../proofs/index.json',import.meta.url),'utf8'));
  assert.deepEqual(declarations.map(x=>x.name),idx.theorems.filter(t=>!t.private).map(t=>t.name));
});
test('Claim filters and case folding',()=>{
  for(const kind of ['P','D','H','F'])assert.equal(matchRecords(claims,'',kind,'mark').length,claims.filter(x=>x.mark===kind).length);
  assert.equal(matchRecords(claims,' INSIDE-GRAVITY ','','mark').length,1);
  assert.equal(matchRecords(declarations,'gravity_in_a_lawful_web','from-inside','library').length,1);
  assert.equal(matchRecords(declarations,'gravity_in_a_lawful_web','echo','library').length,0);
  assert.ok(matchRecords(declarations,'linkecho','echo','library').length>0);
});
test('Every named proof link resolves and carries a reciprocal citation',()=>{
  for(const claim of claims)for(const name of claim.lean||[]){
    const records=matchRecords(declarations,name,'','library');
    assert.ok(records.some(r=>r.name===name&&r.claims.includes(claim.id)),claim.id+' '+name);
  }
});
