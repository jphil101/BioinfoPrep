{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=t=>String(t??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LANG={de:['German','Deutsch'],ta:['Tamil','தமிழ்'],te:['Telugu','తెలుగు'],kn:['Kannada','ಕನ್ನಡ']},HN={en:'English',hi:'Hindi',ml:'Malayalam'};
const ICON='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3l12 7-12 7z"/></svg>';
const TABS=[['words','Words'],['listen','Listen'],['sounds','Sounds'],['check','Check a video'],['family','Family'],['endings','Endings'],['library','Library'],['ear-test','Ear test']];
const main=$('#main'),STAT=['New','Learning','Known'];
let lang='de',D={},FORM={},LIB=null,END=null,PAIRS=null,view='words',ui={};
// ---------- saved state: this browser at once, and the artifact's private store when it is there
const KEY='four-lab-1';let st={k:{de:{},ta:{},te:{},kn:{}},log:[],lang:'de',snd:{}};
try{const o=JSON.parse(localStorage.getItem(KEY)||'null');if(o)st={...st,...o,k:{...st.k,...o.k}}}catch{}
let db=null,timer={};
const local=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch{}};
function save(part){local();if(!db)return;clearTimeout(timer[part]);timer[part]=setTimeout(async()=>{try{await db.doc('state/'+part).set(part==='log'?{log:st.log}:{k:st.k[part]})}catch{}},900)}
async function connect(){try{const d=window.claude?.use&&await window.claude.use('db');if(!d)return;
  for(const p of ['de','ta','te','kn','log']){const s=await d.doc('state/'+p).get();
    if(s.exists){const v=s.data();if(p==='log'){const seen=new Set(v.log.map(x=>x.id));st.log=[...v.log,...st.log.filter(x=>!seen.has(x.id))].sort((a,b)=>a.id-b.id)}else for(const[w,x]of Object.entries(v.k||{}))st.k[p][w]=Math.max(x,st.k[p][w]||0)}}
  db=d;local();head();if(view==='ear-test')show()}catch{}}
// ---------- data
const J=async u=>{const r=await fetch(u);if(!r.ok)throw Error(u);return r.json()};
async function load(l){if(D[l])return D[l];const d=await J(`data/${l}.json`);d.words.forEach((w,i)=>{w.i=i;w.id=w.id||w.w+'|'+w.p});d.idx=await J(`audio/${l}/index.json`);
  if(l==='de')FORM.de=new Map(Object.entries(await J('data/de_forms.json')));else{const m=new Map();for(const w of d.words)for(const s of w.st||[])if(!m.has(s))m.set(s,w.i);FORM[l]=m}
  return D[l]=d}
const known=w=>st.k[lang][w.id]||0;
function setSt(w,s){if(s)st.k[lang][w.id]=s;else delete st.k[lang][w.id];save(lang);head()}
function find(t){const l=lang,m=FORM[l];if(l==='de'){return m.get(t)??m.get(t.toLowerCase())??m.get(t[0].toUpperCase()+t.slice(1).toLowerCase())??-1}
  if(m.has(t))return m.get(t);for(let n=Math.min(t.length-1,24);n>1;n--){const s=t.slice(0,n);if(m.has(s)&&t.length-n<=10&&(n>2||t.length-n<=3))return m.get(s)}return -1}
const RX={de:/[A-Za-zÄÖÜäöüßéè]+/g,ta:/[\u0B80-\u0BFF]+/g,te:/[\u0C00-\u0C7F]+/g,kn:/[\u0C80-\u0CFF]+/g};
// ---------- audio: clips sit back to back in larger files and are cut out on demand
const packs={},urls={},au=new Audio();let playing=0;
async function clip(n){const k=lang+n;if(urls[k])return urls[k];const e=D[lang].idx.clips[n];if(!e)throw 0;const f=`audio/${lang}/${D[lang].idx.packs[e[0]]}`;
  packs[f]??=fetch(f).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()});packs[f].catch(()=>delete packs[f]);
  return urls[k]=URL.createObjectURL(new Blob([(await packs[f]).slice(e[1],e[1]+e[2])],{type:'audio/mpeg'}))}
