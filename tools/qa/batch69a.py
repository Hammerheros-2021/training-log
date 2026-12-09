# Batch 69a: the Drinks sheet. One time bar, Favourites by kind, Other drinks, nothing on a wheel. Run: python3 tools/qa/batch69a.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
OPEN="(()=>{location.hash='#dashboard';render();p1Sheet('<div></div>');p1DrinksDraw();return 1})()"
with browser() as b:
  for look in LOOKS:
    a=App(b,360,800).open();a.ev(SAMPLE);set_look(a,look);a.ev("(()=>{alcOn=()=>true;meta.drinkfavs={list:[]};return 1})()");a.ev(OPEN);a.wait(400)
    ok(a.js("!document.querySelector('#p1Host .p3wheel,#p1Host [class*=wheel]')"),look+': no wheels on the Drinks sheet')
    ok(a.js("document.querySelectorAll('#p1Host [data-p3tmb=p4at]').length")==1,look+': one Had it time bar')
    ok(a.js("[...document.querySelectorAll('#p1Host .p4add b')].map(x=>x.textContent).join('|')")=='Coffee or tea|Other drink|Alcohol',look+': three ways to add')
    a.pg.click('[data-p4go=oth]');a.wait(300);a.pg.click('[data-p4oth=cola]');a.wait(300);a.pg.click('[data-p4osz=pint]');a.wait(300)
    n0=a.ev("(D()[iso(todayDate())].food||[]).length");a.pg.click('[data-p4olog]');a.wait(900)
    it=a.ev("(D()[iso(todayDate())].food||[]).slice(-1)[0]")
    ok(a.ev("(D()[iso(todayDate())].food||[]).length")==n0+1 and it['name']=='Cola, 568 ml' and it['qty']=='568 ml' and it['kcal']==239,look+': pint of cola logged with 239 kcal')
    ok('Added Cola' in a.js("document.querySelector('#p1Host .p4just').innerText") and a.js("!!document.querySelector('#p1Host .p4dr.p4new')"),look+': back on Drinks, Added Cola at the top and the row lit up')
    ok(a.ev("p3Fluid(D()[iso(todayDate())]).o")>=0.568,look+': counts towards water')
    ok(not a.ev("p3IsAlc(D()[iso(todayDate())].food.slice(-1)[0])"),look+': a pint of cola is not alcohol')
    a.pg.click('#p1Host .p4dr.p4new [data-p3dfav]');a.wait(800)
    ok('Cola' in a.js("document.querySelector('#p1Host .p4fav').innerText") and 'Other' in a.js("document.querySelector('#p1Host .p4fav .p3swx').innerText"),look+': starred drink shows in Favourites, with an Other tab')
    a.ev("(()=>{P1C.at='09:30';return 1})()");n1=a.ev("(D()[iso(todayDate())].food||[]).length");a.pg.click('#p1Host .p4fav [data-p3us]');a.wait(900)
    ok(a.ev("(D()[iso(todayDate())].food||[]).slice(-1)[0].at")=='09:30',look+': favourite logs at the Had it time')
    a.pg.click('[data-p4go=alc]');a.wait(300);a.pg.click('[data-p4alc="1"]');a.wait(300);a.pg.click('#p1Host .p4log[data-alc]');a.wait(1000)
    ok(a.ev("(D()[iso(todayDate())].food||[]).slice(-1)[0].name")=='Pint of stout',look+': alcohol picked then logged')
    a.pg.click('[data-p4go=cof]');a.wait(300);a.pg.click('[data-cof=latte]');a.wait(300)
    ok(a.js("!!document.querySelector('#p1Host #cofLog')"),look+': coffee picked shows Log it')
    a.pg.click('#p1Host #cofLog');a.wait(1000)
    ok('latte' in a.js("(document.querySelector('#p1Host .p4just')||{innerText:''}).innerText").lower(),look+': coffee logged, back on Drinks with Added ... latte')
    ok(not a.js("(()=>{const s=document.querySelector('#p1Host .ksheet');return [...s.querySelectorAll('button,b,small')].some(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>s.getBoundingClientRect().right+1})})()"),look+': nothing off the right edge at 360')
    ok(not a.errors,look+': no page errors '+str(a.errors[:2]));a.close()
print('FAILS:',len(fails));sys.exit(1 if fails else 0)
