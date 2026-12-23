# Fix 64: one-tap Done as planned really saves, the log form stays open, month bars, the 16-week grid, Food's top card,
# Patterns drawn once, and one careful answer for a niggle from the lower back down. Run: python3 tools/qa/batch64.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
T='iso(todayDate())'
with browser() as b:
    a=App(b,360,780,stub='sbstub_db.js',clock='2026-12-07T18:00:00').open();a.ev(SAMPLE)
    a.ev("(()=>{const g=Storage.prototype.getItem;Storage.prototype.getItem=function(x){if(String(x).startsWith('kqnigon:')&&g.call(this,'__nodef')!=='1'&&g.call(this,'kqnigsaid:'+String(x).slice(8))!=='1')return '1';return g.call(this,x)};return 1})()")  # Stage B: these checks test the swaps once you've said yes
    a.ev(f"(()=>{{delete logs[{T}];if(days[{T}])days[{T}].niggles=[];return 1}})()")
    goto(a,'#training',"tView='today';sel=todayDate();sDraft=null;");a.pg.click('[data-kqlog]');a.pg.click('[data-kqlm="chg"]');a.wait(200);a.pg.click('[data-kqls="partial"]');a.wait(300)
    ok(a.ev("!document.querySelector('#logForm').classList.contains('kqhide')"),'log form stays open after picking Part of it');a.pg.click('[data-kqlm="plan"]');a.wait(300)
    a.pg.click('[data-p3dap]');a.wait(1200)
    ok(a.ev("(localStorage.getItem('__kqdb')||'').includes('planRpe')"),'Done as planned is in the database')
    ok(a.ev(f"logs[{T}].status==='done'&&logs[{T}].rpe===null&&sRPE(logs[{T}])>0"),'no made-up effort rating, and the session still counts')
    ok(a.ev("!!document.querySelector('[data-kqeff]')"),'effort slider offered after')
    a.ev(f"(()=>{{delete logs[{T}];window.__s=logsCol.doc;logsCol.doc=()=>({{set:async()=>{{throw new Error('offline')}}}});return 1}})()")
    goto(a,'#training',"tView='today';sel=todayDate();sDraft=null;");a.pg.click('[data-kqlog]');a.pg.click('[data-p3dap]');a.wait(800)
    ok(a.ev(f"!logs[{T}]"),'a failed save is not shown as done');a.ev("(()=>{logsCol.doc=window.__s;return 1})()")
    goto(a,'#training',"tView='today';sel=addD(todayDate(),1);sDraft=null;");ok(not a.ev("!!document.querySelector('[data-kqlog]')"),'no Log it on a future day')
    goto(a,'#training',"tView='month';");ok(a.ev("[...document.querySelectorAll('.p3mc .kqbar:not(.rest)')].filter(x=>x.offsetHeight>=4).length>15"),'month shows its colour bars')
    goto(a,'#training',"tView='plan';P3WK.sel=iso(todayDate());");a.wait(300)
    ok(a.ev("(()=>{const w=document.querySelector('main .kqwk');return !!w&&w.querySelectorAll('.kqwkr').length===7&&w.getBoundingClientRect().right<=innerWidth})()"),'Week shows all 7 days in one card (fix 95; Every day replaced by Month)')
    goto(a,'#food',"fView='today';sel=todayDate();")
    for id,other in (('vit','details[data-ms="p1supp"]'),('sup','details.wu')):
        a.pg.click(f'[data-p3ft="{id}"]');a.wait(400);ok(a.ev("document.querySelector('.kqfb').offsetHeight>50&&document.querySelector('.p3ftiles').offsetHeight>10"),id+': top card stays')
        ok(a.ev(f"[...document.querySelectorAll('#app {other}')].every(x=>!x.offsetHeight)"),id+': only its own panel shows')
    a.ev("(()=>{location.hash='#dashboard';return 1})()");a.wait(300);ok(a.ev("P3FT.open==='tot'"),'Food opens on Totals again')
    a.ev(EMPTY);a.ev("(()=>{for(let i=0;i<5;i++){const k=iso(addD(todayDate(),-i));days[k]={date:k,bed:'23:00',wake:'07:00',sleepQ:4,energy:4,mood:4}}return 1})()")
    goto(a,'#reports',"pView='patterns';");a.pg.clock.run_for(3000);a.wait(1500);ok(a.ev("document.querySelectorAll('.kqtiles').length")==1,'Niggle-free card drawn once for a new user')
    for area in ['Hamstring','Groin / adductor','Quad','Calf / Achilles','Knee','Ankle','Foot','Hip / glute','Lower back']:
        r=a.ev("""(()=>{const out=[];for(let i=0;i<112;i++){const d=addD(START,i),k=iso(d),p=planFor(d);if(!p)continue;days={[k]:{date:k,niggles:[{area:'%s',pain:3}]}};logs={};
          if(p.type==='S'){const w=p3PlanWorkout(k);w.programme.plan.weeks[0].days[0].items.forEach(it=>{const n=w.exercises.find(e=>e.id===it.ex).name;if(/accel|sprint|pogo|hop|bound/i.test(n)||/%%/.test(it.note||'')||(/deadlift/i.test(n)&&it.load!=='RPE 6'))out.push(k+' '+n+' '+it.load+' '+it.note)})}
          if(p.type==='T'||p.type==='X'){const sf=sessionForm;sessionForm=()=>'';const pv=todayDate()>d;let h='';try{h=kqCarefulRun(sessionHTML(d,p),p)}finally{sessionForm=sf}if(/sprint|5-0-5|curved|threshold reps|time trial|build-up/i.test(h.slice(h.indexOf('class="sbody"'))))out.push(k+' '+p.type+' still fast')}}return out})()"""%area)
        ok(not r,f'{area}: no sprints, jumps or heavy deadlifts in all 16 weeks '+str(r[:2] if r else ''))
    ok(not a.errors,'no page errors '+str(a.errors[:2]));a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
