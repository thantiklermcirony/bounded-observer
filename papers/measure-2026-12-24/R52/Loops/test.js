// Run node test.js offline. Only Node builtins.
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8');
const page=read('index.html');
assert.doesNotMatch(page,/<(?:script|img|link)\b[^>]*(?:src|href)=|url\(|@import|fetch\(/i);
const ui={};
function parse(s){
 for(const [,id] of s.matchAll(/\bid="([^"]+)"/g)){
  assert.ok(!ui[id],id);
  ui[id]={events:{},attrs:{},setAttribute(k,v){this.attrs[k]=v;},
   addEventListener(k,f){this.events[k]=f;},
   set innerHTML(h){this.html=h;parse(h);},get innerHTML(){return this.html;}};
 }
}
parse(page.split('<script>')[0]);
const context=vm.createContext({document:{getElementById:id=>ui[id]}});
vm.runInContext(page.match(/<script>([\s\S]+)<\/script>/)[1],context,{timeout:2000});
const source=read('results.txt');
const single=(law,kind)=>Number(source.match(new RegExp(law+' '+kind+' (\\S+)'))[1]);
const mean=single('mean','ordinary');
const data=[...read('many.txt').matchAll(/(\d+) squares, probability (\S+)/g)];
assert.equal(data.length,11);
assert.ok(Math.abs(single('branch','ordinary')-Number(data[0][2]))<5e-11);
for(const law of ['branch','mean'])assert.ok(single(law,'reversed')>=0&&single(law,'reversed')<1e-26);
const click=id=>ui[id].events.click();
const pct=id=>Number(ui[id].innerHTML.replace('×10<sup>−11</sup>','e-11').replace('%',''))/100;
for(const [i,[,n,s]] of data.entries()){
 const p=Number(s);
 assert.equal(Number(n),2**i);
 click('ordinary');click('c'+i);
 assert.equal(ui.copies.value,String(i));
 assert.equal(ui['c'+i].attrs['aria-pressed'],'true');
 assert.equal(context.pair(i,false)[0],p);
 assert.equal(context.pair(i,false)[1],mean);
 assert.ok(Math.abs(pct('p1')/p-1)<0.00006);
 assert.ok(Math.abs(pct('p2')/mean-1)<0.0001);
 for(const q of [p,mean]){
  assert.ok(context.pos(q)>0&&context.pos(q)<100);
  assert.ok(Math.abs(10**((context.pos(q)/100-1)*18)/q-1)<1e-12);
 }
 click('reversed');
 assert.equal(pct('p1'),0);assert.equal(pct('p2'),0);
 assert.equal(ui.mark.textContent,'−1');
 assert.equal(ui['c'+i].innerHTML.match(/bottom:0%/g).length,2);
}
ui.copies.value='0';ui.copies.events.change();click('ordinary');
assert.equal(ui.focus.textContent,'1 square');
assert.equal(ui.mark.textContent,'+1');
assert.ok(read("index.html").includes("&gt; 96.5%") && read("index.html").includes("&lt; 0.0003%"));
assert.ok(Number(read("correlate.txt").match(/mixture hit ([\d.]+)/)[1])>.965);
console.log('PASS. Checked 11 copy counts, both loops and both laws against many.txt and results.txt, chart coordinates, labels and controls.');