async function play(n,rate=1){const me=++playing;try{const u=await clip(n);if(me!==playing)return;au.src=u;au.preservesPitch=true;au.playbackRate=rate;await au.play();await new Promise(r=>{au.onended=au.onpause=r})}catch{note('That clip did not load. Check your connection and try again.')}return me===playing}
let nt;function note(t){let e=$('#note');if(!e){e=document.createElement('p');e.id='note';e.setAttribute('role','status');e.style.cssText='position:fixed;left:16px;right:16px;bottom:16px;margin:0 auto;max-width:520px;background:var(--ink);color:var(--bg);padding:12px 16px;border-radius:12px;z-index:9';document.body.append(e)}e.textContent=t;e.hidden=false;clearTimeout(nt);nt=setTimeout(()=>e.hidden=true,3500)}
const pb=(n,c='')=>n?`<button class="play ${c}" data-play="${esc(n)}" aria-label="Play">${ICON}</button>`:'';
document.addEventListener('click',e=>{const b=e.target.closest('[data-play]');if(b)play(b.dataset.play,+(b.dataset.rate||ui.rate||1))});
// ---------- header
function head(){const d=D[lang];document.body.dataset.lang=lang;$('#native').textContent=LANG[lang][1];$('#native').lang=lang;
  $('#langs').innerHTML=Object.entries(LANG).map(([k,v])=>`<button data-l="${k}" aria-pressed="${k===lang}">${v[0]}</button>`).join('');
  $('#tabs').innerHTML=TABS.filter(t=>t[0]!=='sounds'||lang==='de').map(t=>`<a href="#${t[0]}" ${t[0]===view?'aria-current="page"':''}>${t[1]}</a>`).join('');
  if(!d)return;const c=[0,0,0];let cov=0;for(const w of d.words){const s=known(w);c[s]++;if(s===2)cov+=w.c||0}
  const n=d.words.length;$('#stat').innerHTML=`<b>${c[2].toLocaleString()} of ${n.toLocaleString()} words known</b><div class="bar"><i style="width:${c[2]/n*100}%"></i><i style="width:${c[1]/n*100}%"></i></div>${c[1]} more in learning.${d.cov?` These words make up about ${Math.round(cov*100)}% of everyday speech.`:''}`;
  $('#foot').innerHTML=esc(d.credit||'')}
$('#langs').onclick=async e=>{const b=e.target.closest('[data-l]');if(b)go(b.dataset.l)};
async function go(l){lang=st.lang=l;local();ui={rate:ui.rate};playing++;au.pause();if(view==='sounds'&&l!=='de')location.hash=view='words';head();if(!D[l])main.innerHTML='<p class="wait">Loading words…</p>';try{await load(l)}catch{main.innerHTML=`<h2>${LANG[l][0]} did not load</h2><p>Check your connection, then choose the language again.</p>`;return}if(lang===l){head();show()}}
addEventListener('hashchange',()=>{const h=location.hash.slice(1);view=TABS.some(t=>t[0]===h)?h:'words';playing++;au.pause();head();if(D[lang])show()});
const V={};async function show(){main.innerHTML='';await V[view]();}
// ---------- word card
const G={der:'m',die:'f',das:'n'},hw=w=>{const a=w.w.split(' ')[0];return lang==='de'&&w.p==='noun'&&G[a]?`<span class="${G[a]}">${esc(w.w)}</span>`:esc(w.w)};
const read=w=>[w.r,w.dv,w.ml].filter(Boolean).map(esc).join(' · ');
function sent(si,i){const s=D[lang].sents[si];let o='',c=0;for(const[a,b,k]of s.k){o+=esc(s.t.slice(c,a))+(k===i?`<b>${esc(s.t.slice(a,b))}</b>`:esc(s.t.slice(a,b)));c=b}
  return `<div class="ex">${pb(s.a)}<div><div class="s">${o+esc(s.t.slice(c))}</div>${s.r?`<div class="sub">${esc(s.r)}</div>`:''}${s.sp?`<div class="sub">Everyday speech: ${esc(s.sp)}</div>`:''}<div>${esc(s.en)}</div></div></div>`}
function card(w){const d=D[lang];return `<div class="card"><div class="row" style="flex-wrap:nowrap;margin:0">${pb(w.a)}<div class="w" lang="${lang}">${hw(w)}</div></div><div class="g">${esc(w.g)}</div><div class="sub">${esc(w.p)}, number ${w.i+1}${read(w)?' · '+read(w):''}</div>
 ${w.sp?`<div>Everyday speech: <b>${esc(w.sp)}</b> <span class="sub">${esc(w.spr)}</span></div>`:''}
 ${w.pl||w.v||w.fm?`<hr><table>${w.pl?`<tr><td>plural</td><td>${esc(w.pl)}</td></tr>`:''}${w.v?['now: er/sie','past: er/sie','spoken past'].map((l,j)=>`<tr><td>${l}</td><td>${esc(w.v[j])}</td></tr>`).join(''):''}${(w.fm||[]).map(f=>`<tr><td>${esc(f[0])}</td><td>${esc(f[1])}<br><span class="sub">${esc(f[2])}</span></td></tr>`).join('')}</table>${pb(w.fa)}`:''}
 ${w.s.length?'<hr>'+w.s.map(s=>sent(s,w.i)).join(''):''}
 ${(w.h||[]).length?'<hr>You already know: '+w.h.map(h=>`${HN[h[0]]} <b>${esc(h[1])}</b> <span class="sub">(${esc(h[2])})</span>`).join(', '):''}
 ${(w.si||[]).length?`<hr><table>${w.si.map(s=>`<tr><td>${esc(s[0])}</td><td>${esc(s[1])}</td></tr>`).join('')}</table>`:''}</div>`}
