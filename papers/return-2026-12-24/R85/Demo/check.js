const {predictions,clock}=require('./model.js');
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const near=(x,y)=>assert.ok(Math.abs(x-y)<1e-11);
for(const [k,v] of [[1,4/13],[2.5,.1]])for(const key of ['target','moving','pole'])near(predictions(k)[key],v);
near(predictions(2.5).bare,16/241);near(predictions(Math.sqrt(25/11)).pole,0);
near(predictions(Math.sqrt(2.5)).pole,1);
for(let j=0;j<=5000;j++){const p=predictions(j/2000);assert.ok(Math.abs(p.moving-p.target)<.001047)}
console.log("PASS calibration, zero, pole and two-channel sample checks");
const src=fs.readFileSync('index.html','utf8');
const rec=fs.readFileSync('../Flight/results.txt','utf8').match(/Bare spin, scaled shift, witness (\S+) (\S+) (\S+)/);
const out=Object.fromEntries([...src.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],{style:{},setAttribute(k,v){this[k]=v}}]));
for(const [,id,v] of src.matchAll(/<input[^>]+id="(\w+)"[^>]+value="([^"]+)"/g))out[id].value=v;
const sels={};
for(const tag of ['k','m'])sels['[data-'+tag+']']=[...src.matchAll(new RegExp('data-'+tag+'="([^"]+)"','g'))].map(m=>({dataset:{[tag]:m[1]},setAttribute(k,v){this[k]=v}}));
const document={getElementById:k=>out[k],querySelectorAll:k=>sels[k]};
vm.runInNewContext(src.split('<script>')[1].split('</script>')[0],{document,predictions,clock});
assert.equal(out.corr.value,(+rec[1]).toFixed(5));assert.equal(out.tau.value,(+rec[2]).toFixed(5));assert.equal(out.score.value,(+rec[3]).toFixed(5));
assert.equal(out.rival.value,'100.000%');
for(const b of sels['[data-m]']){b.onclick();assert.ok(!out.rv.d.includes('NaN'));for(const j of sels['[data-k]'])j.onclick()}
assert.equal(out.rival.value,'10.000%');
out.lag.value=.6;out.lag.oninput();assert.ok(+out.score.value<0);out.reset.onclick();assert.ok(+out.score.value>.39);
console.log("PASS control events against fixture elements and Flight packet values");
