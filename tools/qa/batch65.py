# Fix 65: Log it (As planned, Changed, Missed), exact sleep times, phone away follows bedtime, Koach's line about the session.
# Run: python3 tools/qa/batch65.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
T='iso(todayDate())'
with browser() as b:
    a=App(b,360,780,stub='sbstub_db.js',clock='2026-12-07T18:00:00').open();a.ev(SAMPLE)
    reset=f"(()=>{{delete logs[{T}];days[{T}].niggles=[];days[{T}].sfb=1;return 1}})()";a.ev(reset)
    go=lambda:(a.ev("(()=>{p1Sheet(null);P1.ci=null;return 1})()"),goto(a,'#training',"tView='today';sel=todayDate();sDraft=null;sDirty=false;"),a.pg.click('[data-kqlog]'),a.wait(200))
    go();ok(a.ev("document.querySelectorAll('#logForm .kwh').length")==0,'no scroll wheels in Log it');ok(a.ev("document.querySelectorAll('#logForm .primary').length")==1,'one main button')
    a.pg.click('[data-kqlm="chg"]');a.wait(200);a.pg.click('[data-kqnud="f-dur"][data-d="-5"]');a.pg.click('[data-kqnud="f-dur"][data-d="-5"]');a.pg.click('[data-kqnud="f-tb"][data-d="2.5"]');a.pg.fill('#f-notes','short one');a.pg.click('[data-kqls="partial"]');a.wait(200)
    ok(a.ev("document.querySelector('[data-kqnv=f-dur]').textContent")=='50','minutes kept after a redraw')
    a.pg.click('#logForm [type=submit]');a.wait(900);l=a.ev(f"logs[{T}]")
    ok(l and l['status']=='partial' and l['dur']==50 and l['rpe'] is None and l['tb'] and l['notes']=='short one','Changed saves what was set and no made-up effort '+str(l and [l.get(x) for x in ('status','dur','rpe','tb','notes')]))
    ok(a.ev(f"sRPE(logs[{T}])>0"),'and it still counts')
    a.ev(reset);go();a.pg.click('[data-kqlm="miss"]');a.wait(200);a.pg.click('#logForm [type=submit]');a.wait(900);ok(a.ev(f"logs[{T}].status==='missed'&&!sRPE(logs[{T}])"),'Missed saves, with no load')
    # every kind of session opens all three
    for ty in 'ETXH':
        r=a.ev("(()=>{const d=[...Array(60)].map((_,i)=>addD(todayDate(),-i)).find(d=>{const p=planFor(d);return p&&p.type==='%s'&&!p.pre});if(!d)return 'none';delete logs[iso(d)];const pl=planFor(d);sDraft=blankLog(iso(d));return ['plan','chg','miss'].map(m=>{KQLM={k:iso(d),m};return sessionForm(d,pl).includes('class=\"primary\"')}).every(Boolean)})()"%ty);ok(r is True,ty+': all three choices draw')
    # check-in
    a.ev(f"(()=>{{sDraft=null;days[{T}].bed='23:39';days[{T}].wake='06:46';days[{T}].screenOff='22:30';delete logs[{T}];return 1}})()");goto(a,'#dashboard','');a.ev("(()=>{p1CiOpen();return 1})()");a.wait(500)
    ok(a.ev("P1.ci.bed+P1.ci.wake")=='23:3906:46','opening the check-in keeps the logged minutes')
    ok(not a.ev("/Today looks like|Yes, doing it/.test(document.querySelector('#p1Host').textContent)"),'no Today looks like, no session question');ok(a.ev("/today\\./i.test(document.querySelector('.kqcis b').textContent)"),'Koach nudges the session')
    ok(a.ev("document.querySelectorAll('#p1Host .kqnud').length")==0,'no extra buttons on the time bars')
    def drag(h,dx,stepms,n,bar='ci-sleep'):  # a finger with real timing
        a.ev(f"(()=>{{document.querySelector('[data-p3tmb=\"{bar}\"]').scrollIntoView({{block:'center'}});return 1}})()");r=a.pg.locator(f'[data-p3tmb="{bar}"] .p3tmbh[data-h="{h}"]').bounding_box();x,y=r['x']+20,r['y']+20
        a.ev(f"""(()=>{{const t=document.querySelector('[data-p3tmb="{bar}"] .p3tmbh[data-h="{h}"]');const f=(k,x,ts)=>{{const e=new PointerEvent(k,{{clientX:x,clientY:{y},bubbles:true,cancelable:true,pointerId:1}});Object.defineProperty(e,'timeStamp',{{value:ts}});t.dispatchEvent(e)}};f('pointerdown',{x},1000);const s=Math.sign({dx})*3;f('pointermove',{x}+s,1010);for(let i=1;i<={n};i++)f('pointermove',{x}+s+{dx}*i/{n},1010+i*{stepms});window.__big=document.querySelector('[data-p3tmb="ci-sleep"]').dataset.on||'';f('pointerup',{x}+s+{dx},9e4);return 1}})()""")
    m=lambda f:a.ev(f"(()=>{{const [h,q]=P1.ci.{f}.split(':').map(Number);return (h<12?h+24:h)*60+q}})()")
    w0=m('wake');drag('b',6,50,6);d=m('wake')-w0;ok(0<d<=10,f'slow drag: 6 px moves {d} min, so every 5 minutes can be hit');ok(a.ev('window.__big')=='b','the time you are moving is lit up')
    ok(a.ev("(()=>{const q=[...document.querySelectorAll('.kqslbed>div')].map(x=>x.getBoundingClientRect());return q.length===3&&Math.abs(q[0].bottom-q[2].bottom)<2&&q[0].right<=q[1].left+1&&q[1].right<=q[2].left+1&&!/NaN/.test(document.querySelector('#p1Host').textContent)&&document.querySelector('[data-kqend=b] b').textContent===P1.ci.wake&&/ h/.test(document.querySelector('.kqslmid').textContent)})()"),'In bed, Slept and Woke sit side by side and read right after a drag')
    w0=m('wake');drag('b',40,12,8);d=m('wake')-w0;ok(d>=90,f'fast drag: 40 px moves {d} min')
    tick=lambda:a.ev("[...document.querySelectorAll('[data-p3tmb=cif-phone] .p3tmbk span')].pop().textContent")
    t0=tick();drag('a',20,10,5);ok(t0=='23' and tick()!='23','phone away hours follow bedtime straight away')
    drag('a',-70,10,10);lo=a.ev("P1.ci.screenOff");ok(lo<=a.ev("P1.ci.bed") and lo<'22:30','phone away never passes bedtime '+lo);drag('a',70,10,10);ok(a.ev("P1.ci.screenOff")=='22:30','and comes back')
    w0=m('wake');r=a.pg.locator('[data-p3tmb="ci-sleep"] .p3tmbh[data-h="b"]').bounding_box();a.pg.mouse.move(r['x']+32,r['y']+20);a.pg.mouse.down();a.pg.mouse.up();ok(m('wake')==w0,'touching the edge of the sun does not move it')
    for v,w in (('1',1),('2',2),('0',0)):
        a.pg.click(f'#p1Host [data-kqwk="{v}"]');a.wait(200);ok(a.ev("P1.ci.wakes")==w and a.ev(f"document.querySelector('#p1Host [data-kqwk=\"{v}\"]').getAttribute('aria-pressed')")=='true','Woke in the night: tap '+v+' is picked')
    a.pg.click('[data-kqlat="30"]');a.wait(200);ok(a.ev("+P1.ci.latency")==30,'Took a while is kept')
    a.ev(f"(()=>{{logs[{T}]={{date:{T},status:'done',dur:45}};p1CiDraw();return 1}})()");ok('Well done' in a.ev("document.querySelector('.kqcis').textContent"),'session logged: well done')
    ok(not a.errors,'no page errors '+str(a.errors[:2]));a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