const stb=w=>`<button class="st" data-st="${w.i}" data-s="${known(w)}">${STAT[known(w)]}</button>`;
main.addEventListener('click',e=>{const b=e.target.closest('[data-st]');if(!b)return;const w=D[lang].words[+b.dataset.st],s=(known(w)+1)%3;setSt(w,s);$$(`[data-st="${w.i}"]`).forEach(x=>{x.dataset.s=s;x.textContent=STAT[s]})});
// ---------- words
V.words=()=>{const d=D[lang];ui.q??='';ui.f??='all';ui.t??='all';ui.pg??=0;ui.sel??=0;
  main.innerHTML=`<div class="split"><section><h2>The ${d.words.length.toLocaleString()} words, most useful first</h2>
  <div class="row"><input type="search" id="q" placeholder="Search a word or its meaning" aria-label="Search" value="${esc(ui.q)}"></div>
  <div class="row"><select id="f" aria-label="Show"><option value="all">All words</option><option value="0">New</option><option value="1">Learning</option><option value="2">Known</option></select>
  <select id="t" aria-label="Word type"><option value="all">Every type</option>${[...new Set(d.words.map(w=>w.p))].map(p=>`<option>${esc(p)}</option>`).join('')}</select>
  <button class="b" id="run">Play this page</button></div>
  <details class="row"><summary>Mark a whole range</summary><p></p><div class="row"><label>First <input type="number" id="upto" min="1" max="${d.words.length}" value="100" style="width:100px"></label><button class="b" id="markk">words are known</button><button class="b" id="markl">words are in learning</button></div></details>
  <ul class="list" id="ls"></ul><div class="row" style="margin-top:14px"><button class="b" id="pv">Earlier</button><span id="pn"></span><button class="b" id="nx">Next</button></div></section><aside id="cd"></aside></div>`;
  $('#f').value=ui.f;$('#t').value=ui.t;let L=[];
  const fold=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  const draw=()=>{const q=fold(ui.q.trim());L=d.words.filter(w=>(ui.f==='all'||known(w)===+ui.f)&&(ui.t==='all'||w.p===ui.t)&&(!q||fold([w.w,w.g,w.r,w.sp,w.spr,w.ml,w.dv].join(' ')).includes(q)));
    const m=Math.max(0,Math.ceil(L.length/50)-1);ui.pg=Math.min(ui.pg,m);const pg=L.slice(ui.pg*50,ui.pg*50+50);
    $('#ls').innerHTML=pg.map(w=>`<li ${w.i===ui.sel?'aria-current="true"':''}>${pb(w.a)}<button class="t" data-w="${w.i}"><b lang="${lang}">${hw(w)}</b>${w.r?` <span style="display:inline">${esc(w.r)}</span>`:''}<span>${esc(w.g)}</span></button>${stb(w)}</li>`).join('')||'<li class="none" style="display:block;padding:20px 0">No word matches. Try a shorter search or show all words.</li>';
    $('#pn').textContent=L.length?`${ui.pg*50+1}–${Math.min(L.length,ui.pg*50+50)} of ${L.length}`:'';$('#pv').disabled=!ui.pg;$('#nx').disabled=ui.pg>=m;return pg};
  const pick=i=>{ui.sel=i;$('#cd').innerHTML=card(d.words[i]);$$('#ls li').forEach(l=>l.toggleAttribute('aria-current',+$('.t',l)?.dataset.w===i))};
  let pg=draw();pick(ui.sel);
  $('#q').oninput=e=>{ui.q=e.target.value;ui.pg=0;pg=draw()};$('#f').onchange=e=>{ui.f=e.target.value;ui.pg=0;pg=draw()};$('#t').onchange=e=>{ui.t=e.target.value;ui.pg=0;pg=draw()};
  $('#pv').onclick=()=>{ui.pg--;pg=draw();$('h2').scrollIntoView()};$('#nx').onclick=()=>{ui.pg++;pg=draw();$('h2').scrollIntoView()};
  $('#ls').addEventListener('click',e=>{const b=e.target.closest('.t');if(b){pick(+b.dataset.w);play(d.words[+b.dataset.w].a);if(innerWidth<861)$('#cd').scrollIntoView({block:'start'})}});
  for(const[id,s]of[['#markk',2],['#markl',1]])$(id).onclick=()=>{const n=Math.min(d.words.length,Math.max(0,+$('#upto').value||0));for(const w of d.words.slice(0,n))if(s===2||!known(w))st.k[lang][w.id]=s;save(lang);head();pg=draw();note(`Marked the first ${n} words.`)};
  let on=0;$('#run').onclick=async e=>{if(on){on=0;playing++;au.pause();e.target.textContent='Play this page';return}on=1;e.target.textContent='Stop';for(const w of pg){if(!on||!$('#run'))break;pick(w.i);if(!await play(w.a))break;await new Promise(r=>setTimeout(r,1300));if(on&&$('#run'))if(!await play(w.a))break;await new Promise(r=>setTimeout(r,900))}on=0;if($('#run'))$('#run').textContent='Play this page'}};
