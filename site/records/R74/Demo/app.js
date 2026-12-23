"use strict";
const by=id=>document.getElementById(id), mint="#79e2c2", amber="#f6bc75", dim="#a9bcc3";
function press(key,value){
  for(const b of document.querySelectorAll('[data-'+key+']'))b.setAttribute('aria-pressed',String(b.dataset[key]===String(value)));
}
function label(x,y,t,c=dim,a="middle"){return '<text x="'+x+'" y="'+y+'" fill="'+c+'" text-anchor="'+a+'" font-size="14">'+t+'</text>'}
function line(x,y,u,v,c,w){return '<line x1="'+x+'" y1="'+y+'" x2="'+u+'" y2="'+v+'" stroke="'+c+'" stroke-width="'+w+'"/>'}
function draw(){
 const k=+by("step").value, X=x=>240+x*13, Y=n=>235-12*n;
 let net="",dots="",carrier=0;
 cutLab.positions.forEach(({n,x},i)=>{
  const on=i<k, mark=x===17-n&&n>=9;
  if(mark&&on)carrier++;
  if(n>1)for(const d of [-1,1]){
    const hot=on&&mark&&d===1&&n>9;
    net+=line(X(x),Y(n),X(x+d),Y(n-1),hot?amber:on?"#477c78":"#30505d",hot?3:1.2);
  }
  dots+='<circle cx="'+X(x)+'" cy="'+Y(n)+'" r="'+(mark?4.6:3.1)+'" fill="'+(on?(mark?amber:mint):"#56717e")+'"/>';
 });
 by("cone").innerHTML=net+dots+label(240,17,"Report",k===153?amber:dim)+label(359,Y(9)+4,"Write",k>=cutLab.write?amber:dim,"start")+label(240,249,"Wave arrives from the starting row");
 by("count").textContent=k+" / 153";
 by("signal").textContent=k<cutLab.write?"Both incoming paths must be ready before the first station can write.":k===153?"The second observer now has both the late angle and the two changes of scale. The report is available at tick 18.":"The clock has paid for the record. It has traveled "+(carrier-1)+" of 8 edges toward the reader.";
 press('step',k);
}
function sci(x){return x.toExponential(2).replace("e-","e−")}
function bars(){
 const m=+by("m").value,t=cutLab.stats(m),a=15,b=450/(m+1),h=125;
 let s="",z=Number(t.counts[Math.floor(m/2)]);
 t.counts.forEach((v,i)=>{
    const y=h*Number(v)/z;
    s+='<rect x="'+(a+b*i)+'" y="'+(147-y)+'" width="'+(b-1)+'" height="'+y+'" fill="'+(i<18?amber:mint)+'"/>';
 });
 const x=a+18*b-0.5;
 s+=line(x,18,x,147,"white",1)+label(x,14,"18",mint)+line(a,148,465,148,dim,1)+label(a,167,"0")+label(240,167,"Up steps in the first half")+label(465,167,m);
 by("hist").innerHTML=s;by("length").textContent=m;
 by("prob").textContent=t.miss<1e-5?"1 − "+sci(t.miss):t.ready<1e-5?sci(t.ready):(100*t.ready).toFixed(4)+"%";
 by("cap").textContent=t.cap+" qubits";
 by("cost").textContent=(m*m-153).toLocaleString('en-US')+" idle steps. Projecting onto ready cuts leaves a source error of "+(t.disturb<.001?sci(t.disturb):t.disturb.toFixed(4))+" in units of the central exchange rate.";
 press("m",m);
}
function collide(mode){
 const z=cutLab.collision(mode),ok=z.numerator===0n;
 by("balance").textContent="31,763 → "+Number(z.a).toLocaleString("en-US")+" and "+Number(z.b).toLocaleString("en-US");
 by("verdict").textContent=(ok?"Both paths agree exactly. ":"Path mismatch of "+sci(Math.abs(z.gap))+". ")+
 ({pass:"The full charge continues unchanged.",take:"Absorbing this record would need an extra source or a change of rules.",scatter:"This tiny difference would evade the stated detector. Exact equality still fails.",tuned:"Reducing the transfer factor by 4.54 billionths allows the same split with extra clock charge."})[mode];
 by("verdict").style.borderColor=ok?mint:amber;press("mode",mode);
}
for(const b of document.querySelectorAll("button"))b.onclick=()=>{
 const {mode,m,step}=b.dataset;
 if(mode)collide(mode);
 if(m){by("m").value=m;bars()}
 if(step){by("step").value=step;draw()}
};
by("step").oninput=draw;by("m").oninput=bars;draw();bars();collide("pass");
