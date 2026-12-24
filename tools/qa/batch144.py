# Fix 144 (the 23 Dec review batch): passed bedtime, protein at 100%, and the ten repeats
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
CLOCK=__import__('re').compile(r'\b(in bed by|bed by|lights out by|wind down at)\s+\d\d:\d\d',2)
def fresh(b,tm,look='keel',w=360,day='2026-12-23'):
    a=App(b,w,800,clock=f'{day}T{tm}:00').open();a.ev(SAMPLE);set_look(a,look);return a
def host(a):return a.js("(document.querySelector('#p1Host')||{innerText:''}).innerText")
def bedtexts(a):
    out={}
    goto(a,'#dashboard','');a.wait(500);out['today']=a.js("document.querySelector('main').innerText")
    a.ev("(()=>{document.querySelector('.pmMsg').click();return 1})()");a.wait(300);out['koach']=host(a);a.ev("(()=>{p1Sheet(null);return 1})()")
    a.ev("(()=>{document.querySelector('.p9hero').click();return 1})()");a.wait(300);out['keel sheet']=host(a);a.ev("(()=>{p1Sheet(null);return 1})()")
    a.ev("(()=>{document.querySelector('[data-p3ring=sleep]').click();return 1})()");a.wait(300);out['sleep sheet']=host(a);a.ev("(()=>{p1Sheet(null);return 1})()")
    goto(a,'#reports',"pView='patterns';");a.wait(400);out['patterns']=a.js("document.querySelector('main .pmMsg').innerText");return out