// ---------- listen
V.listen=()=>{const d=D[lang];ui.mode??='hear';ui.mx??='any';ui.rate??=1;ui.seen??=new Set();
  main.innerHTML=`<h2>Listen first, read after</h2><div class="row"><div class="seg" id="md">${[['hear','Understand'],['build','Dictation'],['shadow','Shadow']].map(m=>`<button data-m="${m[0]}" aria-pressed="${ui.mode===m[0]}">${m[1]}</button>`).join('')}</div>
  <div class="seg" id="rt">${[[.7,'Slow'],[.85,'Easy'],[1,'Normal']].map(m=>`<button data-r="${m[0]}" aria-pressed="${ui.rate===m[0]}">${m[1]}</button>`).join('')}</div>
  <label>Sentences with <select id="mx"><option value="any">any words</option><option value="0">only known words</option><option value="1">at most 1 new word</option><option value="2">at most 2 new words</option></select></label></div><div class="stage" id="sg"></div><div id="tip" style="margin-top:20px"></div>`;
  $('#mx').value=ui.mx;const sg=$('#sg');let s=null,rec=null,mine=null;
  const fit=()=>{const m=ui.mx==='any'?99:+ui.mx;return d.sents.filter(x=>new Set(x.k.filter(k=>k[2]<0||!known(d.words[k[2]])).map(k=>k[2])).size<=m)};
  const next=()=>{const p=fit();if(!p.length){sg.innerHTML='<p>No sentence fits yet. Mark more words as known or learning, or allow more new words.</p>';s=null;return}let q=p.filter(x=>!ui.seen.has(x.t));if(!q.length){ui.seen.clear();q=p}
    if(ui.mx==='any'){q=[...q].sort((a,b)=>a.lv-b.lv).slice(0,60)}s=q[Math.floor(Math.random()*q.length)];ui.seen.add(s.t);mine=null;draw(false);play(s.a,ui.rate)};
  const toks=()=>{let o='',c=0;for(const[a,b,k]of s.k){o+=esc(s.t.slice(c,a))+`<button class="tok ${k>=0&&!known(d.words[k])?'u':''}" data-k="${k}">${esc(s.t.slice(a,b))}</button>`;c=b}return o+esc(s.t.slice(c))};
  const full=()=>`<div class="s" lang="${lang}">${toks()}</div>${s.r?`<div class="sub">${esc(s.r)}</div>`:''}${s.sp?`<div>Everyday speech: ${esc(s.sp)} <span class="sub">${esc(s.spr)}</span></div>`:''}<div class="en">${esc(s.en)}</div>`;
  const draw=open=>{$('#tip').innerHTML='';const top=`<button class="play big" data-play="${s.a}" data-rate="${ui.rate}" aria-label="Play again">${ICON}</button>`;
    if(ui.mode==='hear')sg.innerHTML=top+(open?full()+'<button class="b p" id="n">Next sentence</button>':'<p>What is being said?</p><button class="b p" id="o">Show it</button>');
    if(ui.mode==='build'){if(open){sg.innerHTML=top+full()+'<button class="b p" id="n">Next sentence</button>'}else{const w=s.k.map(k=>s.t.slice(k[0],k[1])),ord=w.map((_,i)=>i).sort(()=>Math.random()-.5),got=[];
      const dr=()=>{sg.innerHTML=top+`<p>Tap the words in the order you hear them.</p><div class="chips" id="a">${got.map((i,j)=>`<button data-j="${j}">${esc(w[i])}</button>`).join('')}</div><div class="chips" id="b">${ord.filter(i=>!got.includes(i)).map(i=>`<button data-i="${i}">${esc(w[i])}</button>`).join('')}</div><div id="res" role="status"></div>`;
        $('#a').onclick=e=>{const b=e.target.closest('[data-j]');if(b){got.splice(+b.dataset.j,1);dr()}};$('#b').onclick=e=>{const b=e.target.closest('[data-i]');if(b){got.push(+b.dataset.i);dr();if(got.length===w.length){const ok=got.every((g,j)=>w[g]===w[j]);if(ok){draw(true);sg.insertAdjacentHTML('afterbegin','<p class="good">Right.</p>')}else $('#res').innerHTML='<span class="bad">Not yet.</span> Play it again and tap a word to take it back.'}}}};dr()}}
    if(ui.mode==='shadow')sg.innerHTML=top+full()+`<p>Play it, then say it along with the voice. Record yourself to compare.</p><div class="row" style="justify-content:center;margin:0"><button class="b" id="rc">Record</button><button class="b" id="me" ${mine?'':'disabled'}>Play mine</button><button class="b" id="bo" ${mine?'':'disabled'}>Play both</button><button class="b p" id="n">Next sentence</button></div>`;
    $('#o')&&($('#o').onclick=()=>draw(true));$('#n')&&($('#n').onclick=next);
    if($('#rc')){$('#rc').onclick=async e=>{if(rec){rec.stop();return}let ms;try{ms=await navigator.mediaDevices.getUserMedia({audio:true})}catch{note('The microphone is not available here. You can still shadow out loud.');$('#rc').disabled=true;return}
        const ch=[];rec=new MediaRecorder(ms);rec.ondataavailable=v=>ch.push(v.data);rec.onstop=()=>{ms.getTracks().forEach(t=>t.stop());rec=null;mine=URL.createObjectURL(new Blob(ch,{type:ch[0]?.type}));if($('#rc')){$('#rc').textContent='Record again';$('#me').disabled=$('#bo').disabled=false}};rec.start();$('#rc').textContent='Recording. Tap to stop'};
      const pm=()=>new Promise(r=>{playing++;au.src=mine;au.playbackRate=1;au.onended=r;au.play().catch(r)});$('#me').onclick=pm;$('#bo').onclick=async()=>{await play(s.a);await pm()}}
    $$('.tok',sg).forEach(b=>b.onclick=()=>{const k=+b.dataset.k;$$('.tok',sg).forEach(x=>x.setAttribute('aria-pressed',x===b));if(k>=0){$('#tip').innerHTML=`<div class="row">${stb(d.words[k])}</div>`+card(d.words[k]);play(d.words[k].a)}else $('#tip').innerHTML='<p class="none">Not one of the 2,000 words. The translation above covers it.</p>'})};
  $('#md').onclick=e=>{const b=e.target.closest('[data-m]');if(b){ui.mode=b.dataset.m;$$('#md button').forEach(x=>x.setAttribute('aria-pressed',x===b));if(s)draw(false)}};
  $('#rt').onclick=e=>{const b=e.target.closest('[data-r]');if(b){ui.rate=+b.dataset.r;$$('#rt button').forEach(x=>x.setAttribute('aria-pressed',x===b));if(s)play(s.a,ui.rate)}};
  $('#mx').onchange=e=>{ui.mx=e.target.value;next()};
  const first=fit();if(first.length){s=[...first].sort((a,b)=>a.lv-b.lv)[Math.floor(Math.random()*Math.min(12,first.length))];ui.seen.add(s.t);draw(false)}else next()};
