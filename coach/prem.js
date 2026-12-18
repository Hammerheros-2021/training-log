// Keel Staff in the app's look (7 Dec). Sits on top of coach.js; the existing pages and handlers stay as they are.
(function(){
const WM='<svg class="stWm" xmlns="http://www.w3.org/2000/svg" viewBox="-338 -1011 2347 1292" role="img" aria-label="keel"><defs><linearGradient id="kf" gradientUnits="userSpaceOnUse" x1="-298" y1="0" x2="1968" y2="0"><stop offset="0" stop-color="#E23D9E"/><stop offset="0.5" stop-color="#5B6CFF"/><stop offset="1" stop-color="#34E3A0"/></linearGradient></defs><path d="M743.9 -731.0 A569.4 569.4 0 1 0 307.7 204.4 L1932.0 204.4" fill="none" stroke="url(#kf)" stroke-width="73.0" stroke-linecap="round"/><path d="M459 0 277 -254H196L427 -543H572L359 -276L362 -346L616 0ZM79 0V-730H218V0Z M889.0 19Q819.0 19 766.5 -5.0Q714.0 -29 679.5 -69.5Q645.0 -110 627.5 -160.0Q610.0 -210 610.0 -262V-281Q610.0 -335 627.5 -385.5Q645.0 -436 679.5 -475.5Q714.0 -515 765.0 -538.5Q816.0 -562 883.0 -562Q971.0 -562 1030.5 -523.5Q1090.0 -485 1120.0 -422.5Q1150.0 -360 1150.0 -288V-238H669.0V-323H1063.0L1020.0 -281Q1020.0 -333 1005.0 -370.0Q990.0 -407 959.5 -427.0Q929.0 -447 883.0 -447Q837.0 -447 805.0 -426.0Q773.0 -405 756.5 -365.5Q740.0 -326 740.0 -271Q740.0 -220 756.0 -180.5Q772.0 -141 805.0 -118.5Q838.0 -96 889.0 -96Q940.0 -96 972.0 -116.5Q1004.0 -137 1013.0 -167H1141.0Q1129.0 -111 1095.0 -69.0Q1061.0 -27 1008.5 -4.0Q956.0 19 889.0 19Z M1459.0 19Q1389.0 19 1336.5 -5.0Q1284.0 -29 1249.5 -69.5Q1215.0 -110 1197.5 -160.0Q1180.0 -210 1180.0 -262V-281Q1180.0 -335 1197.5 -385.5Q1215.0 -436 1249.5 -475.5Q1284.0 -515 1335.0 -538.5Q1386.0 -562 1453.0 -562Q1541.0 -562 1600.5 -523.5Q1660.0 -485 1690.0 -422.5Q1720.0 -360 1720.0 -288V-238H1239.0V-323H1633.0L1590.0 -281Q1590.0 -333 1575.0 -370.0Q1560.0 -407 1529.5 -427.0Q1499.0 -447 1453.0 -447Q1407.0 -447 1375.0 -426.0Q1343.0 -405 1326.5 -365.5Q1310.0 -326 1310.0 -271Q1310.0 -220 1326.0 -180.5Q1342.0 -141 1375.0 -118.5Q1408.0 -96 1459.0 -96Q1510.0 -96 1542.0 -116.5Q1574.0 -137 1583.0 -167H1711.0Q1699.0 -111 1665.0 -69.0Q1631.0 -27 1578.5 -4.0Q1526.0 19 1459.0 19Z M1793.0 0V-730H1932.0V0ZM1725.0 -626V-730H1932.0V-626Z" fill="currentColor"/></svg>';
let wmN=0;const wm=()=>{const id='stkf'+(++wmN);return WM.replace(/id="kf"/,'id="'+id+'"').replace(/url\(#kf\)/g,'url(#'+id+')')};
const IMG='/coach/img/';
const I=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const MIC=I('<path d="M12 15a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3Z"/><path d="M19 11a7 7 0 0 1-14 0M12 18v3"/>');
const PLUS='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>';
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const route=()=>(location.hash||'#today').slice(1).split('/')[0]||'today';
const light=()=>document.documentElement.dataset.look==='keellight';
function pick(){const r=route();if(r==='sc'||r==='tests'||r==='gps')return['gym','50% 22%'];if(r==='player')return light()?['cones','50% 80%']:['goalposts','50% 72%'];return light()?['cones',innerWidth>1000?'50% 40%':'50% 80%']:['stadium','50% 42%']}
function photo(){const m=document.querySelector('.main');if(!m)return;let p=document.getElementById('stPhoto');if(!p||p.parentNode!==m){p&&p.remove();p=document.createElement('div');p.id='stPhoto';p.setAttribute('aria-hidden','true');p.innerHTML='<img alt=""><i></i>';m.insertBefore(p,m.firstChild)}
  const [n,pos]=pick(),img=p.querySelector('img');if(img.dataset.n!==n){img.dataset.n=n;img.src=IMG+n+'.jpg'}img.style.objectPosition=pos}
function teamSel(){const t=document.getElementById('teamSel');if(t)t.classList.toggle('stHide',t.options.length<2)}
function logo(){teamSel();const l=document.querySelector('.side .logo');if(l&&!l.classList.contains('stLogo')){l.classList.add('stLogo');l.innerHTML=wm()+'<span>Staff</span>'}
  const t=document.querySelector('.main>.top');if(t&&!t.querySelector('.stTopLogo')){const d=document.createElement('span');d.className='stTopLogo';d.innerHTML=wm()+'<span>Staff</span>';t.insertBefore(d,t.firstChild);const first=t.querySelector(':scope>svg');if(first)first.classList.add('stHide')}}
const txt=(el,q)=>{const x=el&&el.querySelector(q);return x?x.textContent.trim():''};
const num=s=>{const m=String(s).match(/-?\d+(\.\d+)?/);return m?+m[0]:null};
// Overview: Koach line, one ring, three cards, one row card
function overview(){if(route()!=='today')return;const pg=document.querySelector('main.page');if(!pg||pg.querySelector('.stHead'))return;
  const ks=[...pg.querySelectorAll(':scope>.kpis')];const top=ks.find(k=>!k.querySelector('.hub'));const hubs=ks.find(k=>k.querySelector('.hub'));if(!top)return;
  const kp=[...top.children];const by=re=>kp.find(k=>re.test(k.textContent));
  const ci=by(/Checked in/),bal=by(/Squad (balance|charge)/i),rd=by(/ready/),lim=by(/limited/),sl=by(/sleep/i);
  const ciV=txt(ci,'.v');const ciN=num(ciV),ciT=num((ciV.split('/')[1]||''));
  let balV=null;try{const t=bal&&bal.querySelector('svg text');balV=t?num(t.textContent):null}catch(e){}
  const balD=txt(bal,'.d');const bd=num(balD);
  const rdN=num(txt(rd,'.v'));const rdL=txt(rd,'.l');const cap=num((rdL.match(/(\d+)\s*cap/)||[])[1]),off=null;
  const limN=num(txt(lim,'.v'));const limL=txt(lim,'.l');const out=num((limL.match(/(\d+)\s*unavailable/)||[])[1]);
  const slV=num(txt(sl,'.v'));
  const hr=new Date().getHours();const bits=[];
  if(ciN!=null)bits.push(`${ciN} of ${ciT||'?'} checked in.`);
  const parts=[];const mod=Math.max(0,(limN||0)-(out||0));if(out)parts.push(`${out} unavailable`);if(mod)parts.push(`${mod} to modify`);if(cap)parts.push(`${cap} to cap the effort`);if(parts.length>1)bits.push(parts.slice(1).map((x,i)=>i?x:x.charAt(0).toUpperCase()+x.slice(1)).join(', ')+'.');
  try{const nw=[...pg.querySelectorAll('section.card')].find(s=>/Needs a word/.test(txt(s,'h2')));const f=nw&&nw.querySelector('.flag');if(f){const b=txt(f,'.who b'),sub=txt(f,'.who span');const [who,what]=b.split(' · ');if(who&&what){const first=who.split(' ')[0];const area=what.replace(/\(.*?\)/g,'').replace(/\d+\/10/,'').trim();bits.push(/worse/i.test(sub)?`${first}'s ${area.toLowerCase()} is getting worse.`:`${first}: ${area.charAt(0).toLowerCase()+area.slice(1)}.`)}}}catch(e){}
  const C=2*Math.PI*54;const f=balV!=null?Math.max(0,Math.min(1,balV/100)):0;
  const pill=bd!=null?`<span class="stPill"><span class="stDot" style="background:${bd<0?'var(--caution)':'var(--good)'}"></span>${bd<0?Math.abs(bd)+' under':bd>0?bd+' over':'Same as'} this day last week</span>`:'';
  const mini=(go,l,c,v,u,sub,bars)=>`<button type="button" class="stMini" ${go}><span class="l"><span class="stDot" style="background:${c}"></span>${l}</span><b>${v==null?'–':v}<small>${u}</small></b><span class="stBar">${bars}</span></button>`;
  const tot=ciT||24;
  const head=document.createElement('div');head.className='stHead';
  head.innerHTML=`<div class="stMsg"><div class="stMsgE">Koach · ${String(new Date().getHours()).padStart(2,'0')}:${String(new Date().getMinutes()).padStart(2,'0')}</div><div class="stMsgH">${esc(parts.length?parts[0].charAt(0).toUpperCase()+parts[0].slice(1)+' today.':'Squad is good to go.')}</div><div class="stMsgB">${esc(bits.join(' '))}</div><button type="button" class="stMic" data-stask aria-label="Ask Koach about the squad">${MIC}</button></div>
  ${balV!=null?`<div class="stHero"><div class="stRing"><svg viewBox="0 0 132 132"><defs><linearGradient id="stHg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E23D9E"/><stop offset=".5" stop-color="#5B6CFF"/><stop offset="1" stop-color="#34E3A0"/></linearGradient></defs><circle cx="66" cy="66" r="54" fill="none" stroke="var(--st-tick)" stroke-width="11"/><circle cx="66" cy="66" r="54" fill="none" stroke="url(#stHg)" stroke-width="11" stroke-linecap="round" transform="rotate(-90 66 66)" stroke-dasharray="${(f*C).toFixed(1)} ${C.toFixed(1)}"/></svg><span class="v"><b>${balV}</b><small>Squad</small></span></div>${pill}</div>`:''}`;
  const minis=document.createElement('div');minis.className='stMinis';
  minis.innerHTML=mini('','Ready','var(--good)',rdN,'/'+tot,'',`<i style="width:${(rdN||0)/tot*100}%;background:var(--good)"></i>`)+
    mini(lim&&lim.dataset.go?`data-go="${lim.dataset.go}"`:'','Limited','var(--caution)',limN,'','',`<i style="width:${((limN||0)-(out||0))/tot*100}%;background:var(--caution)"></i><i style="width:${(out||0)/tot*100}%;background:var(--alert)"></i>`)+
    mini('','Sleep','var(--k-violet,#B9A0FF)',slV,'h avg','',`<i style="width:${Math.min(100,(slV||0)/8*100)}%;background:var(--k-violet,#B9A0FF)"></i>`);
  top.parentNode.insertBefore(head,top);top.parentNode.insertBefore(minis,top);top.classList.add('stHide');
  if(hubs)hubs.classList.add('stRow');
  const demo=pg.querySelector(':scope>.demo-note');if(demo)demo.classList.add('stDemo');
  try{const nw=[...pg.querySelectorAll(':scope section.card')].find(s=>/Needs a word/.test(txt(s,'h2')));const nx=[...pg.querySelectorAll(':scope>section.card')].find(s=>/Next 7 days/.test(txt(s,'h2')));if(nw&&nx){nx.parentNode.insertBefore(nw,nx)}}catch(e){}
  roster()}
// player list, kept for the Add sheet
let ROSTER=[];
function roster(){const r=[...document.querySelectorAll('.board .pt[data-player]')].map(b=>({id:b.dataset.player,name:txt(b,'.nm'),pos:txt(b,'.ps')}));if(r.length)ROSTER=r.sort((a,b)=>a.name.localeCompare(b.name))}
// player page: the one thing worth knowing as a headline on the photo
function player(){if(route()!=='player')return;const pg=document.querySelector('main.page');if(!pg||pg.querySelector('.stPHead'))return;
  const wk=[...pg.querySelectorAll('section.card')].find(s=>/Worth knowing/.test(txt(s,'h2')));if(!wk)return;const it=wk.querySelector('b');if(!it)return;
  const sub=it.parentElement&&it.parentElement.querySelector('span,small,p');const nm=[...pg.querySelectorAll('h1,h2')].map(h=>h.textContent.trim()).find(t=>t&&!/Player|review|Worth|Balance|Charge|Sleep|Training|How they|Staff notes|Keel week|Also from|Body map/i.test(t))||'';
  const h=document.createElement('div');h.className='stPHead stMsg';h.innerHTML=`<div class="stMsgH">${esc(it.textContent.trim().replace(/^Restriction:\s*/,'').replace(/^Absent:\s*(.+)$/,(m,r)=>'Absent ('+r.toLowerCase()+')').replace(/\.$/,''))}${sub&&/worse/i.test(sub.textContent)?', getting worse':''}.</div>`;
  const bk=pg.querySelector(':scope>a.back');if(bk){bk.classList.add('stBackTop');bk.setAttribute('aria-label','Back');pg.insertBefore(bk,pg.firstChild)}const at=bk?bk.nextSibling:pg.firstChild;pg.insertBefore(h,at);
  const slides=[...pg.querySelectorAll(':scope>*')].find(e=>/Player review slides/.test(e.textContent)&&e.textContent.length<600);if(slides)pg.appendChild(slides)}
// phone bar: Squad, Calendar, +, Messages, Backroom
function tabs(){const t=document.querySelector('nav.tabs');if(!t)return;
  if(!t.querySelector('.stPlus')){const ls=[...t.querySelectorAll(':scope>a')];if(ls.length<2)return;const b=document.createElement('button');b.type='button';b.className='stPlus';b.setAttribute('data-stadd','');b.setAttribute('aria-label','Add');b.innerHTML=`<span>${PLUS}</span>`;ls[1].after(b)}
  const pop=t.querySelector('.kqmorep');const ls=[...t.querySelectorAll(':scope>a')];
  if(pop){ls.slice(3).forEach(a=>pop.insertBefore(a,pop.firstChild))}
  t.querySelectorAll(':scope>a').forEach(a=>{const s=a.querySelector('span');if(s&&/^Overview$/.test(s.textContent))s.textContent='Squad'});
  const more=t.querySelector('.kqmore');if(more){const s=more.querySelector('span');if(s&&s.textContent!=='Backroom')s.textContent='Backroom';more.classList.toggle('stOn',!!(pop&&pop.querySelector('[aria-current="page"]')))}}
function sideAdd(){const f=document.querySelector('.side .foot');if(f&&!f.querySelector('.stSideAdd')){const b=document.createElement('button');b.type='button';b.className='stSideAdd';b.setAttribute('data-stadd','');b.innerHTML=`<span>${PLUS}</span><span><b>Add</b><small>Session, note, message</small></span>`;f.insertBefore(b,f.firstChild)}}
// the Add sheet
function close(){document.getElementById('stSheet')?.remove();document.getElementById('stScrim')?.remove()}
function sheet(html){close();const s=document.createElement('div');s.id='stScrim';s.addEventListener('click',close);const d=document.createElement('div');d.id='stSheet';d.setAttribute('role','dialog');d.setAttribute('aria-label','Add');d.innerHTML='<div class="grab"></div>'+html;document.body.append(s,d)}
function addSheet(){const T=(id,l,c,ico)=>`<button type="button" class="stT" data-stdo="${id}" style="--c:${c}"><span class="stLi">${ico}</span>${l}</button>`;
  sheet(`<h2>Add</h2><button type="button" class="stAsk" data-stdo="say"><span class="stLi">${MIC}</span><span><b>Just say it</b><small>"Darragh off contact till Monday, tell the squad training's at 8"</small></span></button>
  <div class="stGrid">${T('msgsquad','Message squad','var(--k-sky,#7FD3FF)',I('<path d="M4 5h16v11H8l-4 4Z"/>'))}${T('session','Add session','var(--blue)',I('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'))}${T('restriction','Restriction','var(--caution)',I('<path d="M5 21V4h11l-2 4 2 4H5"/>'))}${T('note','Note on a player','var(--k-violet,#B9A0FF)',I('<path d="M5 3h10l4 4v14H5Z"/><path d="M9 12h6M9 16h4"/>'))}${T('test','Test result','var(--good)',I('<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>'))}${T('absent','Mark absent','var(--k-pink,#F07BC0)',I('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'))}</div>
  <button type="button" class="stLink" data-stdo="ask">Ask Koach about the squad ›</button>`)}
// Just say it: talk or type, Koach turns it into actions, nothing happens until you tap Do it
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;let rec=null;
function saySheet(text){sheet(`<button type="button" class="stBackLink" data-stadd>‹ Add</button><h2>Just say it</h2>
  <div class="stSay"><textarea id="stSayT" rows="3" placeholder="e.g. Darragh off contact till Monday. Tell the squad training's at 8 tonight.">${esc(text||'')}</textarea>
  <div class="stSayRow">${SR?`<button type="button" class="stMicBig" data-stlisten aria-label="Talk">${MIC}</button><small id="stSayHint">Tap to talk</small>`:'<small>Type it in</small>'}<span style="flex:1"></span><button type="button" class="btn" data-stsaygo>Next</button></div></div>
  <p class="stFine">Koach reads it and shows you what it will do. Nothing is saved or sent until you tap Do it.</p>`);if(!SR)setTimeout(()=>document.getElementById('stSayT')?.focus(),200)}
function listen(){const t=document.getElementById('stSayT'),b=document.querySelector('[data-stlisten]'),h=document.getElementById('stSayHint');if(!SR||!t)return;
  if(rec){try{rec.stop()}catch(e){}rec=null;b&&b.classList.remove('on');return}
  rec=new SR();rec.lang='en-IE';rec.interimResults=true;rec.continuous=false;const base=t.value?t.value.trim()+' ':'';
  rec.onresult=e=>{let s='';for(const r of e.results)s+=r[0].transcript;t.value=base+s};
  rec.onend=()=>{rec=null;b&&b.classList.remove('on');h&&(h.textContent='Tap to talk');if(t.value.trim())goSay()};
  rec.onerror=()=>{h&&(h.textContent="Couldn't hear that, type it in")};
  b&&b.classList.add('on');h&&(h.textContent='Listening… tap to stop');try{rec.start()}catch(e){}}
const ACTL={restriction:['Restriction','var(--caution)'],note:['Note','var(--k-violet,#B9A0FF)'],absent:['Absent','var(--k-pink,#F07BC0)'],message_squad:['Message the squad','var(--k-sky,#7FD3FF)'],message_player:['Message','var(--k-pink,#F07BC0)'],session:['Calendar','var(--blue)']};
let PEND=[];
async function goSay(){const C=window.__stCoach;const t=document.getElementById('stSayT');if(!C||!t||!t.value.trim())return;const text=t.value.trim();
  const box=document.querySelector('#stSheet .stSay');if(box)box.insertAdjacentHTML('afterend','<div class="stWait"><i></i><i></i><i></i><span>Koach is reading it</span></div>');
  const r=await C.say(text);PEND=(r.acts||[]).map(a=>Object.assign({},a,{on:true}));
  if(!PEND.length){sheet(`<button type="button" class="stBackLink" data-stdo="say">‹ Back</button><h2>Didn't catch that</h2><p class="stFine">Try naming the player and what to do, like "Niall no sprinting till Friday" or "tell the squad gym is at 7".</p>`);return}
  const line=a=>{const [l,c]=ACTL[a.type]||['',''];const who=a.player?(C.find(a.player)||{}).name||a.player:'';
    const what=a.type==='session'?`${esc(a.title||'Training')}, ${esc(C.fmt(a.day||C.today()))}${a.start?' at '+esc(a.start):''}`:a.type==='absent'?`${esc(who)} until ${esc(C.fmt(a.until||C.today()))}`:a.type==='restriction'?`${esc(who)}: ${esc(a.body)}${a.until?' (until '+esc(C.fmt(a.until))+')':''}`:a.type==='note'?`${esc(who)}: ${esc(a.body)}`:a.type==='message_player'?`${esc(who)}: "${esc(a.text)}"`:`"${esc(a.text)}"`;
    return `<label class="stAct" style="--c:${c}"><input type="checkbox" data-stpend checked><span><b>${l}</b><span>${what}</span></span></label>`};
  sheet(`<button type="button" class="stBackLink" data-stsayedit>‹ Change it</button><h2>Koach will do this</h2><div class="stActs">${PEND.map(line).join('')}</div>
  <div class="stSayRow" style="margin-top:14px"><span style="flex:1"></span><button type="button" class="btn" data-stdoit>Do it</button></div>`);saySheet.last=text}
async function doIt(){const C=window.__stCoach;const ticks=[...document.querySelectorAll('[data-stpend]')];const acts=PEND.filter((a,i)=>ticks[i]&&ticks[i].checked);close();if(!acts.length)return;const n=await C.run(acts);stToast(n===acts.length?'Done':`Done ${n} of ${acts.length}`)}
function stToast(m){let t=document.querySelector('.toast');if(!t){t=document.createElement('div');t.className='toast';document.body.appendChild(t)}t.textContent=m;t.hidden=false;clearTimeout(t._h);t._h=setTimeout(()=>t.hidden=true,2600)}
// Mark absent: pick a player, a day it runs to, a reason
function absentSheet(id){const C=window.__stCoach;const p=C.roster().find(x=>x.id===id);if(!p)return;const t=C.today();
  sheet(`<button type="button" class="stBackLink" data-stdo="absent">‹ Players</button><h2>${esc(p.name)} is absent</h2>
  <div class="stField"><label>Until</label><input type="date" id="stAbU" value="${t}" min="${t}"></div>
  <div class="stField"><label>Why</label><div class="seg" id="stAbR">${['Work','Sick','Family','Away','Other'].map((r,i)=>`<button type="button" data-stabr="${r}" aria-pressed="${i===0}">${r}</button>`).join('')}</div></div>
  <p class="stFine">He shows as Unavailable until then, the same as an injury.</p><div class="stSayRow"><span style="flex:1"></span><button type="button" class="btn" data-stabgo="${esc(id)}">Mark absent</button></div>`)}
function pickSheet(kind){try{if(window.__stCoach)ROSTER=window.__stCoach.roster()}catch(e){}if(!ROSTER.length){close();location.hash='#today';return}
  sheet(`<button type="button" class="stBackLink" data-stadd>‹ Add</button><h2>${kind==='restriction'?'Restriction for which player?':kind==='absent'?'Who is absent?':'Note on which player?'}</h2><div class="stPick">${ROSTER.map(p=>`<button type="button" data-stpl="${esc(p.id)}" data-stkind="${kind}">${esc(p.name)}<small>${esc(p.pos)}</small></button>`).join('')}</div>`)}
function when(test,fn,tries=30){const go=()=>{const x=test();if(x)return fn(x);if(--tries>0)setTimeout(go,120)};go()}
function doAct(w){close();
  if(w==='ask'){location.hash='#gps/patterns';when(()=>[...document.querySelectorAll('section.card')].find(s=>/Ask Koach/.test(txt(s,'h2'))),c=>{const go=()=>{const x=[...document.querySelectorAll('section.card')].find(s=>/Ask Koach/.test(txt(s,'h2')))||c;x.scrollIntoView({block:'start'});const i=x.querySelector('textarea,input');if(i){try{i.focus({preventScroll:true})}catch(er){}}};go();setTimeout(go,350);setTimeout(go,900)});return}
  if(w==='msgsquad'){location.hash='#messages';when(()=>document.querySelector('[data-thread="squad"]'),b=>b.click());return}
  if(w==='msgplayer'){location.hash='#messages';return}
  if(w==='session'){location.hash='#calendar';when(()=>document.querySelector('[data-evnew]'),b=>b.click());return}
  if(w==='test'){location.hash='#tests';when(()=>document.getElementById('tNew'),b=>{b.click();when(()=>[...document.querySelectorAll('h2')].find(h=>/Record results/.test(h.textContent)),h=>h.scrollIntoView({behavior:'smooth',block:'start'}))});return}
  if(w==='restriction'||w==='note'||w==='absent'){pickSheet(w);return}
  if(w==='say'){saySheet(saySheet.last||'');return}}
function toPlayer(id,kind){close();location.hash='#player/'+id;
  when(()=>document.querySelector(`[data-set="noteKind"][data-val="${kind}"]`),b=>{if(b.getAttribute('aria-pressed')!=='true')b.click();when(()=>{const f=document.querySelector('form textarea');return f},t=>{t.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(()=>t.focus(),400)})})}
document.addEventListener('click',e=>{const c=q=>e.target.closest&&e.target.closest(q);let x;
  if(c('[data-stadd]')){e.preventDefault();e.stopPropagation();addSheet();return}
  if(x=c('[data-stdo]')){e.preventDefault();doAct(x.dataset.stdo);return}
  if(x=c('[data-stpl]')){e.preventDefault();if(x.dataset.stkind==='absent')absentSheet(x.dataset.stpl);else toPlayer(x.dataset.stpl,x.dataset.stkind);return}
  if(c('[data-stlisten]')){e.preventDefault();listen();return}
  if(c('[data-stsaygo]')){e.preventDefault();goSay();return}
  if(c('[data-stsayedit]')){e.preventDefault();saySheet(saySheet.last||'');return}
  if(c('[data-stdoit]')){e.preventDefault();doIt();return}
  if(x=c('[data-stabr]')){e.preventDefault();x.parentNode.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b===x));return}
  if(x=c('[data-stabgo]')){e.preventDefault();const u=document.getElementById('stAbU').value;const r=(document.querySelector('[data-stabr][aria-pressed="true"]')||{}).dataset;const why=r?r.stabr:'';close();window.__stCoach.absent(x.dataset.stabgo,u,why).then(ok=>ok&&stToast('Marked absent'));return}
  if(c('[data-stask]')){e.preventDefault();doAct('ask');return}},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
let busy=false,q=0;
function post(){if(busy)return;busy=true;try{logo();photo();overview();player();tabs();sideAdd();if(route()==='today')roster()}catch(e){console.warn('st',e)}finally{busy=false}}
const soon=()=>{if(q)return;q=requestAnimationFrame(()=>{q=0;post()})};
new MutationObserver(soon).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['data-look']});
addEventListener('hashchange',soon);addEventListener('load',soon);soon();
})();
