# Batch 66: Keel Staff counts agree on every page, and nothing runs off a phone. Plain words in the app. Run: python3 tools/qa/batch66.py
import sys,os,re;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    if not c:fails.append(m)
with browser() as b:
    a=App(b,384).open();a.ev(SAMPLE)
    for n,h,x in SCREENS:
        goto(a,h,x);t=a.js("[...document.querySelectorAll('main *')].filter(e=>!e.children.length&&!e.closest('.pgrid')&&e.getClientRects().length).map(e=>e.textContent).join(' | ')")
        ok(not re.search(r'\bRPE\b',t),n+': still says RPE')
    for q,tabn in (('learn','dashboard'),('export','profile')):
        goto(a,'#reports',f"pView='{q}';");ok(a.js("document.querySelector('.tabs a[aria-current=page]').dataset.tab")==tabn,q+': wrong tab lit')
    fails+=a.errors;a.close()
    for w in (360,390):
        a=App(b,w);a.open('/coach/?demo')
        def go(h):a.js(f"location.hash='{h}'");a.wait(600);return a.js("document.querySelector('main.page').innerText")
        for h in ('today','sc','physio','nutrition','mindset','calendar','avail','trends','player/demo0','player/demo6'):
            go(h);ok(a.js('document.documentElement.scrollWidth')<=w,f'staff {h} wider than {w}')
            ok(a.js("[...document.querySelectorAll('.lifts table,.stNut')].every(t=>t.getBoundingClientRect().right<=innerWidth)"),f'staff {h}: table off the side at {w}')
        t=go('today');hold=int(re.search(r'(\d+) to hold back',t)[1]);quiet=int(re.search(r'(\d+) worth a',t)[1])
        lim=int(a.js("[...document.querySelectorAll('.stMini')].find(x=>/Limited/.test(x.textContent)).querySelector('b').firstChild.textContent"));ok(lim==hold,f'Limited {lim}, S&C hold back {hold}')
        go('sc');cols=a.js("Object.fromEntries([...document.querySelectorAll('.avcol h3')].map(h=>[h.firstChild.textContent,+h.querySelector('.num').textContent]))")
        ok(cols.get('Hold back')==hold,'S&C column differs: '+str(cols));ok(sum(cols.values())==24,'S&C columns do not add to 24: '+str(cols))
        t=go('mindset');ok(int(re.search(r'(\d+)\s*Worth a quiet word',t)[1])==quiet,'Mindset count differs')
        fails+=a.errors;a.close()
for f in fails:print('FAIL',f)
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
