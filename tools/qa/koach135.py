# Koach Stage B (fix 135): events by type, target or regular; week eases around them; food by type; niggle swaps are suggested, not made
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
# find the next planned strength day at least 3 days out, put events around it
SETUP="""((name,kind,big,off,time)=>{let d=addD(todayDate(),3);for(let i=0;i<30;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre){const k=iso(x);delete logs[k];try{localStorage.removeItem('k135pv:'+k)}catch(e){}
  const ev={id:'t'+Math.random().toString(36).slice(2,7),name,kind,date:iso(addD(x,off)),time:time||'14:00',big,travel:'no',gels:false};meta.events={list:[ev]};return k}}})"""
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look)
        # regular match the day after a strength day: that day is "fresh", about 60%
        k=a.ev(f"({SETUP})('League match v Drumkeerin','Football or GAA match',null,1)")
        r=a.ev(f"(()=>{{const x=k135Line('{k}');const w=p3PlanWorkout('{k}');return [x&&x.head,w&&w.primer,w&&w.programme.plan.weeks[0].days[0].items.length,k135Big(evList()[0]),/primer today/.test(x.body)]}})()")
        ok(r==['Fresh for tomorrow.','full',4,'regular',True],f'{look}: day before a regular match is a full primer: {r}')
        a.ev(f"(()=>{{sel=parse('{k}');goto('#plan');return 1}})()") if False else None
        goto(a,'#training',f"sel=parse('{k}');");a.wait(1200)
        t=a.js("(document.querySelector('main')||document.body).innerText")
        ok('Fresh for tomorrow.' in t and 'Primer' in t and 'Best done between' in t and 'Heavy day ahead' in t,f'{look}: Plan shows the primer, its window and the farm question')
        if OUT:
            a.js("(document.querySelector('.k135tag')||document.body).scrollIntoView({block:'center'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/eve_{look}.png')
        a.js("document.querySelector('[data-k135pv=heavy]').click()");a.wait(900)
        r=a.ev(f"(()=>{{const w=p3PlanWorkout('{k}');return [w.primer,w.programme.plan.weeks[0].days[0].items.map(x=>x.ex)]}})()");ok(r[0]=='short' and len(r[1])==2,f'{look}: heavy farm day ahead gives the short primer {r}')
        if OUT:
            a.js("(document.querySelector('.k135tag')||document.body).scrollIntoView({block:'center'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/eveheavy_{look}.png')
        # target Hyrox: two days out 70%, eve 40% with carb-up, day after rest
        k=a.ev(f"({SETUP})('Hyrox Dublin','Hyrox',null,2)")
        r=a.ev(f"(()=>{{const e=evList()[0];const x=k135Line('{k}');return [x&&x.head,p3PlanWorkout('{k}').k135,k135Big(e)]}})()");ok(r==['Two days out.',70,'target'],f'{look}: target Hyrox two days out: {r}')
        k=a.ev(f"({SETUP})('Hyrox Dublin','Hyrox',null,1)")
        r=a.ev(f"(()=>{{const x=k135Line('{k}');const pc=p3PlanWorkout('{k}').primer;sel=parse('{k}');const c=nutTarget('carbs',dayTypeFor('{k}')).t;return [x.head,pc,/Carb-rich/.test(x.body),c,DAYT.match.carbs]}})()")
        ok(r[0]=='Big day tomorrow.' and r[1]=='full' and r[2] and r[3]==r[4],f'{look}: eve of target Hyrox: primer, carb up to match carbs {r}')
        k=a.ev(f"({SETUP})('Leitrim 10K','10K','target',1,'10:00')")
        r=a.ev(f"(()=>{{const w=p3PlanWorkout('{k}');return [w.programme.plan.weeks[0].days[0].title,w.exercises.map(x=>x.name)]}})()");ok(r[0]=='Shakeout',f'{look}: day before a 10K is a shakeout run {r}')
        k=a.ev(f"({SETUP})('Hyrox Dublin','Hyrox',null,-1)")
        r=a.ev(f"(()=>k135Line('{k}').head)()");ok(r=='Well done on Hyrox Dublin.',f'{look}: day after a target: rest line ({r})')
        # food by type on the day
        k=a.ev(f"({SETUP})('Leitrim 10K','10K','target',0,'10:00')")
        r=a.ev(f"(()=>{{sel=parse('{k}');return [nutTarget('carbs','match').t,DAYT.training.carbs,k135Line('{k}').head]}})()");ok(r[0]==r[1] and r[2]=='Leitrim 10K today.',f'{look}: 10K day eats like a training day {r}')
        k=a.ev(f"({SETUP})('Dublin Marathon','Marathon','target',0,'09:00')")
        r=a.ev(f"(()=>{{sel=parse('{k}');return [nutTarget('carbs','match').t,DAYT.match.carbs]}})()");ok(r[0]==round(r[1]*1.3),f'{look}: marathon day carbs up 30% {r}')
        # quick add form guesses target or regular from the name, and saves it
        a.ev("(()=>{K106.name='';K106.date='';K106.time='';K106.big=null;K106.bigSet=false;k106Form();return 1})()");a.wait(400)
        a.pg.fill('#k106n','League match v Kiltyclogher');a.wait(200)
        ok(a.js("document.querySelector('[data-k135qb=regular]').getAttribute('aria-pressed')")=='true',f'{look}: match guessed as regular')
        a.pg.fill('#k106n','Hyrox Belfast');a.wait(200)
        ok(a.js("document.querySelector('[data-k135qb=target]').getAttribute('aria-pressed')")=='true',f'{look}: Hyrox guessed as target')
        if OUT:a.pg.screenshot(path=f'{OUT}/form_{look}.png')
        a.ev("(()=>{p1Sheet(null);meta.events={list:[]};return 1})()")
        # niggles: suggested, not made
        a.ev("(()=>{const k=iso(todayDate());days[k]=days[k]||{date:k};days[k].niggles=[{area:'Hamstring',side:'Right',pain:4,m:'hams'}];delete logs[k];try{localStorage.removeItem('kqnigon:'+k);localStorage.removeItem('kqnigsaid:'+k)}catch(e){}return 1})()")
        r=a.ev("(()=>{const k=iso(todayDate());return [kqCareful(k),kqNigOff(k)]})()");ok(r==[False,True],f'{look}: hamstring 4/10: nothing swapped until you say yes {r}')
        goto(a,'#training',"sel=todayDate();");a.wait(1200);t=a.js("(document.querySelector('main')||document.body).innerText")
        ok('Yes, swap it' in t,f'{look}: Plan offers "Yes, swap it"')
        if OUT:
            a.js("(document.querySelector('[data-kqnig]')||document.body).scrollIntoView({block:'center'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/nig_{look}.png')
        a.js("document.querySelector('[data-kqnig=on]').click()");a.wait(800)
        r=a.ev("(()=>{const k=iso(todayDate());return kqNigOff(k)})()");ok(r==False,f'{look}: tapping yes applies the swap')
        a.ev("(()=>{const k=iso(todayDate());days[k].niggles=[{area:'Hamstring',side:'Right',pain:6,m:'hams'}];try{localStorage.removeItem('kqnigon:'+k)}catch(e){}return 1})()")
        r=a.ev("(()=>{const k=iso(todayDate());return [kqAround(k),kqNigLine(k,'S').t]})()");ok(r[0] is None and 'Want the swap?' in r[1],f'{look}: 6/10: suggested, not forced: {r[1][:90]!r}')
        ok(not a.errors,f'{look}: no errors {a.errors[:1]}');a.close()
    # under 18 hours to go: just a loosen
    a=App(b,390,844,clock='2026-12-23T18:00:00').open();a.ev(SAMPLE)
    r=a.ev("(()=>{const k=iso(todayDate());meta.events={list:[{id:'x',name:'Club match',kind:'Football or GAA match',date:iso(addD(todayDate(),1)),time:'11:00',travel:'no',gels:false}]};const P=k135PrimerOf(k);return [P&&P.late,P&&P.v]})()")
    ok(r==[True,'min'],f'match at 11am tomorrow, 6pm now: too close, just a loosen {r}')
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