// ---------- sounds
V.sounds=async()=>{PAIRS??=await J('data/de_pairs.json');ui.c??=0;let cur=null;
  const P=PAIRS.sets;main.innerHTML=`<h2>Hear the difference</h2><p>Several voices say one of two words. Pick the one you heard. Many voices matter: they teach your ear the sound, not one speaker.</p><div class="row"><select id="c" aria-label="Sound pair">${P.map((p,i)=>`<option value="${i}">${esc(p.name)}</option>`).join('')}</select><span id="sc"></span></div><div class="stage" id="sg"></div><p id="how" style="margin-top:16px"></p>`;
  $('#c').value=ui.c;const sc=()=>{const r=st.snd[P[ui.c].id]||[];const l=r.slice(-20);$('#sc').textContent=l.length?`Last ${l.length}: ${Math.round(l.reduce((a,b)=>a+b,0)/l.length*100)}% right`:''};
  const next=()=>{const p=P[ui.c],q=p.pairs[Math.floor(Math.random()*p.pairs.length)],w=Math.random()<.5?0:1,v=PAIRS.voices[Math.floor(Math.random()*PAIRS.voices.length)];cur={q,w,n:`${q[w][0]}-${v}`};$('#how').textContent=p.how;
    $('#sg').innerHTML=`<button class="play big" data-play="${cur.n}" aria-label="Play again">${ICON}</button><div class="chips">${q.map((x,i)=>`<button data-a="${i}" style="font-size:26px;padding:12px 26px">${esc(x[1])}<br><span class="sub">${esc(x[2])}</span></button>`).join('')}</div><div id="res" role="status" style="min-height:52px"></div>`;
    $$('[data-a]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.a===w;if(cur.done)return;cur.done=1;(st.snd[p.id]??=[]).push(ok?1:0);st.snd[p.id]=st.snd[p.id].slice(-200);local();sc();
      $('#res').innerHTML=(ok?'<p class="good">Right.</p>':`<p class="bad">It was ${esc(q[w][1])}.</p>`)+`<div class="row" style="justify-content:center;margin:0">${q.map(x=>`<button class="b" data-play="${x[0]}-${v}">Play ${esc(x[1])}</button>`).join('')}<button class="b p" id="n">Next</button></div>`;$('#n').onclick=()=>{next();play(cur.n)};$('#n').focus()});sc()};
  $('#c').onchange=e=>{ui.c=+e.target.value;next();play(cur.n)};next()};
