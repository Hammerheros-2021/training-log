# Fix 129: the follow-along starts on play, reads every step, and finishing ticks Recover
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    a=App(b,390,844).open();a.ev(SAMPLE);goto(a,'#mobility','');a.wait(400)
    a.js("(document.querySelector('button.primary[data-mstart],[data-mstart]')||{click(){}}).click()");a.wait(300)
    l0=a.ev("(()=>pl&&pl.left)()");a.wait(1600);st=a.ev("(()=>pl&&[pl.paused,pl.waiting,pl.left,pl.phase])()")
    ok(st and st[0] is False and not st[1],f'play starts straight away, no "I\'m ready" needed ({st})')
    ok(st and l0 and st[2]<l0-1,f'the get-ready countdown is running ({l0} -> {st and st[2]})')
    line=a.ev("(()=>{const s=pl.steps[0];return [mobLine(0,'ready'),(s.p.cues||[]).length,(s.p.cues||[])]})()")
    ok(all(str(c).strip().rstrip('.!?')[:20] in line[0] for c in line[2]),f'voice reads all {line[1]} steps: {line[0][:120]}')
    btn=a.js("!!document.querySelector('[data-kqplnow]')");ok(btn,'"I\'m ready, start now" is there to skip the countdown')
    a.js("document.querySelector('[data-kqplnow]').click()");a.wait(300);ph=a.ev("(()=>pl&&pl.phase)()");ok(ph=='hold',f'"I\'m ready" skips to the hold ({ph})')
    r=a.ev("(()=>[k126Rec({mobility:[{name:'Loosen out',min:10}]}),k126Rec({})])()");ok(r==[True,False],f'a logged follow-along counts as Recover ({r})')
    ok(not a.errors,f'no page errors {a.errors[:2]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
