# Runs EVERY guided session start to finish, fast-forwarded, so Darren doesn't have to:
#  - every mobility follow-along (each routine, and "Made for today")
#  - every recovery session (breathing, mind, move, hot and cold, pre-game) at every length
# For each one it checks: it starts on its own, every step has words and a time, the voice says each step
# in full (all of the how-to lines), it reaches the end, it logs, and the right Today ring ticks.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
import json
fails=[];n=0
def ok(c,m):
    global n;n+=1
    if not c:print('FAIL '+m);fails.append(m)
SPY="(()=>{window.__said=[];say=(t)=>{window.__said.push(String(t||''));return Promise.resolve()};phoneSay=say;return 1})()"
with browser() as b:
    a=App(b,390,844).open();a.ev(SAMPLE);a.ev(SPY)
    # ---------- mobility follow-alongs ----------
    ids=a.ev("(()=>['today'].concat(ROUTINES.map(r=>r.id)))()")
    for rid in ids:
        r=a.ev(f"""(()=>{{try{{const k=iso(todayDate());days[k]=days[k]||{{}};days[k].mobility=[];window.__said=[];
          if('{rid}'==='today'&&!(mState.today&&mState.today.length))return {{skip:1}};
          startPlayer('{rid}');if(!pl)return {{err:'did not open'}};const name=pl.name;
          const out={{name,steps:pl.steps.length,paused:pl.paused,waiting:!!pl.waiting,bad:[],short:[]}};
          pl.steps.forEach((s,i)=>{{const line=mobLine(i,'ready');const sw=i&&pl.steps[i-1].p===s.p;
            if(!sw)(s.p.cues||[]).forEach(c=>{{if(!line.includes(String(c).trim().replace(/[.!?]$/,'').slice(0,25)))out.bad.push(s.p.name)}});
            if(!s.p.name||!(s.p.hold>0))out.short.push(s.p.name||('step '+i));
            const need=Math.ceil(line.split(/\\s+/).length*0.45)+3;if(!sw&&AUD.voice&&kqReadyFor(i)<need)out.short.push(s.p.name+' get-ready too short to hear it')}});
          let guard=0;while(pl&&guard++<500){{pl.done=Math.max(pl.done,600);pl.left=0;nextPhase()}}
          return out}}catch(e){{return {{err:String(e)}}}}}})()""")
        if r.get('skip'):continue
        a.wait(300)
        if 'err' in r:ok(False,f'follow-along {rid}: {r["err"]}');continue
        nm=r['name']
        ok(not r['paused'] and not r['waiting'],f'{nm}: starts on play without pressing anything')
        ok(not r['bad'],f'{nm}: voice says every how-to line ({sorted(set(r["bad"]))[:4]})')
        ok(not r['short'],f'{nm}: every step has a name, a time and enough get-ready time ({r["short"][:3]})')
        lg=a.ev("(()=>{const d=days[iso(todayDate())]||{};return [(d.mobility||[]).length,k126Rec(d)]})()")
        ok(lg[0]>=1,f'{nm}: logged when finished ({lg[0]})');ok(lg[1],f'{nm}: Recover ticks on Today')
        a.ev("(()=>{try{closePlayer()}catch(e){}return 1})()")
    # ---------- recovery sessions ----------
    progs=a.ev("(()=>PROGS.map(p=>[p.id,p.name,p.lens.map(l=>l[1])]))()")
    for pid,pname,lens in progs:
        for v in lens:
            r=a.ev(f"""(()=>{{try{{const k=iso(todayDate());days[k]=days[k]||{{}};days[k].recovery=[];window.__said=[];
              rpStart('{pid}',{json.dumps(v)});if(!PL)return {{err:'did not open'}};
              const out={{steps:PL.steps.length,paused:PL.paused,bad:[],total:PL.steps.reduce((a,s)=>a+(+s.s||0),0)}};
              for(let i=0;i<PL.steps.length&&PL;i++){{const s=PL.steps[i];if(!(s.s>0)||!s.t)out.bad.push('step '+i+' has no time or words');window.__said=[];rpGo(i);
                const heard=window.__said.join(' ');const br=['in','hold','out'].includes(s.k);
                if(!s.quiet&&!br&&!s.intro&&!(heard.includes(s.t)&&(!s.c||heard.includes(String(s.c).slice(0,25)))))out.bad.push('"'+s.t+'" not said in full')}}
              if(PL)rpFinish();out.end=!!document.querySelector('[data-plfeel]');
              const btn=document.querySelector('[data-plfeel="4"]');if(btn)btn.click();return out}}catch(e){{return {{err:String(e)}}}}}})()""")
            a.wait(500)
            tag=f'{pname} ({v})'
            if 'err' in r:ok(False,f'{tag}: {r["err"]}');continue
            ok(not r['paused'],f'{tag}: starts on its own')
            ok(not r['bad'],f'{tag}: every step has a time, words, and the voice says it ({r["bad"][:3]})')
            ok(r['end'],f'{tag}: reaches the end screen')
            lg=a.ev("(()=>{const d=days[iso(todayDate())]||{};return [(d.recovery||[]).length,k126Rec(d),k126Mind(d)]})()")
            ok(lg[0]>=1,f'{tag}: logged when finished')
            ok(lg[1] or lg[2],f'{tag}: ticks Recover or Mind on Today')
            a.ev("(()=>{try{rpClose()}catch(e){}return 1})()")
    ok(not a.errors,f'no page errors {a.errors[:3]}')
    print(f'{len(ids)} follow-alongs and {sum(len(p[2]) for p in progs)} recovery sessions run')
print(f"{n-len(fails)} of {n} checks passed, {len(fails)} fail(s)");sys.exit(1 if fails else 0)
