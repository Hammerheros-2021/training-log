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
    c=lambda h,d:a.pg.click(f'[data-kqtn="ci-sleep"][data-h="{h}"][data-d="{d}"]')
    c('a','5');c('b','-5');ok(a.ev("P1.ci.bed+' '+P1.ci.wake")=='23:40 06:45','− and + land on the next 5 minutes')
    tick=lambda:a.ev("[...document.querySelectorAll('[data-p3tmb=cif-phone] .p3tmbk span')].pop().textContent")
    t0=tick();[c('a','5') for _ in range(5)];ok(t0=='23' and tick()=='00','phone away hours follow bedtime straight away')
    [c('a','-5') for _ in range(24)];lo=a.ev("P1.ci.screenOff");[c('a','5') for _ in range(24)];ok(lo<='22:05' and a.ev("P1.ci.screenOff")=='22:30','phone away never passes bedtime, and comes back '+lo)
    bx=a.pg.locator('[data-p3tmb="ci-sleep"] [data-h="b"].p3tmbh');bx.scroll_into_view_if_needed();r=bx.bounding_box();w0=a.ev("P1.ci.wake");a.pg.mouse.move(r['x']+32,r['y']+20);a.pg.mouse.down();a.pg.mouse.up();ok(a.ev("P1.ci.wake")==w0,'touching the edge of the sun does not move it')
    a.pg.mouse.move(r['x']+20,r['y']+20);a.pg.mouse.down();a.pg.mouse.move(r['x']+50,r['y']+20,steps=5);a.pg.mouse.up();ok(a.ev("P1.ci.wake")>w0,'dragging still works')
    a.pg.click('[data-kqlat="30"]');a.wait(200);ok(a.ev("+P1.ci.latency")==30,'Took a while is kept')
    a.ev(f"(()=>{{logs[{T}]={{date:{T},status:'done',dur:45}};p1CiDraw();return 1}})()");ok('Well done' in a.ev("document.querySelector('.kqcis').textContent"),'session logged: well done')
    ok(not a.errors,'no page errors '+str(a.errors[:2]));a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
