// Run the page logic with an in-memory DOM substitute. No browser or network.
import {readFileSync} from "node:fs";
import {runInNewContext} from "node:vm";
import assert from "node:assert/strict";
const src=readFileSync(new URL("two-views.html",import.meta.url),"utf8");
const js=src.match(/<script>([\s\S]*?)<\/script>/)[1];
const elements=[];
function createElement(){
  const node={children:[],attrs:{},classList:new Set(),append(v){this.children.push(v)},
    setAttribute(k,v){this.attrs[k]=String(v)}};
  node.classList.toggle=function(name,b){if(b)this.add(name);else this.delete(name)};
  elements.push(node);return node;
}
const ids=new Map();
for(const [,id] of src.matchAll(/\sid="([^"]+)"/g)){
  assert(!ids.has(id));
  const v=createElement();v.id=id;if(["o","c"].includes(id))v.className="block";ids.set(id,v);
}
const el=k=>ids.get(k);
const document={createElement,getElementById:el,querySelectorAll(q){assert.equal(q,".block");return elements.filter(v=>v.className==="block")}};
runInNewContext(js,{document},{timeout:2000});
const chips=el("chips").children;
assert.equal(chips.length,7);
for(const id of ["hl","hr"])assert.equal(el(id).children.length,9);
function counts(l,r){
  assert(el("sayL").innerHTML.includes(l+" labels"));
  assert(el("sayR").innerHTML.includes(r===null?"Outside scope":r+" labels"));
  assert.equal(document.querySelectorAll(".block").filter(v=>!v.classList.has("off")).length,l+(r===null?0:r>10?r-6:r));
}
for(const [i,[l,r]] of [[5,4],[5,4],[5,4],[3,3],[4,6],[4,null],[8,null]].entries()){
  counts(12,10);chips[i].onclick();counts(l,r);
  assert.equal(chips.filter(b=>b.attrs["aria-pressed"]==="true").length,1);
  el("open").onclick();assert.equal(el("nR").textContent,"16");
  counts(l,i===4?12:r);
  chips[i].onclick();counts(12,16);
  el("open").onclick();assert.equal(el("nR").textContent,"10");
}
console.log("All seven selections, deselections, labels and the 10/16 expansion passed.");
