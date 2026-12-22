# Fix 131: every muscle shows a state (covered gets its own colour), abs, lower back, neck, IT band and feet all map
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
SICK="""(()=>{const t=todayDate();for(let i=0;i<14;i++){const k=iso(addD(t,-i));if(i!==10)delete logs[k];if(days[k]){delete days[k].extras;delete days[k].wk;delete days[k].farm}days[k]=days[k]||{};
 if(i<7)days[k].sick={lvl:2};else days[k].farm=i%2?3:2}return 1})()"""
with browser() as b:
    for look in LOOKS:
        for sc in ('sample','sick'):
            a=App(b,390,844).open();a.ev(SAMPLE)
            if sc=='sick':a.ev(SICK)
            set_look(a,look);goto(a,'#reports',"pView='body';bmS.wi=1;bmS.sel=null;");a.wait(1600)
            st=a.ev("(()=>{const c=bmCalc();const o={};c.rows.forEach(r=>o[r.k]=r.st);return o})()")
            ok(all(k in st for k in ('neck','itb','feet','abs','lowback')),f'{look}/{sc}: new groups present')
            # every grouped pixel on both canvases is tinted: compare canvas to base image
            un=a.ev("""(()=>{let tot=0,plain=0;document.querySelectorAll('canvas[data-bm3]').forEach(cv=>{const o=BM3_IMG[cv.dataset.bm3];const d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;for(let p=0;p<d.length;p+=16){if(!o.gd[p]||d[p+3]<200)continue;tot++;const r=d[p],g=d[p+1],bb=d[p+2];if(Math.max(r,g,bb)-Math.min(r,g,bb)<12)plain++}});return [tot,plain]})()""")
            ok(un[0]>0 and un[1]/un[0]<0.03,f'{look}/{sc}: grouped muscle left plain grey {un[1]}/{un[0]}')
            if sc=='sick':
                cov=[k for k,v in st.items() if v=='ok'];ok(len(cov)==0,f'{look}/sick: after a sick week almost nothing is covered ({cov})')
            if OUT:
                a.js("document.querySelector('canvas[data-bm3]').scrollIntoView({block:'start'})");a.wait(300)
                a.pg.screenshot(path=f'{OUT}/{sc}_{look}_figs.png')
                for k in ('abs','feet'):
                    a.ev(f"(()=>{{bmS.sel='{k}';render();return 1}})()");a.wait(900)
                    a.js("(document.querySelector('.bm2card')||document.body).scrollIntoView({block:'center'})");a.wait(300)
                    a.pg.screenshot(path=f'{OUT}/{sc}_{look}_card_{k}.png')
            ok(not a.errors,f'{look}/{sc}: no page errors {a.errors[:2]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
