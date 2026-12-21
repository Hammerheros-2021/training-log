# Koach checks (KOACH.md, stage A: the week loop). Each test is a row of the KOACH.md test table.
# Runs on sample data with the clock set; fails if Koach says nothing, the wrong thing, or moves the plan mid-week.
import sys,os,datetime;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
from screen_check import goto
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
# a Sunday inside the sample plan: the coming Sunday
today=datetime.date.today()
sun=today+datetime.timedelta(days=(6-today.weekday())%7 or 7)
def at(day,hh,mm=0):return f"{day.isoformat()}T{hh:02d}:{mm:02d}:00"
HEAD="(()=>{const t=window.__kwHeadText();return [t.greet,t.body]})()"
# helpers run in the page: mark the week done or missed, log a sick spell
MARK="""(()=>{window.kwT={mon:k=>{const d=parse(k);return iso(addD(d,-((d.getDay()+6)%7)))},
 done:k=>{logs[k]={status:'done'};},miss:k=>{delete logs[k];if(days[k])days[k].extras=[];},
 week:(mon,f)=>{for(let i=0;i<7;i++){const k=iso(addD(parse(mon),i));const p=planFor(parse(k));if(p&&!p.pre&&p.type!=='R')f(k,p.type)}},
 ci:k=>{const was=days[k]&&days[k].sick;days[k]={...(days[k]||{date:k}),date:k,bed:'22:30',wake:'06:45',sleepQ:4,energy:4,feel:4,mood:4,stress:2,sore:2,sick:{types:[],better:true,since:k}}},
 sick:(k,types,sev)=>{days[k]={...(days[k]||{date:k}),date:k,bed:'22:00',wake:'07:00',sleepQ:2,energy:2,feel:2,sick:{types,sev:sev||'moderate',meds:[],since:k}}}};return 1})()"""
def page(b,clock,width=390):
    a=App(b,width,844,clock=clock).open();a.ev(SAMPLE);a.ev(MARK);return a
