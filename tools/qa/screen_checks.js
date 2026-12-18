// Runs inside the page. Returns a list of problems on what's on screen now:
// overlap, cut off, off the edge, low contrast, main button not style B, ring not gradient, pick not blue.
(()=>{
const W=innerWidth,look=document.documentElement.dataset.look||'';const out=[];const add=(k,t)=>out.push(k+': '+t);
const short=e=>((e.getAttribute&&e.getAttribute('aria-label'))||e.textContent||e.tagName).trim().replace(/\s+/g,' ').slice(0,40)||e.tagName;
const inFixed=e=>{for(let p=e;p&&p!==document.body;p=p.parentElement){const ps=getComputedStyle(p).position;if(ps==='fixed'||ps==='sticky')return p}return null};
const hidden=e=>{for(let d=e.closest('details:not([open])');d;d=d.parentElement&&d.parentElement.closest('details:not([open])')){const sm=d.querySelector(':scope > summary');if(!(sm&&sm.contains(e)))return true}
  for(let p=e;p&&p!==document.documentElement;p=p.parentElement){const q=getComputedStyle(p);if(+q.opacity===0||q.display==='none'||q.visibility==='hidden'||q.contentVisibility==='hidden')return true}return false};
const sheetOpen=document.querySelector('#p1Host .ksheet,.vsheet,.plwrap,#p3wHost .p3wsheet,.p3wsheet');
const scope=sheetOpen||document.body;
const clipRect=e=>{let r=e.getBoundingClientRect();if(r.width<2||r.height<2)return null;for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const ps=getComputedStyle(p);if(/(hidden|auto|scroll|clip)/.test(ps.overflowX+ps.overflowY)){const q=p.getBoundingClientRect();const L=Math.max(r.left,q.left),T=Math.max(r.top,q.top),R=Math.min(r.right,q.right),B=Math.min(r.bottom,q.bottom);if(R-L<2||B-T<2)return null;r={left:L,top:T,right:R,bottom:B,width:R-L,height:B-T}}}return r};
const ownText=e=>[...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim().length>1);
const all=[...scope.querySelectorAll('*')].filter(e=>!e.closest('svg')&&!(e.closest('svg')));
const vis=all.filter(e=>!hidden(e)&&(sheetOpen||!inFixed(e)));
// 1 overlap
const T=vis.filter(e=>ownText(e)||e.tagName==='BUTTON').map(e=>[e,clipRect(e)]).filter(x=>x[1]&&x[1].bottom>-50&&x[1].top<innerHeight*8);
const unit=s=>/^(min|kg|\/km|s|m|h|%|bpm)$/.test(s.trim());
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const[a,ra]=T[i],[b,rb]=T[j];if(a.contains(b)||b.contains(a))continue;const w=Math.min(ra.right,rb.right)-Math.max(ra.left,rb.left),h=Math.min(ra.bottom,rb.bottom)-Math.max(ra.top,rb.top);
 if(w>6&&h>6){const an=a.closest('button,a,label'),bn=b.closest('button,a,label');if(an&&an===bn)continue;if(unit(a.textContent)||unit(b.textContent))continue;add('overlap',short(a)+' <> '+short(b))}}
// 2 cut off: text clipped by its own box
vis.filter(ownText).forEach(e=>{const cs=getComputedStyle(e);const clips=/(hidden|clip)/.test(cs.overflowX+cs.overflowY)||cs.textOverflow==='ellipsis';if(!clips)return;
 if(parseFloat(cs.fontSize)<3||e.clientWidth<12)return;if(e.scrollWidth>e.clientWidth+2)add('cut off',short(e));else if(cs.whiteSpace!=='nowrap'&&e.scrollHeight>e.clientHeight+3&&e.clientHeight>0&&/(hidden|clip)/.test(cs.overflowY))add('cut off (height)',short(e))});
// 3 off the edge
if(document.documentElement.scrollWidth>W+2)add('off the edge','page is '+document.documentElement.scrollWidth+'px wide on a '+W+'px screen');
vis.filter(e=>ownText(e)||/^(BUTTON|IMG|INPUT|SELECT|TEXTAREA)$/.test(e.tagName)).forEach(e=>{const r=e.getBoundingClientRect();if(r.width<2)return;
 for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const ps=getComputedStyle(p);if(/(auto|scroll|hidden|clip)/.test(ps.overflowX))return}
 if(r.right>W+2||r.left<-2)add('off the edge',short(e))});
