let Q=[],meta,cur=0,sel=null,ans={},mk={},seen={},T=[],end,last,done=false;
const $=id=>document.getElementById(id),names={science:'General Science',math:'Mathematics',reasoning:'Reasoning',ga:'GA & Current Affairs'};
const esc=s=>String(s).replace(/</g,'&lt;');
const state=i=>mk[i]?(ans[i]!=null?'am':'m'):ans[i]!=null?'a':seen[i]?'na':'nv';
function tick(){const now=Date.now();T[cur]+=(now-last)/1000;last=now;
 const s=Math.max(0,Math.round((end-now)/1000));$('time').textContent=String(s/60|0).padStart(2,'0')+':'+String(s%60).padStart(2,'0');if(!s)submit()}
function show(i){tick();cur=i;seen[i]=1;sel=ans[i]??null;draw()}
function draw(){const q=Q[cur],t=q[$('lang').value];
 $('q').innerHTML=`<h3>Question ${cur+1}</h3><p>${esc(t.q)}</p>`+t.options.map((o,j)=>`<label><input type=radio name=o value=${j} ${sel===j?'checked':''}> ${'ABCD'[j]}. ${esc(o)}</label>`).join('');
 document.querySelectorAll('[name=o]').forEach(e=>e.onchange=()=>sel=+e.value);
 $('tabs').innerHTML=Object.keys(names).filter(k=>Q.some(x=>x.section==k)).map(k=>`<button data-k=${k} class="${k==q.section?'on':''}">${names[k]}</button>`).join('');
 [...$('tabs').children].forEach(b=>b.onclick=()=>show(Q.findIndex(x=>x.section==b.dataset.k)));
 const n={a:0,na:0,nv:0,m:0,am:0};Q.forEach((_,i)=>n[state(i)]++);
 $('legend').innerHTML=Object.entries({a:'Answered',na:'Not Answered',nv:'Not Visited',m:'Marked',am:'Answered & Marked'}).map(([k,v])=>`<div><i class="b ${k}">${n[k]}</i> ${v}</div>`).join('');
 $('pal').innerHTML=Q.map((x,i)=>x.section==q.section?`<button class="b ${state(i)}" data-i=${i}>${i+1}</button>`:'').join('');
 [...$('pal').children].forEach(b=>b.onclick=()=>show(+b.dataset.i))}
const next=()=>show((cur+1)%Q.length);
$('save').onclick=()=>{if(sel!=null)ans[cur]=sel;delete mk[cur];next()};
$('mark').onclick=()=>{if(sel!=null)ans[cur]=sel;mk[cur]=1;next()};
$('clear').onclick=()=>{sel=null;delete ans[cur];delete mk[cur];draw()};
let armed=0;$('sub').onclick=()=>{if(armed)return submit();armed=1;$('sub').textContent='Click again to confirm';setTimeout(()=>{armed=0;$('sub').textContent='Submit Test'},3000)};
async function submit(){if(done)return;done=true;
 try{const res=await fetch('/api/submit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(meta)});if(!res.ok)throw 0;
 sessionStorage.res=JSON.stringify({q:await res.json(),ans,t:T});location='/scorecard'}catch(e){done=false;$('sub').textContent='Failed: tap to retry';armed=1}}
$('lang').value=localStorage.l||'en';$('lang').onchange=()=>{localStorage.l=$('lang').value;draw()};$('who').textContent=localStorage.n||'Candidate';
fetch('/api/test'+location.search).then(r=>r.json()).then(d=>{meta={seed:d.seed,topics:d.topics};Q=d.questions;T=Q.map(()=>0);
 last=Date.now();end=last+Math.round(Q.length*54)*1000;show(0);setInterval(tick,1000)});
