# Fix 134: nothing logs to today without a time you've seen; meal and time set to the best guess, one tap to change
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
def food(a):return a.ev("(()=>JSON.stringify(((D()[iso(todayDate())]||{}).food||[]).map(x=>[x.name,x.meal,x.at])))()")
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844,clock='2026-12-22T19:00:00').open();a.ev(SAMPLE);set_look(a,look);a.ev("(()=>{const k=iso(todayDate());if(days[k])days[k].food=[];return 1})()")
        goto(a,'#food','');a.wait(700)
        # two items from voice/typing, one said as lunch, one as a snack
        a.ev("(()=>{addFood([{name:'Chicken wrap',qty:'1',meal:'Lunch',kcal:520,protein:35,carbs:45,fat:18,plants:[]},{name:'Protein bar',qty:'1',meal:'Snack',kcal:210,protein:20,carbs:20,fat:7,plants:[]}]);return 1})()");a.wait(700)
        t=a.js("(document.querySelector('#p1Host .ksheet')||{innerText:''}).innerText")
        ok('When did you have it?' in t and 'Lunch · 13:00' in t,f'{look}: time step shows first, lunch guessed at 13:00 | {t[:120]!r}')
        ok(food(a)=='[]',f'{look}: nothing saved before you confirm')
        if OUT:a.pg.screenshot(path=f'{OUT}/two_{look}.png')
        a.pg.click('[data-k134pick="1"]');a.wait(400)
        if OUT:a.pg.screenshot(path=f'{OUT}/two_open_{look}.png')
        a.pg.click('[data-k134go]');a.wait(900);f=food(a)
        ok('"Chicken wrap","Lunch","13:00"' in f and '"Protein bar","Snack"' in f,f'{look}: logged with their own meals {f}')
        # change the meal of an item before logging
        a.ev("(()=>{addFood([{name:'Porridge',qty:'1 bowl',meal:'Dinner',kcal:350,protein:12,carbs:55,fat:8,plants:[]}]);return 1})()");a.wait(600)
        a.pg.click('[data-k134meal="Breakfast"]');a.wait(300);a.pg.click('[data-k134go]');a.wait(800)
        ok('"Porridge","Breakfast","08:00"' in food(a),f'{look}: change meal moves it to breakfast 08:00')
        # cancel logs nothing
        n0=len(eval(food(a)));a.ev("(()=>{addFood([{name:'Crisps',qty:'1 bag',kcal:180,protein:2,carbs:18,fat:11,plants:[]}]);return 1})()");a.wait(500);a.pg.click('[data-k134x]');a.wait(500)
        ok(len(eval(food(a)))==n0,f'{look}: cancel logs nothing')
        # drinks keep their own time step: no extra step
        a.ev("(()=>{P3SKIP=true;addFood([{name:'Coffee',qty:'1 mug',meal:'Breakfast',at:'09:10',kcal:30,plants:[]}]);return 1})()");a.wait(600)
        ok('Coffee' in food(a) and not a.js("!!document.querySelector('[data-k134go]')"),f'{look}: drinks (own time picker) log straight away')
        # favourites: a breakfast dish opens at breakfast with the time right there; one tap adds it, no extra step
        a.ev("(()=>{kuzSaveList([{name:'Porridge bowl',meal:'Breakfast',items:[{name:'Oats',qty:'60 g',kcal:230,protein:8,carbs:38,fat:4,plants:['oats']},{name:'Milk',qty:'250 ml',kcal:120,protein:8,carbs:12,fat:4,plants:[]}]}]);return 1})()");a.wait(400)
        a.ev("(()=>{FV={view:'list',meal:p3ShownMeal(),sug:{}};fvDraw();return 1})()");a.wait(500)
        tl=a.js("(document.querySelector('#p1Host .fvat')||{innerText:''}).innerText");ok(tl=='Breakfast · 08:00',f'{look}: favourite list shows when it goes in: {tl!r}')
        if OUT:a.pg.screenshot(path=f'{OUT}/favlist_{look}.png')
        a.pg.click('#p1Host [data-fvquick="0"]');a.wait(900);f=food(a)
        ok(f.count('"Oats","Breakfast","08:00"')==1 and not a.js("!!document.querySelector('[data-k134go]')"),f'{look}: + logs it at breakfast 08:00 in one tap')
        a.ev("(()=>{const k=iso(todayDate());days[k].food=days[k].food.filter(x=>x.name!=='Oats'&&x.name!=='Milk');FV={view:'list',meal:p3ShownMeal(),sug:{}};fvDraw();return 1})()");a.wait(500);a.pg.click('[data-fvopen="s0"]');a.wait(700)
        bt=a.js("(document.querySelector('#p1Host [data-fvgo]')||{innerText:''}).innerText");ok(bt=='Add to breakfast at 08:00',f'{look}: favourite opens at its own meal and time: {bt!r}')
        ok(a.js("!!document.querySelector('#p1Host .fvwhen')"),f'{look}: time bar sits on the favourite screen')
        if OUT:
            a.js("document.querySelector('#p1Host .fvwhen').scrollIntoView({block:'center'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/fav_{look}.png')
        a.pg.click('#p1Host [data-fvgo]');a.wait(900);f=food(a)
        ok('"Oats","Breakfast","08:00"' in f and not a.js("!!document.querySelector('[data-k134go]')"),f'{look}: favourite logged in one tap at breakfast 08:00')
        ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
