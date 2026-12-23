# Fix 140: Today's Food tile shows how many of protein, carbs and fat are on target (+/-10%) with a two-word note, in plain colour
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
# light day: targets 178 / 125 / 188
CASES=[('darren','20:55',186,135,184,3372,'3/3 On target'),('carbs_high','20:55',180,160,180,3300,'2/3 Carbs high'),('protein_low','20:55',120,120,180,2800,'2/3 Protein low'),('midday','13:00',90,60,80,1300,'0/3 Keep going')]
with browser() as b:
    for look in LOOKS:
        for name,tm,p,c,f,kc,want in CASES:
            a=App(b,390,844,clock=f'2026-12-23T{tm}:00').open();a.ev(SAMPLE);set_look(a,look)
            a.ev("""(()=>{const k=iso(todayDate());logs[k]={date:k,status:'done',type:'E',slot:'E',rpe:4,dur:45};days[k]=days[k]||{date:k};days[k].food=[{id:'q1',name:'Day so far',kcal:%d,protein:%d,carbs:%d,fat:%d,t:'12:00',meal:'lunch'}];return 1})()"""%(kc,p,c,f))
            goto(a,'#dashboard','');a.wait(1500)
            dt=a.ev("(()=>dayTypeFor(iso(todayDate())))()")
            w=a.js("(()=>{const m=document.querySelector('.pmMini[data-p3ring=food]');return m?m.querySelector('.num').textContent+' '+(m.querySelector('.kqtn')||{textContent:''}).textContent:'MISSING'})()")
            bars=a.js("(()=>{const n=document.querySelector('.pmMini[data-p3ring=food] .num'),r=document.querySelector('.pmMini[data-p3ring=sleep] .num');return getComputedStyle(n).color===getComputedStyle(r).color?3:0})()")
            ok(w==want,f'{look} {name}: day {dt}, tile says "{w}" (want "{want}"), plain colour {bars==3}')
            ok(bars==3,f'{look} {name}: figure same colour as Sleep')
            ov=a.js("(()=>{const m=document.querySelector('.pmMini[data-p3ring=food]');return m.scrollHeight>m.clientHeight+1||[...m.querySelectorAll('.num,.kqtn')].some(e=>e.scrollWidth>e.clientWidth+1)})()")
            ok(not ov,f'{look} {name}: nothing clipped in the tile')
            if OUT:
                a.js("document.querySelector('.pmMinis').scrollIntoView({block:'center'})");a.wait(300)
                r=a.js("(()=>{const r=document.querySelector('.pmMinis').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
                a.pg.screenshot(path=f'{OUT}/tile_{look}_{name}.png',clip={'x':0,'y':max(0,r[1]-12),'width':390,'height':r[3]+24})
            ok(not a.errors,f'{look} {name}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
