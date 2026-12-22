# Fix 130: closing a strength session never loses it; all sets done shows Finish and save, not "Carry on, 0 sets to go"
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
OPEN="""(()=>{let d=todayDate();for(let i=0;i<21;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre){const k=iso(x);delete logs[k];try{localStorage.removeItem(p3WKey(null,k))}catch(e){}p3PWOpen(k);return k}}})()"""
def doneN(a,frac):
    return a.ev(f"(()=>{{const all=[];P3W.sets.forEach((ss,i)=>ss.forEach((s,j)=>all.push(s)));const n=Math.ceil(all.length*{frac});all.forEach((s,j)=>{{s.done=j<n;if(s.done&&!s.reps)s.reps=8}});P3W.ov=true;P3W.fin=false;p3WSave();p3WDraw();return [n,all.length]}})()")
with browser() as b:
    for look in LOOKS:
        # A: all sets done -> overview says Finish and save; closing saves as done
        a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look);k=a.ev(OPEN);a.wait(600);n=doneN(a,1);a.wait(500)
        t=a.js("(document.querySelector('.kqsess')||document.body).innerText");ok('Finish and save' in t and 'Carry on' not in t and '0 sets to go' not in t,f'{look}: all done shows Finish and save')
        if OUT:a.pg.screenshot(path=f'{OUT}/all_{look}.png')
        a.pg.click('#p3wClose');a.wait(900);lg=a.ev(f"(()=>JSON.stringify(L()['{k}']||null))()")
        ok('"status":"done"' in lg,f'{look}: closing after all {n[1]} sets saves as done');tt=a.js("(document.querySelector('.toast')||{innerText:''}).innerText")
        if OUT:a.pg.screenshot(path=f'{OUT}/allclosed_{look}.png')
        print('   toast:',tt);a.close()
        # B: 80% done -> closing saves as partly done and you can still carry on
        a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look);k=a.ev(OPEN);a.wait(600);n=doneN(a,.8);a.wait(400)
        a.pg.click('#p3wClose');a.wait(900);lg=a.ev(f"(()=>JSON.stringify(L()['{k}']||null))()")
        ok('"status":"partial"' in lg,f'{look}: closing at {n[0]} of {n[1]} saves as partly done')
        ok(a.ev(f"(()=>dayTypeFor('{k}'))()")=='training',f'{look}: partly done counts as a training day')
        a.ev(f"(()=>{{p3PWOpen('{k}');return 1}})()");a.wait(700);t=a.js("(document.querySelector('.kqsess')||document.body).innerText")
        ok('Carry on' in t,f'{look}: reopening offers Carry on with the sets kept')
        if OUT:a.pg.screenshot(path=f'{OUT}/partial_{look}.png')
        # C: under half -> old behaviour, nothing logged, progress kept
        a.close();a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look);k=a.ev(OPEN);a.wait(600);n=doneN(a,.2);a.pg.click('#p3wClose');a.wait(700)
        ok(a.ev(f"(()=>L()['{k}']?1:0)()")==0,f'{look}: under half closes without logging')
        a.ev(f"(()=>{{p3PWOpen('{k}');return 1}})()");a.wait(600);kept=a.ev("(()=>P3W.sets.flat().filter(s=>s.done).length)()")
        ok(kept==n[0],f'{look}: progress kept after closing ({kept} of {n[0]})')
        ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