// 4 contrast
const __cv=document.createElement('canvas');__cv.width=__cv.height=1;const __cx=__cv.getContext('2d',{willReadFrequently:true});const __rc={};
const rgb=s=>{if(!s||s==='none'||s==='transparent')return s==='transparent'?[0,0,0,0]:null;if(__rc[s])return __rc[s];if(/^rgba?\(/.test(s)){const m=s.match(/[\d.]+/g).map(Number);return __rc[s]=m}__cx.clearRect(0,0,1,1);__cx.fillStyle='#000';__cx.fillStyle=s;__cx.fillRect(0,0,1,1);const d=__cx.getImageData(0,0,1,1).data;return __rc[s]=[d[0],d[1],d[2],d[3]/255]};
const lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const bgOf=e=>{for(let p=e;p;p=p.parentElement){const cs=getComputedStyle(p);if(cs.backgroundImage&&cs.backgroundImage!=='none')return null;const c=rgb(cs.backgroundColor);if(c&&(c.length<4||c[3]>.6))return c}return rgb(getComputedStyle(document.body).backgroundColor)||[255,255,255]};
vis.filter(ownText).forEach(e=>{const cs=getComputedStyle(e);const fg=rgb(cs.color);if(!fg||(fg.length>3&&fg[3]<.5))return;const bg=bgOf(e);if(!bg)return;const L1=lum(fg),L2=lum(bg);const r=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
 if(r<3)add('low contrast',short(e)+' ('+r.toFixed(1)+':1)')});
// 5 main buttons are style B: no solid black, solid white or solid colour wide buttons
vis.filter(e=>e.tagName==='BUTTON').forEach(e=>{const r=e.getBoundingClientRect();if(r.width<140||r.height<38)return;const cs=getComputedStyle(e);if(cs.backgroundImage!=='none')return;const c=rgb(cs.backgroundColor);if(!c||(c.length>3&&c[3]<.6))return;
 const L=.3*c[0]+.59*c[1]+.11*c[2],sat=Math.max(...c.slice(0,3))-Math.min(...c.slice(0,3));if(e.getAttribute('aria-pressed')==='true')return;
 if((look==='keellight'&&L<45)||(look==='keel'&&L>225)||sat>110)add('button not style B',short(e))});
// 6 rings use the Keel gradient
[...scope.querySelectorAll('svg circle')].forEach(c=>{const sv=c.closest('svg');if(!sv||hidden(sv))return;const r=sv.getBoundingClientRect();if(r.width<40)return;const da=c.getAttribute('stroke-dasharray')||getComputedStyle(c).strokeDasharray;if(!da||da==='none')return;
 if(sv.closest('.mring'))return; // Darren, 7 Dec: protein, carbs and fat keep their own colours
 const st=getComputedStyle(c).stroke;if(st&&!/url\(/.test(st)&&st!=='none'){const rg=rgb(st);if(rg&&(Math.max(...rg.slice(0,3))-Math.min(...rg.slice(0,3)))>40)add('ring not gradient',short(sv.closest('button,section,article,div')||sv))}});
// 7 picks are blue with a tick: a pressed pick shouldn't be solid black or white
// fix 124: a one-of-a-few switch (every sibling a pressable button, one pressed) is a switch: DESIGN.md says switches have a solid pick, so only picks outside switches must be blue
const isSwitch=e=>{const p=e.parentElement;if(!p)return false;const k=[...p.children].filter(c=>!hidden(c));return k.length>=2&&k.length<=7&&k.every(c=>(c.tagName==='BUTTON'&&c.hasAttribute('aria-pressed'))||c.tagName==='LABEL')&&k.filter(c=>c.getAttribute('aria-pressed')==='true').length===1};
vis.filter(e=>e.getAttribute&&e.getAttribute('aria-pressed')==='true'&&e.tagName==='BUTTON'&&!isSwitch(e)&&!e.closest('nav,.p3navc,.subtabs,.p1nav,.seg2,[role=tablist]')).forEach(e=>{const c=rgb(getComputedStyle(e).backgroundColor);if(!c||(c.length>3&&c[3]<.6))return;const L=.3*c[0]+.59*c[1]+.11*c[2];
 if((look==='keellight'&&L<45)||(look==='keel'&&L>225))add('pick not blue',short(e))});
return [...new Set(out)];})()