with browser() as b:
    # 1. bedtime
    for tm,late in (('20:30',False),('23:30',True)):
        a=fresh(b,tm);t=bedtexts(a);bed=a.ev("fmtT(p8BedTarget())")
        ok(a.ev("k144Late()")==late,f'{tm}: bedtime {bed} counts as {"passed" if late else "still to come"}')
        if late:
            for n,x in t.items():ok(not CLOCK.search(x),f'{tm} {n}: no passed bedtime {CLOCK.findall(x)[:1]}')
            for n in('keel sheet','sleep sheet','patterns'):ok('ed as soon as you can' in t[n],f'{tm} {n}: says bed as soon as you can')
        else:ok(any(bed in x for x in t.values()),f'{tm}: the bedtime {bed} still shows before it passes')
        ok(not a.errors,f'{tm}: no errors {a.errors[:1]}');a.close()
    a=fresh(b,'00:40',day='2026-12-24');ok(a.ev("k144Late()"),'00:40: still counts as passed after midnight');a.close()
    a=fresh(b,'09:00');ok(not a.ev("k144Late()"),'09:00: a new day, not late');a.close()
    # 2. protein: 100% or not a hit
    a=fresh(b,'20:55')
    for p,hit in ((.92,False),(.99,False),(1,True),(1.2,True)):
        r=a.ev("(()=>{const k=iso(todayDate());const T=nutTarget('protein',dayTypeFor(k)).t;days[k]=days[k]||{date:k};days[k].food=[{id:'q',name:'x',kcal:2500,protein:Math.ceil(T*%s),carbs:100,fat:100,at:'12:00',meal:'Lunch'}];return k140Food(k).m[0].inb})()"%p)
        ok(r==hit,f'protein at {int(p*100)}% is {"a hit" if hit else "not a hit"}')
    a.ev("(()=>{document.body.insertAdjacentHTML('beforeend','<button data-howcalc id=zz></button>');document.getElementById('zz').click();return 1})()");a.wait(300);ok('90%' not in host(a) and 'full target' in host(a),'food i sheet gives the 100% rule');a.close()
    # 3. the repeats, both looks
    for look in LOOKS:
        for w in (360,390):
            a=fresh(b,'20:55',look,w);T=f'{look} {w}'
            goto(a,'#dashboard','');a.wait(400);ok(a.js("document.querySelector('.p9dk').getAttribute('clip-path')==='url(#p9ab)'"),f'{T}: dark digits stop at the water')
            a.js("document.querySelector('[data-pmplus]').click()");a.wait(400)
            ok(a.js("(()=>{const x=[...document.querySelectorAll('.k101lg .pmLt')];return x.length===4&&new Set(x.map(e=>Math.round(e.getBoundingClientRect().height))).size===1&&x.every(e=>{const l=e.querySelector('b');return l.scrollWidth<=l.clientWidth+1&&l.getBoundingClientRect().height<24&&l.getBoundingClientRect().right<=e.getBoundingClientRect().right})})()"),f'{T}: log row, four matching tiles, no wrap');a.ev("(()=>{p1Sheet(null);return 1})()")
            a.ev("(()=>{P3SKQ={types:[],sev:'mild',meds:[]};p3SickSheet();return 1})()");a.wait(250)
            ok(a.js("(()=>{const c=getComputedStyle(document.querySelector('[data-p3sksave]'));return c.backgroundImage==='none'&&c.borderTopWidth==='0px'})()"),f'{T}: no greyed-out button on Unwell')
            a.js("document.querySelector('[data-p3skt]').click()");a.wait(250);ok(a.js("(()=>{const e=document.querySelector('[data-p3sksave]');return !e.disabled&&getComputedStyle(e).borderTopWidth!=='0px'})()"),f'{T}: Save is a real button once something is picked');a.ev("(()=>{p1Sheet(null);return 1})()")
            goto(a,'#training',"tView='month';");a.wait(300);k=a.js("document.querySelector('.kqleg').innerText");bars=a.js("new Set([...document.querySelectorAll('.p3month .kqbar:not(.rest)')].map(e=>e.getAttribute('style'))).size")
            ok(('Team' in k)==bool(a.js("document.querySelectorAll('.p3month .kqsc').length")) and a.js("document.querySelectorAll('.kqleg i:not(.sc)').length")==bars,f'{T}: month key matches the month ({bars} kinds)')
            for v in('plan','month'):
                goto(a,'#training',f"tView='{v}';");a.wait(200);ok(a.js("!!document.querySelector('#p1hdr .p1hm')"),f'{T}: date pill on {v}')
            a.js("document.querySelector('[data-k144today]').click()");a.wait(300);ok(a.ev("tView==='today'&&iso(sel)===iso(todayDate())"),f'{T}: the pill opens today')
            goto(a,'#training',"tView='today';sel=addD(todayDate(),2);");a.wait(200);ok(a.js("document.querySelector('#goToday').textContent")=='Today' and a.js("(()=>{const r=[...document.querySelectorAll('#p1hdr button')].map(e=>e.getBoundingClientRect());const l=document.querySelector('.kwm').getBoundingClientRect();return r[0].left>=l.right-2&&r[0].right<=r[1].left&&r[1].right<=innerWidth})()"),f'{T}: way back says Today and fits')
            a.js("document.querySelector('#goToday').click()");a.wait(200);ok(a.ev("iso(sel)===iso(todayDate())"),f'{T}: Today goes back to today')
            a.ev(SHEETS[8][1]);a.wait(300);ov=host(a);a.ev(SHEETS[9][1].replace("==='A1'","==='B1'"));a.wait(300);st=host(a)
            ok('Split squat, back foot up' in ov and 'Split squat, back foot up' in st and 'Rear-foot' not in ov+st and 'RFE' not in ov+st and 'Nordic hamstring' not in ov+st,f'{T}: one name for each exercise')
            ok(a.js("[...document.querySelectorAll('.kqblk > span')].every(e=>e.scrollWidth<=e.clientWidth+1)"),f'{T}: B1 and B2 names not cut off');a.ev("(()=>{p1Sheet(null);return 1})()")
            goto(a,'#food',"fView='today';");a.wait(400)
            ok(a.js("(()=>{const d=document.querySelector('main .p4fdr').getBoundingClientRect(),m=document.querySelector('main .p1meals').getBoundingClientRect();return d.bottom<=m.top})()"),f'{T}: Drinks above the meals')
            ok(a.js("(()=>{const t=document.querySelector('.kqfdt'),c=t.closest('article').getBoundingClientRect();return parseFloat(getComputedStyle(t).paddingLeft)>=14&&t.getBoundingClientRect().right<=c.right+1})()"),f'{T}: day type line is inset')
            a.js("document.querySelector('.p4fdr .p7bar').click()");a.wait(200);ok(a.js("(()=>{const e=document.querySelector('.p4fdr .p4else'),s=e.querySelector('small');return e.getBoundingClientRect().width>innerWidth*.7&&s.scrollWidth<=s.clientWidth+1})()"),f'{T}: Add a drink is full width')
            goto(a,'#mobility','');a.js("document.querySelector('button.primary[data-mstart],[data-mstart]').click()");a.wait(300)
            C="(()=>{const v=[...document.querySelectorAll('.plctl button')].filter(e=>getComputedStyle(e).visibility!=='hidden').map(e=>e.getBoundingClientRect());const l=Math.min(...v.map(r=>r.left)),r=Math.max(...v.map(r=>r.right));return Math.abs((l+r)/2-innerWidth/2)<2&&l>=0&&r<=innerWidth&&new Set(v.map(r=>Math.round((r.top+r.bottom)/2))).size===1&&v.length})()"
            n=a.js(C);ok(n==3,f'{T}: follow-along, one centred row ({n})')
            a.js("document.querySelector('[data-kqplnow]').click()");a.wait(300);n=a.js(C);ok(n==2,f'{T}: during the hold, Pause and Skip centred ({n})')
            a.ev("(()=>{pl.i=2;pl.phase='ready';pl.left=8;drawPlayer();return 1})()");n=a.js(C);ok(n==4,f'{T}: with Back it still fits on one row ({n})')
            ok(not a.errors,f'{T}: no errors {a.errors[:1]}');a.close()
            a=fresh(b,'20:55',look,w);goto(a,'#profile','');a.js("[...document.querySelectorAll('main button,main summary')].find(e=>/Your goals/.test(e.textContent)).click()");a.wait(400)
            t=a.js("document.body.innerText");import re;m=re.search(r'about ([\d,]+) kcal on active days and ([\d,]+) on rest',t);ok(bool(m) and all(',' in x for x in m.groups()),f'{T}: goals show {m.groups() if m else None}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
