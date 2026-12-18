'use strict';
/* All data is embedded at build time. Search works without a network or analytics. */
function matchRecords(items,q,kind,field){
  const parts=q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const subset=items.filter(r=>(!kind||r[field]===kind)&&parts.every(s=>r._search.includes(s)));
  const needle=q.trim().toLowerCase();
  const exact=subset.filter(r=>[r.id,r.name,r.short].some(v=>v&&v.toLowerCase()===needle));
  return exact.length ? exact : subset;
}
function mount(){
 const $=id=>document.getElementById(id),root=$('results'),meta=JSON.parse($('records').textContent);
 const q=$('q'),pick=$('kind'),isProof=meta.type==='proofs',limit=15;
 const el=(tag,text='',cls='')=>{const node=document.createElement(tag);node.textContent=text;node.className=cls;return node};
 const link=(to,label)=>{const a=el('a',label);a.href=to;return a};
 const query=(to,s)=>to+'.html?q='+encodeURIComponent(s);
 for(const r of meta.items)r._search=Object.values(r).join(' ').toLowerCase();
 const start=new URLSearchParams(location.search);
 q.value=start.get('q')||'';
 if(Array.from(pick.options).some(o=>o.value===start.get('kind')))pick.value=start.get('kind');
 let page=0;
 function render(update=true){
   const items=matchRecords(meta.items,q.value,pick.value,isProof?'library':'mark');
   const total=items.length;
   page=Math.max(0,Math.min(page,Math.ceil(total/limit)-1));
   const i=page*limit;
   root.replaceChildren();
   $('summary').textContent=total?(i+1)+'–'+Math.min(i+limit,total)+' of '+total.toLocaleString('en')+(isProof?(total===1?' declaration':' declarations'):(total===1?' claim':' claims')):'No matches. Clear the filters or try fewer words.';
   for(const r of items.slice(i,i+limit)){
     const box=el('article'),title=el('h3'),related=el('div','','browse');
     function line(label,value){if(value){const p=el('p');p.append(el('strong',label+' '));
        const text=String(value);let offset=0;
        for(const m of text.matchAll(/\[([^\]]+)\]\((https:\/\/[^()\s]+)\)/g)){
          p.append(document.createTextNode(text.slice(offset,m.index)),link(m[2],m[1]));offset=m.index+m[0].length;
        }
        p.append(document.createTextNode(text.slice(offset)));box.append(p)}}
     if(isProof){
       box.append(el('div',meta.labels[r.library]+'  /  '+r.kind+(r.private?'  /  private helper':''),'tag'));
       const code=el('code');code.append(link(r.url,r.name));title.append(code);box.append(title);
       box.append(el('p',r.path+'  ·  line '+r.line,'quiet'));
       if(r.summary)box.append(el('p',r.summary));
       for(const id of r.claims)related.append(link(query('claims',id),id));
     }else{
       box.append(el('div',meta.labels[r.mark]+'  /  '+r.id,'tag '+r.mark));
       title.textContent=r.title;box.append(title);
       if(r.statement)box.append(el('p',r.statement));
       line('Proof scope.',({'machine':'Machine-checked statement','machine-part':'Partly machine-checked','paper':'Paper argument'})[r.proof]);
       for(const [k,name] of Object.entries({gap:'Limit.',awaits:'Awaiting.',test:'Test.',lose:'Loss condition.',state:'Status.',result:'Result.',date:'Recorded.',paper:'Reference.',source:'Source.',receipt:'Record.'}))line(name,r[k]);
       for(const name of r.lean||[])related.append(link(query('proofs',name),name));
     }
     if(related.childNodes.length)box.append(related);
     root.append(box);
   }
   $('prev').disabled=!page;$('next').disabled=i+limit>=total;$('pager').hidden=total<=limit;
   if(update&&location.protocol.startsWith('http')){
     const u=new URL(location.href);
     for (const [k,v] of [['q',q.value],['kind',pick.value]]){if(v)u.searchParams.set(k,v);else u.searchParams.delete(k)}
     history.replaceState(null,'',u);
   }
 }
 function refresh(){page=0;render()}
 q.addEventListener('input',refresh);pick.addEventListener('change',refresh);
 $('reset').onclick=()=>{q.value='';pick.value='';refresh();q.focus()};
 for(const [key,n] of [['prev',-1],['next',1]])$(key).onclick=()=>{page+=n;render();$('summary').focus();$('summary').scrollIntoView({block:'start'})};
 render(false);
}
if(typeof document!=='undefined')mount();
if(typeof module!=='undefined')module.exports={matchRecords};
