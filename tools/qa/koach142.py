# Fix 142 stage 1: ask Koach for a session, see the draft, Do it puts it on the plan (day card and food follow). Fix 141: a long answer is kept.
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
SESS={"reply":"Here's a compromised running class for tomorrow. Run hard off every station.","session":{"date":"TOMORROW","type":"H","name":"Compromised running","mins":60,"rpe":8,"note":"",
 "blocks":[{"title":"Warm-up","rows":[{"nm":"Easy jog","dose":"8 min","cue":"Build to a steady pace."},{"nm":"Wall balls","dose":"2 x 10","cue":"Light ball, full squat."}]},
 {"title":"4 rounds","rows":[{"nm":"Run","dose":"1 km","cue":"Hyrox race pace."},{"nm":"SkiErg","dose":"500 m","cue":"Round 1."},{"nm":"Sled push","dose":"2 x 12.5 m","cue":"Round 2. Low hips, short steps."},{"nm":"Rower","dose":"500 m","cue":"Round 3."},{"nm":"Wall balls","dose":"25","cue":"Round 4. Break into 10, 8, 7 if needed."},{"nm":"Walk","dose":"90 s","cue":"After each station."}]},
 {"title":"Finish","rows":[{"nm":"Hard run","dose":"400 m","cue":"Strong, good form."},{"nm":"Cool-down walk","dose":"5 min","cue":"Easy hips and calves."}]}]}}
STUB="""(()=>{const t=iso(addD(todayDate(),1));const S=%s;S.session.date=t;window.__k142calls=0;sample.json=async(p,o)=>{window.__k142calls++;window.__k142p=p;window.__k142o=o;return JSON.parse(JSON.stringify(S))};return t})()"""%json.dumps(SESS)
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844,clock='2026-12-23T21:30:00').open();a.ev(SAMPLE);set_look(a,look)
        t=a.ev(STUB)
        a.ev("(()=>{p3AskOpen('');return 1})()");a.wait(500)
        a.js("document.getElementById('p3askT').value='Prepare a compromised running class for me tomorrow with sled, SkiErg, rower and wall balls'")
        a.js("document.getElementById('p3askGo').click()");a.wait(800)
        card=a.js("(document.querySelector('.k142c')||{innerText:''}).innerText")
        ok('Compromised running' in card and 'Do it' in card,f'{look}: draft card shows ({card[:60]!r})')
        ok(a.ev("window.__k142o&&window.__k142o.maxTokens")==4000,f'{look}: session gets a long reply allowance')
        if OUT:
            a.js("document.querySelector('.k142c').scrollIntoView({block:'start'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/draft_{look}.png')
            a.js("(()=>{const c=document.querySelector('.k142c');c.scrollIntoView({block:'end'})})()");a.wait(300);a.pg.screenshot(path=f'{OUT}/draft2_{look}.png')
        a.js("document.querySelector('[data-k142do]').click()");a.wait(1200)
        ed=a.ev("(()=>{const k=iso(addD(todayDate(),1));const e=k110Ed(k);return [e&&e.koach&&e.koach.name,planFor(parse(k)).type,dayTypeFor(k)]})()")
        ok(ed[0]=='Compromised running' and ed[1]=='H',f'{look}: on the plan for tomorrow {ed}')
        ok(not a.js("!!document.querySelector('.k142c')"),f'{look}: draft card gone after Do it')
        a.ev("(()=>{p1Sheet(null);sel=addD(todayDate(),1);return 1})()");goto(a,'#training','sel=addD(todayDate(),1);');a.wait(1200)
        opened=a.js("(()=>{const o=document.querySelector('main#app [data-kqsee]');if(!o)return 'no Open button';o.dataset.k118ok='1';o.click();return 'clicked'})()");a.wait(1200)
        day=a.js("(()=>{const sh=document.querySelector('.kqseesh');const hd=document.querySelector('.kshead h2');return sh?(hd?hd.innerText:'')+' | '+sh.innerText:''})()")
        ok('Sled push' in day and day.startswith('Compromised running |') and opened=='clicked',f'{look}: day card shows Koach session ({day[:80]!r})')
        if OUT and day:
            a.wait(300);a.pg.screenshot(path=f'{OUT}/day_{look}.png')
        # 141: cut-short answer is kept
        a.ev("""(()=>{sample.json=async()=>{throw {code:'invalid_json',message:'x',text:'{"answer":"Long answer about your week that got cut sho'}};p3AskOpen('');return 1})()""");a.wait(400)
        a.js("document.getElementById('p3askT').value='How did my week go?'");a.js("document.getElementById('p3askGo').click()");a.wait(800)
        ans=a.js("(document.querySelector('.p3qa p')||{innerText:''}).innerText")
        ok('Long answer about your week' in ans,f'{look}: cut-short answer kept ({ans[:40]!r})')
        ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
