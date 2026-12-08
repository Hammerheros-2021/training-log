# Batch 68: log bar above the meals, one Say or type button, the meal picker works from +, and an old open tab updates itself. Run: python3 tools/qa/batch68.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    a=App(b,360,800).open();a.ev(SAMPLE);goto(a,'#food',"fView='today';sel=todayDate();P3FT.open='tot';")
    ok(a.js("(()=>{const b=document.querySelector('.kqlogbar'),m=document.querySelector('.p1meals');return !!(b.compareDocumentPosition(m)&4)&&b.getBoundingClientRect().bottom<=m.getBoundingClientRect().top+1})()"),'log bar sits above the meals')
    ok(a.js("document.querySelectorAll('.kqlogbar button').length")==3 and not a.js("document.querySelector('.kqlogbar').innerText.trim()"),'log bar is three icons, no words')
    a.pg.click('[data-kqfl=say]');a.wait(400);ok('What did you eat?' in a.js("document.querySelector('#p1Host').innerText"),'mic opens the Koach talk screen');a.ev("(()=>{p1Sheet(null);return 1})()")
    a.ev("(()=>{sel=addD(todayDate(),-1);render();return 1})()");a.wait(400);a.pg.click('[data-kqfl=say]');a.wait(300);ok(a.ev("iso(sel)===iso(addD(todayDate(),-1))"),"yesterday's page logs to yesterday");a.ev("(()=>{p1Sheet(null);sel=todayDate();render();return 1})()");a.wait(300)
    a.pg.click('[data-pmplus]');a.wait(500);a.pg.click('[data-pmlog=meal]')
    a.wait(500);ok(a.js("!!document.querySelector('#p1Host .p1fsh')"),'+ opens Log food')
    for m in ('Snack','Lunch','Breakfast','Dinner'):
        a.pg.click(f'#p1Host .mealpick button[data-v={m}]');a.wait(250);ok(a.js("document.querySelector('#p1Host .mealpick [aria-pressed=true]').textContent")==m,'picker moves to '+m)
    a.pg.click('#p1Host .mealpick button[data-v=Snack]');a.wait(250);a.pg.click('#p1Host #fSay');a.wait(300);ok(a.ev('[VMEAL,fState.meal]')==['Snack',None],'picked meal goes with what you say, and does not stick');a.ev('(()=>{closeVoice();p1FoodSheet();return 1})()');a.wait(300)
    ok(not a.ev("kqUpIdle()"),'no update while a sheet is open');a.ev("(()=>{p1Sheet(null);render();return 1})()");a.wait(400);ok(not a.js("!!document.querySelector('#p1Host .p1fsh')"),'closed sheet stays closed')
    goto(a,'#food',"fView='kitchen';");a.pg.click('#p3kType');a.wait(300);ok(a.ev('VMEAL')=='@kitchen' and 'What have you in?' in a.js("document.querySelector('#p1Host').innerText"),'kitchen mic opens the same talk screen');a.ev("(()=>{p1Sheet(null);fView='today';return 1})()")
    goto(a,'#dashboard','');a.js("document.activeElement&&document.activeElement.blur()");ok(a.ev("kqUpIdle()"),'can update on a quiet page')
    a.js("window.__old=1;window.fetch=async()=>({ok:true,text:async()=>'<script src=\"/p3/app.js?v=zz9\"></script>'})");a.ev("(()=>{kqUpTap=0;kqUpCheck();return 1})()");a.wait(2500);ok(not a.js("window.__old"),'old tab reloads itself')
    ok(not a.errors,'no page errors '+str(a.errors[:2]));a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
