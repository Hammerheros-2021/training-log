# Fix 133: the Food card says what kind of day it is; a real session during the back-from-sick week gets training-day food
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
SICK="""(()=>{const t=todayDate();for(let i=1;i<=8;i++){const k=iso(addD(t,-i));days[k]=days[k]||{date:k};days[k].sick={lvl:2,types:['cold']};if(i===1)days[k].sick.better=true;delete logs[k]}const k=iso(t);delete logs[k];if(days[k]){delete days[k].sick;delete days[k].extras}return [kwRamp(k)&&kwRamp(k).pct]})()"""
with browser() as b:
    for look in LOOKS:
        for did in (False,True,'easy'):
            a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look);r=a.ev(SICK)
            if did:a.ev("(()=>{const k=iso(todayDate());logs[k]={date:k,status:'done',type:'%s',slot:'%s',rpe:%d,dur:45};return 1})()"%(('E','E',4) if did=='easy' else ('S','S',7)))
            goto(a,'#food','');a.wait(800);a.ev("(()=>{const k=iso(todayDate());if(days[k])delete days[k].sick;render();return 1})()");a.wait(1200)
            line=a.js("(document.querySelector('.kqfdt')||{innerText:'MISSING'}).innerText")
            ct=a.ev("(()=>nutTarget('carbs',dayTypeFor(iso(todayDate()))).t)()")
            want={False:100,True:150,'easy':125}[did]
            ok(ct==want,f'{look}: ramp {r} session {did}: carbs target {ct} (want {want}) | {line}')
            ok(('Training day' in line) if did is True else ('Light training day' in line) if did=='easy' else ('easy week after being sick' in line),f'{look}: day line says why: {line}')
            if OUT:
                a.js("document.querySelector('.kqfdt').scrollIntoView({block:'center'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/food_{look}_{did}.png')
            ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