// ---------- check a transcript
const strip=t=>t.replace(/^\uFEFF?WEBVTT.*$/m,'').replace(/^\d+\s*$/gm,'').replace(/^.*-->.*$/gm,'').replace(/<[^>]+>/g,'').replace(/^\s*\d{1,2}:\d{2}(:\d{2})?\s*$/gm,'').replace(/\n{2,}/g,'\n').trim();
function scan(t){const by=new Map(),out=new Map();let n=0,k=0,l=0;const tk=[];for(const m of t.matchAll(RX[lang])){n++;const i=find(m[0]);tk.push([m.index,m.index+m[0].length,i]);if(i<0)out.set(m[0],(out.get(m[0])||0)+1);else{by.set(i,(by.get(i)||0)+1);l++;if(known(D[lang].words[i])===2)k++}}return{n,k,l,by,out,tk}}
V.check=()=>{const d=D[lang];main.innerHTML=`<h2>Will you follow this video?</h2><p>Paste a transcript or subtitles, or open a .srt, .vtt or .txt file. You see how much you already know and which words to learn before you press play.</p>
  <textarea id="tx" aria-label="Transcript" placeholder="Paste ${LANG[lang][0]} text here">${esc(ui.tx||'')}</textarea><div class="row" style="margin-top:10px"><button class="b p" id="go">Check it</button><input type="file" id="fl" accept=".srt,.vtt,.txt" aria-label="Open a subtitle file"><button class="b" id="eg">Try a sample</button></div><div id="out"></div>`;
  const run=()=>{const t=strip($('#tx').value);ui.tx=$('#tx').value;const r=scan(t);if(!r.n){$('#out').innerHTML=`<p>No ${LANG[lang][0]} words found. The text must be in ${lang==='de'?'German':LANG[lang][0]+' script'}.</p>`;return}
    const pk=r.k/r.n*100,pl=r.l/r.n*100,todo=[...r.by].filter(([i])=>known(d.words[i])<2).sort((a,b)=>b[1]-a[1]||a[0]-b[0]);let need=0,c=r.k;for(const[,x]of todo){if(c/r.n>=.9)break;c+=x;need++}
    const say=pk>=95?'Comfortable. Good for lots of easy listening.':pk>=90?'Good level. You will follow it and pick up new words.':pk>=80?'Hard but possible, with subtitles and pauses.':'Too hard for now. Learn the words below first, or pick something easier.';
    $('#out').innerHTML=`<div class="two"><div><div class="big">${Math.round(pk)}%</div><p>of its ${r.n.toLocaleString()} words are ones you marked known. ${say}</p></div><div><div class="big">${Math.round(pl)}%</div><p>is the most you would reach with all ${d.words.length.toLocaleString()} words. The rest are names and rarer words.</p></div></div>
    <div class="gwrap"><div class="gauge"><i style="width:${pk}%"></i></div>${[80,90,95].map(x=>`<span class="mark" style="left:${x}%">${x}</span>`).join('')}</div>
    <div class="row"><button class="b" id="cp">Copy these words for Anki</button><button class="b" id="dl" hidden>Download for Anki</button><button class="b" id="al">Mark all as learning</button></div>
    <div class="split"><section><h3>${todo.length?`Learn first: ${todo.length} words${c/r.n>=.9&&need?`. The top ${need} take you to 90%`:''}`:'You know every listed word in it'}</h3><ul class="list">${todo.slice(0,150).map(([i,n])=>{const w=d.words[i];return`<li>${pb(w.a)}<button class="t" data-w="${i}"><b>${hw(w)}</b>${w.r?` <span style="display:inline">${esc(w.r)}</span>`:''}<span>${esc(w.g)}, ${n} time${n>1?'s':''}</span></button>${stb(w)}</li>`}).join('')}</ul></section>
    <section><h3>The text</h3><div class="text" id="tv"></div><div id="tip" style="margin:16px 0"></div>${r.out.size?`<h3>Not among the ${d.words.length.toLocaleString()}</h3><p class="sub">${[...r.out].sort((a,b)=>b[1]-a[1]).slice(0,80).map(x=>esc(x[0])+(x[1]>1?` (${x[1]})`:'')).join(', ')}</p>`:''}</section></div>`;
    let o='',c0=0;for(const[a,b,i]of r.tk.slice(0,3000)){o+=esc(t.slice(c0,a))+`<button class="tok ${i<0||known(d.words[i])<2?'u':''}" data-w="${i}">${esc(t.slice(a,b))}</button>`;c0=b}$('#tv').innerHTML=o;
    const tip=i=>{$('#tip').innerHTML=i>=0?card(d.words[i]):'<p class="none">Not one of the listed words.</p>'};$('#out').onclick=e=>{const b=e.target.closest('[data-w]');if(b){tip(+b.dataset.w);if(+b.dataset.w>=0)play(d.words[+b.dataset.w].a);if(b.classList.contains('t'))$('#tip').scrollIntoView({block:'nearest'})}};
    const tsv=()=>todo.map(([i])=>{const w=d.words[i],s=w.s.length?d.sents[w.s[0]]:null;return[w.w+(w.r?` (${w.r})`:''),w.g+(s?`<br>${s.t}<br>${s.en}`:'')].map(x=>x.replace(/[\t\n]/g,' ')).join('\t')}).join('\n');
    $('#cp').onclick=async()=>{try{await navigator.clipboard.writeText('#separator:tab\n#html:true\n'+tsv());note('Copied. Save it as a .txt file and import it into Anki.')}catch{note('Copying was blocked by the browser.')}};
    $('#al').onclick=()=>{for(const[i]of todo)if(!known(d.words[i]))st.k[lang][d.words[i].id]=1;save(lang);head();run()};
    (async()=>{try{const dn=window.claude?.use&&await window.claude.use('downloads');if(dn&&$('#dl')){$('#dl').hidden=false;$('#dl').onclick=()=>dn.save({filename:`${LANG[lang][0].toLowerCase()}-words.txt`,data:'#separator:tab\n#html:true\n'+tsv()}).catch(()=>{})}}catch{}})()};
  $('#go').onclick=run;$('#fl').onchange=async e=>{const f=e.target.files[0];if(f){$('#tx').value=await f.text();run()}};$('#eg').onclick=()=>{$('#tx').value=[...d.sents].sort(()=>Math.random()-.5).slice(0,14).map(s=>s.t).join(' ');run()};if(ui.tx)run()};
