# Fix 143: painting yesterday fills the logged session's hours with no start time typed, and all activities show (no More)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844,clock='2026-12-24T05:50:00').open();a.ev(SAMPLE);set_look(a,look)
        a.ev("""(()=>{const y=iso(addD(todayDate(),-1));days[y]=days[y]||{date:y};delete days[y].sessAt;delete days[y].sfb;delete days[y].blocks;days[y].trainTime='07:45';days[y].wake='06:20';
          logs[y]={date:y,status:'done',type:'E',slot:'E',rpe:4,dur:45,savedAt:new Date(todayDate().getTime()-2*3600e3).toISOString()};return 1})()""")
        a.ev("(()=>{p3PaintOpen(iso(addD(todayDate(),-1)));return 1})()");a.wait(800)
        hrs=a.ev("JSON.stringify(P3PNT.hrs)")
        ok('"7":"train"' in hrs and '"8":"train"' in hrs,f'{look}: training painted in from the session ({hrs})')
        chips=a.js("[...document.querySelectorAll('#p1Host .p3ptt [data-p3pt]')].map(x=>x.textContent.trim())")
        ok(not a.js("!!document.querySelector('#p1Host [data-p3ptmore]')"),f'{look}: no More button')
        ok(any('Training' in c for c in chips) and any('Asleep' in c for c in chips) and any('Rest' in c for c in chips),f'{look}: every activity shows {chips}')
        if OUT:a.wait(300);a.pg.screenshot(path=f'{OUT}/paint_{look}.png')
        ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