with browser() as b:
    # row 1: 7am, not checked in
    a=page(b,at(sun,7))
    a.ev("(()=>{const k=iso(todayDate());days[k]={date:k};return 1})()")
    h=a.ev(HEAD);ok('Check in first' in h[0],f'row 1: before check-in Koach asks for it ({h[0]})')
    ok(a.ev("(()=>readiness(D()[iso(todayDate())])==null)()"),'row 1: no Charge before check-in')
    a.close()
    # row 5: headache, one day, yesterday -> back to normal today
    a=page(b,at(sun,8))
    a.ev("(()=>{const t=todayDate();kwT.sick(iso(addD(t,-1)),['Headache'],'mild');kwT.ci(iso(t));return 1})()")
    h=a.ev(HEAD);ok('Welcome back' in h[0] and 'back to normal' in h[1],f'row 5: one-day headache, back to normal today ({h[0]} {h[1]})')
    ok(a.ev("(()=>p2Cap(D()[iso(todayDate())]))()")==100,'row 5: no cap on the session after a one-day headache')
    a.close()
    # rows 19/20: flu for 3 days -> 60% day 1, 80% day 2; 9 days -> easy week
    for back,want,word in [(1,60,'Easy today'),(2,80,'Building back')]:
        a=page(b,at(sun,8))
        a.ev(f"(()=>{{const t=todayDate();for(let i={back};i<{back}+3;i++)kwT.sick(iso(addD(t,-i)),['Cold or flu'],'moderate');for(let i=1;i<{back};i++)kwT.ci(iso(addD(t,-i)));kwT.ci(iso(t));return 1}})()")
        h=a.ev(HEAD);cap=a.ev("(()=>p2Cap(D()[iso(todayDate())]))()")
        ok(word in h[0]+h[1] and cap==want,f'row 19: flu 3 days, day {back} back is {want}% ({cap}%, "{h[0]}")')
        ok("Don't chase" in h[1] or back>1,'row 19: personal, with the why ("Don\'t chase what you missed")')
        goto(a,'#dashboard','');a.wait(500);dom=a.js("document.querySelector('#app .pmMsgH').textContent")
        ok(dom.strip().startswith(h[0].strip()[:8]),f'row 19: Today shows it ({dom})')
        a.close()
    a=page(b,at(sun,8))
    a.ev("(()=>{const t=todayDate();for(let i=1;i<=9;i++)kwT.sick(iso(addD(t,-i)),['Cold or flu'],'moderate');kwT.ci(iso(t));return 1})()")
    h=a.ev(HEAD);ok('Easy week first' in h[0] and a.ev("(()=>p2Cap(D()[iso(todayDate())]))()")==60,f'row 20: 9 days sick, an easy week first ({h[0]})')
    a.close()
    # fix 127: back from a week sick, today checked in as better (sick types carried over) -> Today and Plan say the same, the session is the easy version
    d0=a.ev("(()=>{for(let i=0;i<21;i++){const x=addD(todayDate(),i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre)return iso(x)}return null})()") if False else None
    a=page(b,at(sun,8))
    sday=a.ev("(()=>{for(let i=1;i<28;i++){const x=addD(todayDate(),i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre)return iso(x)}return null})()")
    a.close()
    if sday:
        sd=datetime.date.fromisoformat(sday)
        a=page(b,at(sd,19,31))
        a.ev("(()=>{const t=todayDate();for(let i=1;i<=7;i++)kwT.sick(iso(addD(t,-i)),['Cold or flu'],'moderate');const k=iso(t);kwT.ci(k);days[k].sick={types:['Cold or flu'],sev:'moderate',better:true,since:iso(addD(t,-7))};delete L()[k];days[k].extras=[];return kqTrainedOn(k)})()")
        h=a.ev(HEAD);r=a.ev("(()=>{const x=kqDayRead(iso(todayDate()));return [x.head,x.body]})()")
        ok(h[0]==r[0],f'fix 127: Today and Plan headline match ({h[0]} / {r[0]})')
        ok('rest from training' not in r[1] and 'build into it' not in r[1],f'fix 127: Plan doesn\'t say rest after "better" ({r[1][:80]})')
        w=a.ev("(()=>{const w=p3PlanWorkout(iso(todayDate()));const D0=w.programme.plan.weeks[0].days[0];return [w.k127||0,D0.min||0]})()")
        ok(w[0]==60 and 0<w[1]<60,f'fix 127: the session is the easy version ({w[0]}%, {w[1]} min)')
        goto(a,'#training','');a.wait(600)
        tag=a.js("(document.querySelector('.k127tag')||{}).textContent||''")
        ok('Easy version' in tag,f'fix 127: Plan card says easy version ({tag})')
        ok(not a.errors,'fix 127: no page errors '+str(a.errors[:2]))
        a.close()
    else: ok(False,'fix 127: no strength day found in the sample plan')
    # row 6 / 39: stomach bug today -> food targets off, nothing judged, plain-food advice on Food
    a=page(b,at(sun,12))
    a.ev("(()=>{const k=iso(todayDate());kwT.sick(k,['Stomach or nausea'],'bad');return 1})()")
    ok(a.ev("(()=>{const t=nutTarget('carbs','rest');const p=nutTarget('protein','rest');return t.hi==null&&p.lo==null&&status(999,t)==='ok'&&status(0,p)==='ok'})()"),'row 39: sick, carbs over and protein under are not flagged')
    goto(a,'#food',"fView='today';");a.wait(400)
    txt=a.js("document.querySelector('main').innerText")
    ok('No food targets while you' in txt and ('toast' in txt.lower() or 'plain' in txt.lower()),'row 6: Food says no targets while sick, with plain-food advice')
    ok('protein to go' not in txt,'row 39: Koach on Food doesn\'t chase protein while sick')
    ok(a.ev("(()=>{const k=iso(addD(todayDate(),-3));const keep=sel;sel=parse(k);const t=nutTarget('carbs','training');sel=keep;return t.hi!=null})()"),'row 6: a well day still has targets')
    a.close()
    # row 14: missed Wednesday's session at 8pm -> asks why, nothing moves
    wed=sun-datetime.timedelta(days=4)
    a=page(b,at(wed,20))
    planned=a.ev("(()=>{const k=iso(todayDate());const p=planFor(parse(k));return !!(p&&!p.pre&&p.type!=='R')})()")
    if planned:
        a.ev("(()=>{const k=iso(todayDate());kwT.ci(k);kwT.miss(k);return 1})()")
        h=a.ev(HEAD);ok('What got in the way' in h[1] and 'Sunday' in h[1],f'row 14: missed today, Koach asks why and says Sunday ({h[0]})')
        adj0=a.ev("(()=>JSON.stringify((meta.adjust||{}).days||{}))()")
        goto(a,'#dashboard','');a.wait(500);a.pg.click('#app .pmMsgH');a.wait(500)
        ok(a.js("!!document.querySelector('#p1Host [data-kwwhy=\"work\"]')"),'row 14: the headline opens the reasons')
        a.pg.click('#p1Host [data-kwwhy="work"]');a.wait(600)
        h=a.ev(HEAD);ok('Noted: work' in h[0],f'row 14: the reason is noted ({h[0]})')
        ok(a.ev("(()=>JSON.stringify((meta.adjust||{}).days||{}))()")==adj0,'row 14: nothing in the plan moved mid-week (P4)')
    else: ok(True,'row 14: skipped, no session planned that Wednesday in the sample')
    a.close()
    # Sunday review rows 15, 16, 17, 21, 22, 24
    def review(setup):
        a=page(b,at(sun,18,30))
        a.ev("(()=>{const k=iso(todayDate());const mon=kwT.mon(k);"+setup+";kwT.ci(k);return 1})()")
        return a
    a=review("kwT.week(mon,k=>kwT.done(k))")
    h=a.ev(HEAD);ok('from' in h[0] and 'this week' in h[0],f'row 15: all done, Sunday headline says so ({h[0]})')
    goto(a,'#dashboard','');a.wait(500);a.pg.click('#app .pmMsgH');a.wait(500)
    sh=a.js("document.querySelector('#p1Host').innerText")
    ok('Every session done' in sh and 'as planned' in sh,'row 15: review praises it and keeps next week as planned')
    a.close()
    a=review("let n=0;kwT.week(mon,(k,t)=>{if(n++===1&&k<iso(todayDate())){kwT.miss(k);days[k]={...(days[k]||{date:k}),missWhy:'work'}}else kwT.done(k)})")
    a.ev("(()=>{window.__r=kwPropose(kwWeek(kwT.mon(iso(todayDate())),iso(todayDate())));return 1})()")
    pr=a.ev("(()=>[__r.kind,__r.text,__r.ch.length])()")
    ok(pr[0]=='one' and 'Nothing changes' in pr[1] and 'work' in pr[1] and pr[2]==0,f'row 16: missed one for work, nothing changes ({pr[1]})')
    a.close()
    a=review("let key=0,easy=0;kwT.week(mon,(k,t)=>{const past=k<iso(todayDate());if(past&&!key&&t!=='E'&&t!=='S'){kwT.miss(k);key=1}else if(past&&!easy&&t==='E'){kwT.miss(k);easy=1}else kwT.done(k)})")
    a.ev("(()=>{window.__r=kwPropose(kwWeek(kwT.mon(iso(todayDate())),iso(todayDate())));return 1})()")
    pr=a.ev("(()=>[__r.kind,__r.text,__r.ch.map(c=>c.type+' '+c.date)])()")
    nx=a.ev("(()=>{const nm=iso(addD(parse(kwT.mon(iso(todayDate()))),7));return [0,1,2,3,4,5,6].map(i=>{const p=planFor(addD(parse(nm),i));return p?p.type:'-'})})()")
    if pr[0]=='catch':
        d=pr[2][0].split(' ')[1];idx=[0,1,2,3,4,5,6]
        ok(len(pr[2])==1,'row 17: only one session goes into next week (W4)')
        ok("plan leans on" in pr[1] and 'dropped' in pr[1],f'row 17: says which and why, easy one dropped ({pr[1][:90]})')
        # no hard day either side of the slot
        a.ev("(()=>{window.__n=kwNext(kwT.mon(iso(todayDate())));return 1})()")
        nb=a.ev(f"(()=>{{const R=__n.rows;const i=R.findIndex(r=>r.k==='{d}');return [(R[i-1]||{{}}).type,(R[i+1]||{{}}).type,R[i].type]}})()")
        ok(not any(t in ('S','H','T','X') for t in nb[:2]) or nb[2]=='E','row 17: never next to a hard day (W4)')
        goto(a,'#dashboard','');a.wait(500);a.pg.click('#app .pmMsgH');a.wait(500)
        ok(a.js("!!document.querySelector('#p1Host [data-kwans=\"yes\"]')"),'row 17: Yes and Not this week to choose from (P4)')
        a.pg.click('#p1Host [data-kwans="yes"]');a.wait(900)
        adj=a.ev("(()=>JSON.stringify((meta.adjust||{}).days||{}))()")
        ok(d in adj and 'Koach' in adj,f'row 17: saying yes puts it into next week ({d})')
        ok(a.ev(f"(()=>planFor(parse('{d}')).type)()")==pr[2][0].split(' ')[0],'row 17: the plan shows the moved session')
        ok('next week is updated' in a.js("document.querySelector('#p1Host').innerText"),'row 17: the review says it is done')
        a.close()
        a=review("let key=0,easy=0;kwT.week(mon,(k,t)=>{const past=k<iso(todayDate());if(past&&!key&&t!=='E'&&t!=='S'){kwT.miss(k);key=1}else if(past&&!easy&&t==='E'){kwT.miss(k);easy=1}else kwT.done(k)})")
        goto(a,'#dashboard','');a.wait(500);a.pg.click('#app .pmMsgH');a.wait(500)
        a.pg.click('#p1Host [data-kwans="no"]');a.wait(700)
        ok(a.ev("(()=>JSON.stringify((meta.adjust||{}).days||{}))()")=='{}','row 24: turning it down changes nothing')
        ok(a.ev("(()=>kwAns(kwT.mon(iso(todayDate()))).ans)()")=='no','row 24: turning it down is remembered')
        h=a.ev(HEAD);ok('Your week' not in h[0] and 'this week' not in h[0],'row 24: and not asked again')
    else: ok(pr[0] in ('catch','full'),f'row 17: missed long run gives a catch-up or says why not ({pr[0]})')
    a.close()
    a=review("kwT.week(mon,(k,t)=>{if(t!=='S')kwT.miss(k);else kwT.done(k)});kwT.week(iso(addD(parse(mon),-7)),(k,t)=>{if(t!=='S')kwT.miss(k);else kwT.done(k)})")
    a.ev("(()=>{window.__r=kwPropose(kwWeek(kwT.mon(iso(todayDate())),iso(todayDate())));return 1})()")
    pr=a.ev("(()=>[__r.kind,__r.text])()")
    ok(pr[0]=='behind' and "two weeks in a row" in pr[1] and "What's getting in the way" in pr[1],f'row 21: behind two weeks, says it straight and asks why ({pr[0]})')
    a.close()
    a=review("kwT.week(mon,k=>kwT.done(k));for(let i=0;i<6;i++){const x=iso(addD(todayDate(),-i));kwT.ci(x);Object.assign(days[x],{sleepQ:1,energy:1,feel:1,mood:1,stress:5,sore:5,bed:'01:30',wake:'05:30'})}")
    a.ev("(()=>{window.__r=kwPropose(kwWeek(kwT.mon(iso(todayDate())),iso(todayDate())));return 1})()")
    pr=a.ev("(()=>[__r.kind,__r.text,__r.ch.length])()")
    ok(pr[0]=='easy' and 'Charge' in pr[1],f'row 22: Charge low for days, proposes an easier week ({pr[0]}: {pr[1][:70]})')
    a.close()
    # a sick week: no catch-up proposed
    a=review("kwT.week(mon,(k,t)=>kwT.miss(k));kwT.sick(iso(addD(parse(mon),2)),['Cold or flu'],'moderate')")
    a.ev("(()=>{window.__r=kwPropose(kwWeek(kwT.mon(iso(todayDate())),iso(todayDate())));return 1})()")
    pr=a.ev("(()=>[__r.kind,__r.ch.length])()")
    ok(pr[0]=='sick' and pr[1]==0,'row 19: a sick week brings no catching up')
    ok(not a.errors,'no page errors '+str(a.errors[:2]))
    a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