// ---------- family
V.family=async()=>{if(lang==='de'){const L=D.de.words.filter(w=>w.h);main.innerHTML=`<h2>${L.length} German words with an English relative</h2><p>These pairs come from the same older word. Often one sound changed the same way every time: t became z or ss (ten, zehn), p became f or pf (ship, Schiff), d became t (day, Tag), th became d (thing, Ding).</p><div class="row"><input type="search" id="q" placeholder="Search" aria-label="Search"></div><table class="stack"><thead><tr><th>German</th><th>English relative</th><th>Meaning</th></tr></thead><tbody id="tb"></tbody></table>`;
    const dr=()=>{const q=$('#q').value.toLowerCase();$('#tb').innerHTML=L.filter(w=>!q||(w.w+w.g+w.h[0][1]).toLowerCase().includes(q)).slice(0,250).map(w=>`<tr><td data-l="German">${hw(w)}</td><td data-l="English">${esc(w.h[0][1])}</td><td data-l="Meaning">${esc(w.g)}</td></tr>`).join('')};$('#q').oninput=dr;dr();return}
  main.innerHTML='<p class="wait">Loading…</p>';const F=await J('data/family.json');main.innerHTML=`<h2>One meaning, four sister languages</h2><p>Malayalam forms marked with a number are listed as relatives in the Dravidian Etymological Dictionary. Learn a word once and check whether the sister has it too.</p><div class="row"><input type="search" id="q" placeholder="Search a meaning or word" aria-label="Search"><label><input type="checkbox" id="on"> Only rows with a Malayalam relative</label></div><table class="stack"><thead><tr><th>Meaning</th><th>Tamil</th><th>Telugu</th><th>Kannada</th><th>Malayalam</th></tr></thead><tbody id="tb"></tbody></table><div class="row" style="margin-top:14px"><button class="b" id="mo">Show more</button></div>`;
  let n=60;const c=x=>x?`${esc(x[0])}<br><span class="sub">${esc(x[1])}</span>`:'';const dr=()=>{const q=$('#q').value.toLowerCase(),on=$('#on').checked,L=F.filter(r=>(!on||r[4])&&(!q||JSON.stringify(r).toLowerCase().includes(q)));$('#tb').innerHTML=L.slice(0,n).map(r=>`<tr><td data-l="Meaning">${esc(r[0])}</td><td data-l="Tamil">${c(r[1])}</td><td data-l="Telugu">${c(r[2])}</td><td data-l="Kannada">${c(r[3])}</td><td data-l="Malayalam">${c(r[4])}</td></tr>`).join('');$('#mo').hidden=L.length<=n};$('#q').oninput=$('#on').onchange=()=>{n=60;dr()};$('#mo').onclick=()=>{n+=100;dr()};dr()};
