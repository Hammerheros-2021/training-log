# Quality check: nothing sits on top of anything else.
# Opens every main screen (and every day of the plan, in Week and Day view) in both looks,
# at three phone widths (360, 390, 412), and reports any text or button that overlaps another.
# Run: python3 tools/qa/overlap_check.py   (needs playwright + google-chrome). Exit 1 if anything overlaps.
import os,sys
from playwright.sync_api import sync_playwright
Q=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Q)
from journey_walk import handle
J=open(Q+'/overlap.js').read()
SCREENS=[('#dashboard',''),('#checkin',''),('#food',"fView='today';"),('#food',"fView='log';"),('#reports',"pView='me';"),('#reports',"pView='patterns';"),('#reports',"pView='export';"),('#recover',''),('#mobility',''),('#profile','')]
SCREENS+=[('#training',f"tView='plan';P3WK.sel=iso(addD(todayDate(),{i}));") for i in range(-7,14)]
SCREENS+=[('#training',f"tView='today';sel=addD(todayDate(),{i});") for i in range(-3,10)]
def main():
    fails=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in (360,390,412):
            ctx=b.new_context(viewport={'width':w,'height':800},is_mobile=True,has_touch=True);pg=ctx.new_page()
            pg.route('**/*',handle);pg.add_init_script(open(Q+'/init.js').read());pg.goto('http://localhost/p3/');pg.wait_for_timeout(2500)
            ev=lambda s:pg.evaluate('(s)=>window.__ev(s)',s)
            ev("(()=>{const S=buildSample();days=S.days;logs=S.logs;sampleMode=false;return 1})()")
            for look in ('keellight','keel'):
                for hs,ex in SCREENS:
                    ev(f"(()=>{{localStorage.setItem('keelLook','{look}');document.documentElement.dataset.look='{look}';location.hash='{hs}';{ex}render();window.scrollTo(0,0);return 1}})()");pg.wait_for_timeout(200)
                    o=ev(J)
                    if o:fails.append(f"FAIL {w}px {look} {hs} {ex}: "+' | '.join(o))
            ctx.close()
        b.close()
    print('\n'.join(fails) or 'ok  nothing overlaps');print(f'\n{len(fails)} fail(s)');sys.exit(1 if fails else 0)
if __name__=='__main__':main()
