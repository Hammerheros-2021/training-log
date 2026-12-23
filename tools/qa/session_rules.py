# Session rules from Darren's sessions (fix 57): enough time to get into position and swap sides on every hold,
# no plate picture, warm-up only before the first set, and Koach changes the session round a niggle.
# Run: python3 tools/qa/session_rules.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
fails=[]
with browser() as b:
    a=App(b,360,780,clock='2026-12-07T06:00:00').open();a.ev(SAMPLE)
    a.ev("(()=>{const g=Storage.prototype.getItem;Storage.prototype.getItem=function(x){if(String(x).startsWith('kqnigon:')&&g.call(this,'__nodef')!=='1'&&g.call(this,'kqnigsaid:'+String(x).slice(8))!=='1')return '1';return g.call(this,x)};return 1})()")  # Stage B: these checks test the swaps once you've said yes
    r=a.ev("""(()=>{const out=[];for(let i=-60;i<120;i++){const x=addD(todayDate(),i);const p=planFor(x);if(!p||p.type!=='S'||p.pre)continue;p3PWOpen(iso(x));
      P3W.items.forEach((it,j)=>{if(kqKind(j)!=='time')return;const t=kqSetupSecs(it);if(t.lead<5)out.push(iso(x)+' '+kqName(j)+': only '+t.lead+' s to get into position');if(kqSide(it)&&t.swap<10)out.push(iso(x)+' '+kqName(j)+': only '+t.swap+' s to swap sides')});
      if(P3W.sets.some(s=>s.some(z=>+z.kg>20))&&p3PlateSVG(60))out.push('plate picture is back');
      P3W.sets[0][0].done=true;P3W.ov=true;if(/Warm-up first/.test(kqOverview(kqSteps())))out.push(iso(x)+': warm-up shows after the first set');P3W.sets[0][0].done=false;P3W.on=false}
      return out})()""")
    fails+=r
    f=a.ev("""(()=>{const out=[];const fl=new Set(['couch','pigeon','openbook','needle','fig4','hamstrap','adductor','hipflexor','twist','wgs']);
      POSES.filter(p=>p.sides).forEach(p=>{pl={steps:[{p,side:'Left'},{p,side:'Right'}],i:1};const s=kqReadyFor(1);if(s<(fl.has(p.id)?10:6))out.push('follow-along '+p.name+': only '+s+' s to swap sides')});pl=null;return out})()""")
    fails+=f
    a.ev("(()=>{const t=todayDate();delete logs[iso(t)];[0,1,2].forEach(i=>{const k=iso(addD(t,-i));days[k]=days[k]||{date:k};days[k].niggles=[{area:'Calf / Achilles',side:'Right',pain:3,kind:'Niggle'}]});return 1})()")
    n=a.ev("""(()=>{const out=[];for(let i=0;i<120;i++){const x=addD(todayDate(),i);const p=planFor(x);if(!p||p.type!=='S'||p.pre)continue;
      const w=p3PlanWorkout(iso(x));const nm=w.exercises.filter(e=>w.programme.plan.weeks[0].days[0].items.some(it=>it.ex===e.id)).map(e=>e.name).join(',');if(/pogo|hurdle hop|bound/i.test(nm))out.push(iso(x)+': calf niggle but jumps still in ('+nm+')');if(!kqNigLine(iso(x),'S'))out.push(iso(x)+': no Koach line for the calf');break}return out})()""")
    fails+=n;fails+=a.errors;a.close()
for x in fails:print('FAIL',x)
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
