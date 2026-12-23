# Fix 136: IT band niggles get their own mend advice and count as a leg niggle
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look)
        a.ev("(()=>{const k=iso(todayDate());days[k]=days[k]||{date:k};days[k].niggles=[{area:'IT band',side:'Left',pain:4,m:'itb'}];delete logs[k];return 1})()")
        goto(a,'#training',"sel=todayDate();");a.wait(1200)
        a.js("document.querySelector('[data-kqcare]').click()");a.wait(800)
        t=a.js("(document.querySelector('#p1Host .ksheet')||document.body).innerText")
        ok('Side-lying leg raises' in t and 'downhill' in t,f'{look}: IT band gets its own advice')
        ok(a.ev("(()=>KQLEG.test('IT band'))()"),f'{look}: counts as a leg niggle for swaps')
        if OUT:a.pg.screenshot(path=f'{OUT}/itb_{look}.png')
        ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
