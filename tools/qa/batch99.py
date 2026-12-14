# Batch 99 (13 Dec review): no lift starts at 0 kg once it's been lifted before, one bedtime, one weekly Charge, one set of hours, protein only "covered" at target, Today fills the screen, My food has one back arrow and three add buttons. Run: python3 tools/qa/batch99.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    a=App(b,360,800).open();a.ev(SAMPLE)
    kg=a.ev("""(()=>{let d=todayDate();for(let i=0;i<21;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre){p3PWOpen(iso(x));return P3W.items.map((it,i)=>{let k;try{k=kqKind(i)}catch(e){k=''}return [it.ex,k,(P3W.sets[i]||[]).map(s=>+s.kg||0),!!kqLastKg(it.ex)||!!k99LogKg(it.ex)]})}}return []})()""")
    ok(len(kg)>0,'found a strength session')
    for ex,k,sets,had in kg:
        if k=='weight' and had: ok(all(s>0 for s in sets),f'{ex} starts at the last weight lifted, not 0 kg')
    ok(any(ex.endswith('trap-bar-deadlift') and sets and sets[0]>0 for ex,k,sets,had in kg),'trap-bar deadlift starts above 0 kg')
    ok(a.ev("(()=>{const k=iso(todayDate());return fmtT(p8BedTarget())===p2Sleep(k).bed})()"),'Keel row bedtime matches the Sleep sheet')
    ok(a.ev("(()=>{const k=iso(todayDate());const w=p8Week(k);const r=[];for(let i=0;i<7;i++){const x=readiness(D()[iso(addD(todayDate(),-i))]);if(x!=null)r.push(x)}return !w||w.ar===Math.round(r.reduce((a,x)=>a+x,0)/r.length)})()"),'weekly Charge is the Progress figure')
    ok(a.ev("(()=>{const yk=iso(addD(todayDate(),-1));const d=D()[yk]||{};const t=k99DayTot(d);return d.familyHrs==null||+d.familyHrs===(t.family||0)})()"),'Family hours: Yesterday row matches the saved figure')
    goto(a,'#dashboard','');a.wait(300)
    gap=a.js("(()=>{const t=document.querySelector('main .p3tiles');let el=document.elementFromPoint(innerWidth/2-90,innerHeight-20);while(el&&el.parentElement&&getComputedStyle(el).position!=='fixed')el=el.parentElement;return el.getBoundingClientRect().top-t.getBoundingClientRect().bottom})()")
    ok(gap is not None and gap<60,f'Today: tiles sit near the bottom bar (gap {gap:.0f}px)')
    goto(a,'#food',"fView='kitchen';");a.wait(300)
    ok(a.js("document.querySelectorAll('main .pmSub.kqbackp').length")==0,'My food: one back arrow')
    ok(a.js("document.querySelectorAll('main .p3ka > *').length")==3,'My food: camera, mic and type')
    ok(not a.errors,'no page errors '+str(a.errors[:2]))
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
