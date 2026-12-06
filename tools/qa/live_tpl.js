// Live check: runs inside the real app in Darren's Chrome, at phone width, with his real data.
// Read-only: it opens screens and sheets and looks at them; it never saves or changes anything.
// Use: open the app with ?qa=1 on the address (that switches on a read-only hook), then in the page:
//   eval(await (await fetch('/tools/qa/live_check.js?'+Date.now())).text()); await window.kqLiveCheck()
window.kqScreenCheck=function(){/*CHECKS*/};
window.kqLiveCheck=async function(){
  const E=window.__kqEval;if(!E)return {problems:['the app was not opened with ?qa=1, so the check could not reach it']};
  const wait=ms=>new Promise(r=>setTimeout(r,ms));const out=[];const today=E('iso(todayDate())');
  const close=()=>{try{const x=document.querySelector('#p1X,#vClose,.plwrap .x');x&&x.click()}catch(e){}};
  const go=async(name,fn)=>{try{close();await wait(150);E(fn);await wait(450);window.scrollTo(0,0);(window.kqScreenCheck()||[]).forEach(p=>out.push(name+': '+p))}catch(e){out.push(name+': could not open ('+(e.message||e)+')')}};
  const S=[['Today',`location.hash='#dashboard';render()`],['Checked in',`location.hash='#checkin';render()`],
   ['Food today',`location.hash='#food';fView='today';render()`],['Food log',`location.hash='#food';fView='log';render()`],['Meal plan',`location.hash='#food';fView='plan';render()`],['My food',`location.hash='#food';fView='kitchen';render()`],
   ['Progress',`location.hash='#reports';pView='me';render()`],['Patterns',`location.hash='#reports';pView='patterns';render()`],['Body map',`location.hash='#reports';pView='body';render()`],['Export',`location.hash='#reports';pView='export';render()`],
   ['Recover',`location.hash='#recover';render()`],['Mobility',`location.hash='#mobility';render()`],['You',`location.hash='#profile';render()`],['Plan month',`location.hash='#training';tView='month';render()`]];
  for(let i=-7;i<14;i++)S.push(['Plan week, day '+i,`location.hash='#training';tView='plan';P3WK.sel=iso(addD(todayDate(),${i}));render()`]);
  for(let i=-3;i<8;i++)S.push(['Plan day page, day '+i,`location.hash='#training';tView='today';sel=addD(todayDate(),${i});render()`]);
  S.push(['Check-in sheet (not saved)',`P2CIK=iso(todayDate());p1CiOpen()`],['What to eat',`rotFridgeSheet()`],['Drinks sheet',`location.hash='#dashboard';render();document.querySelector('[data-p3ring="drinks"]').click()`],
   ['Balance sheet',`location.hash='#dashboard';render();document.querySelector('[data-p3ring="balance"]').click()`]);
  const was=localStorage.getItem('keelLook');
  for(const lk of ['keellight','keel']){try{localStorage.setItem('keelLook',lk);document.documentElement.dataset.look=lk;E("typeof p3ApplyLook==='function'&&p3ApplyLook()")}catch(e){}
    for(const [n,f] of S)await go(lk+' · '+n,f)}
  try{was?localStorage.setItem('keelLook',was):localStorage.removeItem('keelLook');E("typeof p3ApplyLook==='function'&&p3ApplyLook()")}catch(e){}
  close();E("location.hash='#dashboard';render()");
  return {width:innerWidth,when:new Date().toISOString(),version:(document.querySelector('script[src*="app.js"]')||{}).src||'',problems:[...new Set(out)]}};
