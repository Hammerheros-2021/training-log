# Batch 67: niggle rule after Evan's check. Ease from 3 (2 for hamstring, calf, groin), override up to 4, 5 or more rests that part and trains the rest,
# 8 or more is seen first, mobility keeps off it, and the mend sheet says what to do and not do. Run: python3 tools/qa/batch67.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
with browser() as b:
    a=App(b,360,780,stub='sbstub_db.js',clock='2026-12-07T18:00:00').open();a.ev(SAMPLE)
    a.ev("(()=>{const g=Storage.prototype.getItem;Storage.prototype.getItem=function(x){if(String(x).startsWith('kqnigon:')&&g.call(this,'__nodef')!=='1'&&g.call(this,'kqnigsaid:'+String(x).slice(8))!=='1')return '1';return g.call(this,x)};return 1})()")  # Stage B: these checks test the swaps once you've said yes
    a.ev("(()=>{window.setN=(k,o)=>{days={};logs={};Object.entries(o).forEach(([i,n])=>{const q=iso(addD(parse(k),-i));days[q]={date:q,niggles:n.map(([area,pain])=>({area,pain,side:'Left'}))}})};return 1})()")
    K="iso(todayDate())"
    st=lambda o:a.ev("(()=>{setN(%s,%s);const k=%s,n=kqNigTop(k);return {act:!!(n&&n.act),ar:kqAround(k)}})()"%(K,o,K))
    H,Q,SH='Hamstring','Quad','Shoulder'
    for o,act,ar in (("{0:[['Quad',2]]}",0,None),("{0:[['Hamstring',2]]}",1,None),("{0:[['Calf / Achilles',2]]}",1,None),("{0:[['Groin / adductor',2]]}",1,None),("{0:[['Hamstring',1]]}",0,None),
        ("{0:[['Quad',3]]}",1,None),("{0:[['Quad',2]],1:[['Quad',2]]}",1,None),("{0:[['Quad',5]]}",1,'legs'),("{0:[['Lower back',5]]}",1,'back'),("{0:[['Shoulder',5]]}",1,'top'),
        ("{0:[['Shoulder',5],['Knee',3]]}",1,'rest'),("{0:[['Knee',8]]}",1,'rest'),("{0:[['Other',5]]}",1,'rest')):
        r=st(o);ok(bool(r['act'])==bool(act) and r['ar']==ar,f'{o} -> {r}')
    r=a.ev("(()=>{const k=%s;setN(k,{1:[['Hamstring',2]]});Object.assign(days[k]={date:k},{bed:'23:00',wake:'07:00',sleepQ:4,energy:4,mood:4,stress:2,sore:2});const one=kqNig(k)[0].act;setN(k,{2:[['Hamstring',2]]});days[k]={date:k,bed:'23:00',wake:'07:00',sleepQ:4,energy:4,mood:4,stress:2,sore:2};return [one,!!(kqNig(k)[0]||{}).act]})()"%K);ok(r==[True,False],'hamstring stays eased one clear day, free after two '+str(r))
    r=a.ev("(()=>{const k=%s;localStorage.setItem('__nodef','1');setN(k,{0:[['Quad',4]]});const f=kqNigOff(k);days[k].niggles[0].pain=5;const g=kqNigOff(k);localStorage.removeItem('__nodef');return [f,g]})()"%K);ok(r==[True,True],'Stage B: at 4 and at 5 the swap is only suggested until you say yes')
    for area,bad in (('Hamstring','deadlift|squat|nordic|calf raise|bridge|sprint|accel|hop|bound|copenhagen'),('Calf / Achilles','deadlift|squat|nordic|calf raise|sprint|accel|hop|bound'),('Lower back','deadlift|squat|overhead|shoulder press|swing'),('Shoulder','press|row|pull-apart|deadlift|plank|nordic')):
        r=a.ev("""(()=>{const out=[];const re=/%s/i;for(let i=0;i<112;i++){const d=addD(START,i),k=iso(d),p=planFor(d);if(!p||p.type==='R')continue;setN(k,{0:[['%s',6]]});
          if(p.type==='S')p3PlanWorkout(k).exercises.forEach(e=>{if(re.test(e.name))out.push(k+' '+e.name)});
          const sf=sessionForm;sessionForm=()=>'';let h='';try{h=kqCarefulRun(sessionHTML(d,p),p,k)}finally{sessionForm=sf}const t=document.createElement('template');t.innerHTML=h;const x=[...t.content.querySelectorAll('.sbody .nm')].map(z=>z.textContent);if(!x.length||x.some(z=>re.test(z)||/easy run|threshold/i.test(z)))out.push(k+' '+p.type+' '+x.join(','))}return out})()"""%(bad,area))
        ok(not r,f'{area} at 6: nothing in 16 weeks loads it '+str(r[:2]))
    r=a.ev("(()=>{let k;for(let i=0;i<7;i++){const d=addD(todayDate(),-i);if(planFor(d).type==='S'){k=iso(d);break}}setN(k,{});const w=p3PlanWorkout(k);logs[k]={date:k,type:'S',slot:'S',status:'done',dur:60,rpe:7,sets:w.programme.plan.weeks[0].days[0].items.map(it=>({ex:it.ex,done:[{kg:50,reps:8}]}))};days[k]={date:k,niggles:[{area:'Hamstring',pain:6}]};const v=p3PlanWorkout(k);return v.programme.plan.weeks[0].days[0].items.map(i=>i.ex).join()===w.programme.plan.weeks[0].days[0].items.map(i=>i.ex).join()})()");ok(r,'a niggle logged after training leaves the logged sets alone')
    for area in a.ev("AREAS"):
        for p in (3,6,9):
            a.ev("(()=>{setN(%s,{0:[['%s',%d]]});render();kqCareSheet('%s');return 1})()"%(K,area,p,area));t=a.js("document.querySelector('#p1Host').innerText")
            ok("Don't" in t and 'Get it seen' in t and 'undefined' not in t and ('Ready for more' in t)==(p<8),f'mend sheet {area} {p}')
            r=a.ev("(()=>{const f=todayFocus();const ids=buildRoutine(f.w,f.avoid,15);return [ids.length,ids.filter(id=>P(id).regs.some(r=>(AREA_REGS['%s']||[]).includes(r)&&id!=='breath')).length]})()"%area);ok(r[0]>=4 and r[1]==0,f'mobility keeps off {area} at {p}: {r}')
    a.ev("(()=>{p1Sheet(null);setN(%s,{});render();P3NG={area:'Calf / Achilles',side:'Left',pain:4,note:''};p3NgSheet();return 1})()"%K);a.pg.click('[data-p3ngsave]');a.wait(900);ok('Mend your calf' in a.js("(document.querySelector('#p1Host')||{innerText:''}).innerText"),'saving a niggle opens the advice')
    a.pg.click('[data-kqcmob]');a.wait(600);ok(a.js("location.hash")=='#mobility','advice leads to mobility')
    goto(a,'#dashboard','');ok('eased for the calf' in a.js("document.querySelector('.pmMsg').innerText") or 'Rest day' in a.js("document.querySelector('.pmMsg').innerText"),'Today says the same')
    ok(not a.errors,'no page errors '+str(a.errors[:2]));a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
