# Fix 128: the body map draws the anatomy render, tints only what needs work, and tapping a muscle opens it
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look);goto(a,'#reports',"pView='body';");a.wait(1500)
        n=a.js("document.querySelectorAll('canvas[data-bm3]').length");ok(n==2,f'{look}: front and back drawn ({n})')
        drawn=a.js("[...document.querySelectorAll('canvas[data-bm3]')].every(c=>c.width>100)");ok(drawn,f'{look}: images loaded')
        # tap the back of the thigh on the back figure
        pt=a.js("(()=>{const c=document.querySelector('canvas[data-bm3=back]');c.scrollIntoView();const r=c.getBoundingClientRect();return [r.left+r.width*0.40,r.top+r.height*0.60]})()")
        a.pg.mouse.click(pt[0],pt[1]);a.wait(500)
        sel=a.ev("(()=>bmS.sel)()");ok(sel=='hams',f'{look}: tapping the back of the thigh opens hamstrings ({sel})')
        card=a.js("(document.querySelector('.bm2card b')||{}).textContent||''");ok('Hamstring' in card,f'{look}: card shows it ({card})')
        a.pg.mouse.click(5,5);ok(not a.errors,f'{look}: no page errors {a.errors[:2]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