// ---------- endings
V.endings=async()=>{END??=await J('data/endings.json');const E=END[lang];main.innerHTML=`<h2>${esc(E.title)}</h2><p>${esc(E.intro)}</p>`+E.tables.map(t=>`<section style="margin-top:28px"><h3>${esc(t.name)}</h3>${t.note?`<p>${esc(t.note)}</p>`:''}<table class="stack"><thead><tr>${t.cols.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r=>`<tr>${r.map((c,i)=>`<td data-l="${esc(t.cols[i])}">${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></section>`).join('')};
// ---------- library
V.library=async()=>{LIB??=await J('data/library.json');const L=LIB.items.filter(x=>x.l.includes(lang));ui.lv??='all';const lv=[...new Set(L.map(x=>x.v))];
  main.innerHTML=`<h2>Things worth listening to</h2><div class="row"><div class="seg" id="lv" style="flex-wrap:wrap">${['all',...lv].map(x=>`<button data-v="${esc(x)}" aria-pressed="${ui.lv===x}">${x==='all'?'All':esc(x)}</button>`).join('')}</div></div><ul class="lib">${L.filter(x=>ui.lv==='all'||x.v===ui.lv).map(x=>`<li><a href="${esc(typeof x.u==='string'?x.u:x.u[lang])}">${esc(x.n)}</a><div class="sub">${esc(x.k)}, ${esc(x.v.toLowerCase())}</div><div>${esc(x.d)}</div></li>`).join('')}</ul>
  <section style="margin-top:32px"><h3>Find your own</h3><p>Pick a topic you like. Each link searches YouTube with words a native speaker would type, and shows only videos that have captions. Copy the transcript into Check a video before you watch.</p><div class="chips" style="justify-content:flex-start">${LIB.topics.map(t=>t[lang]?`<a class="b" style="border:1px solid var(--line);border-radius:10px;padding:10px 14px;text-decoration:none" href="https://www.youtube.com/results?search_query=${encodeURIComponent(t[lang])}&sp=EgIoAQ%253D%253D">${esc(t.en)}<br><span class="sub">${esc(t[lang])}</span></a>`:'').join('')}</div></section><p class="sub" style="margin-top:24px">${esc(LIB.note)}</p>`;
  $('#lv').onclick=e=>{const b=e.target.closest('[data-v]');if(b){ui.lv=b.dataset.v;show()}}};
// ---------- ear test
const day=(t=Date.now())=>{const d=new Date(t);return`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
V['ear-test']=()=>{const L=st.log.filter(x=>x.l===lang);main.innerHTML=`<h2>How much do you catch by ear?</h2><p>Take a clip of about three minutes. Listen twice without text. Then paste its transcript here and tap every word you did not catch.</p>
  <div class="split"><section><div class="row"><input type="text" id="nm" placeholder="Name of the clip" aria-label="Name of the clip" style="flex:1" value="${esc(ui.nm||'')}"></div><textarea id="tx" aria-label="Transcript" placeholder="Paste the transcript">${esc(ui.et||'')}</textarea><div class="row" style="margin-top:10px"><button class="b p" id="go">Mark what I missed</button></div><div id="out"></div></section>
  <section><h3>Your results in ${LANG[lang][0]}</h3>${L.length?`<svg class="ch" id="ch" role="img" aria-label="Share of words caught, by date"></svg><table><thead><tr><th>Date</th><th>Clip</th><th>Caught</th><th></th></tr></thead><tbody>${[...L].reverse().map(x=>`<tr><td>${esc(x.d)}</td><td>${esc(x.n)}</td><td>${esc(x.p)}% of ${esc(x.w)}</td><td><button class="b" data-del="${esc(x.id)}">Delete</button></td></tr>`).join('')}</tbody></table>`:'<p class="none">No result yet. Your first one is the starting point, so any score is fine.</p>'}</section></div>`;
  $('#nm').oninput=e=>ui.nm=e.target.value;$('#tx').oninput=e=>ui.et=e.target.value;
  $('#go').onclick=()=>{const t=strip($('#tx').value),T=[...t.matchAll(RX[lang])];if(T.length<5){$('#out').innerHTML='<p>Paste a longer transcript first.</p>';return}const miss=new Set();let o='',c=0;T.forEach((m,i)=>{o+=esc(t.slice(c,m.index))+`<button class="tok" data-i="${i}" aria-pressed="false">${esc(m[0])}</button>`;c=m.index+m[0].length});
    $('#out').innerHTML=`<div class="row"><span class="big" id="pc">100%</span><button class="b p" id="sv">Save this result</button></div><div class="text">${o+esc(t.slice(c))}</div>`;const p=()=>Math.round((1-miss.size/T.length)*100);
    $('.text').onclick=e=>{const b=e.target.closest('[data-i]');if(!b)return;const i=+b.dataset.i;miss.has(i)?miss.delete(i):miss.add(i);b.classList.toggle('miss',miss.has(i));$('#pc').textContent=p()+'%'};
    $('#sv').onclick=()=>{st.log.push({id:Date.now(),l:lang,d:day(),n:$('#nm').value.trim()||'Clip',p:p(),w:T.length});save('log');ui.et=ui.nm='';show();note('Saved.')}};
  $$('[data-del]').forEach(b=>b.onclick=()=>{if(b.dataset.sure){st.log=st.log.filter(x=>String(x.id)!==b.dataset.del);save('log');show()}else{b.dataset.sure=1;b.textContent='Tap again to delete'}});
  const s=$('#ch');if(s){const W=s.clientWidth||320,H=220,x=i=>40+(L.length<2?.5:i/(L.length-1))*(W-64),y=v=>12+(100-v)/100*(H-44);s.setAttribute('viewBox',`0 0 ${W} ${H}`);
    s.innerHTML=[0,50,100].map(v=>`<line x1="40" x2="${W-10}" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)"/><text x="0" y="${y(v)+4}" font-size="13" fill="var(--mute)">${v}%</text>`).join('')+`<polyline fill="none" stroke="var(--act)" stroke-width="2.5" points="${L.map((r,i)=>x(i)+','+y(r.p)).join(' ')}"/>`+L.map((r,i)=>`<circle cx="${x(i)}" cy="${y(r.p)}" r="5" fill="var(--act)"/>`).join('')+`<text x="${x(L.length-1)}" y="${y(L.at(-1).p)-12}" font-size="14" text-anchor="${L.length>1?'end':'middle'}" fill="var(--ink)">${L.at(-1).p}%</text><text x="${x(0)}" y="${H-6}" font-size="13" text-anchor="${L.length>1?'start':'middle'}" fill="var(--mute)">${esc(L[0].d)}</text>${L.length>1?`<text x="${W-14}" y="${H-6}" font-size="13" text-anchor="end" fill="var(--mute)">${esc(L.at(-1).d)}</text>`:''}`}};
// ---------- start
const boot=d=>{const h=location.hash.slice(1);view=TABS.some(t=>t[0]===h)?h:'words';if(d&&d.ui)ui={...d.ui,seen:undefined};go(d?.lang||st.lang||'de');connect()};
window.claude?.hot?.snapshot?.(()=>({lang,ui:{...ui,seen:undefined}}));
if(window.claude?.hot?.ready)window.claude.hot.ready(boot);else boot(null);
}
