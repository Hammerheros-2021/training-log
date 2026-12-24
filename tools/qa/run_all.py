# Run every Keel check in one go and write a short summary to tools/qa/out/summary.txt.
# Run: python3 tools/qa/run_all.py   (add --quick for a faster screen check). Exit 1 if any check fails.
import os,sys,subprocess,time
Q=os.path.dirname(os.path.abspath(__file__))
CHECKS=[('Programme adds up','node',['programme_check.cjs']),('Strength session walk','python3',['journey_walk.py']),('Session rules (swap time, plates, warm-up, niggles)','python3',['session_rules.py']),
 ('Fix 64: one-tap done, plan grid, food card, niggles','python3',['batch64.py']),
 ('Fix 65: Log it, sleep times, check-in','python3',['batch65.py']),
 ('Today opens without a flicker','python3',['first_paint.py']),
 ('Batch 66: staff counts and plain words','python3',['batch66.py']),
 ('Batch 67: niggle rule and how to mend it','python3',['batch67.py']),
 ('Batch 68: log bar, meal picker, self update','python3',['batch68.py']),
 ('Batch 99: start weights, one bedtime, one weekly Charge, Today fills, My food','python3',['batch99.py']),
 ('Nothing logged gets wiped','python3',['logged_safe.py']),('Koach: the week loop (KOACH.md stage A)','python3',['koach_check.py']),('Body map: anatomy render and taps','python3',['bodymap3.py']),('Body map: every muscle shows a state (fix 131)','python3',['bodymap131.py']),('Niggle picker and mobility figure on the anatomy (fix 132)','python3',['bodypick132.py']),('Food says what day it is; a real session in the sick week gets training food (fix 133)','python3',['food133.py']),('Closing a strength session never loses it (fix 130)','python3',['session130.py']),('Food logs with a time you have seen (fix 134)','python3',['logtime134.py']),('Koach Stage B: events and niggle suggestions (fix 135)','python3',['koach135.py']),('IT band advice (fix 136)','python3',['itband136.py']),('Food tile judged on macros, not a percent (fix 140)','python3',['food140.py']),('Koach builds a session from chat (fix 142)','python3',['koach142.py']),('Day painter fills training, no More (fix 143)','python3',['paint143.py']),('Follow-along: starts on play, reads every step, ticks Recover','python3',['followalong_check.py']),('Every guided session played start to finish','python3',['every_session.py']),('Journeys and saving','python3',['journeys.py']),('Every screen looks right','python3',['screen_check.py']+(['--quick'] if '--quick' in sys.argv else [])),
 ('Fix 144: passed bedtime, protein at 100%, the ten repeats','python3',['batch144.py']),
 ('Every button works','python3',['tap_walk.py']),('Awkward dates and times','python3',['dates.py'])]
os.makedirs(Q+'/out',exist_ok=True);rows=[];bad=0
for name,exe,args in CHECKS:
    t=time.time();p=subprocess.run([exe]+[Q+'/'+args[0]]+args[1:],capture_output=True,text=True,cwd=os.path.dirname(os.path.dirname(Q)))
    out=(p.stdout+p.stderr).strip().splitlines();last=[l for l in out if 'fail(s)' in l];n=last[-1].strip() if last else 'did not finish'
    ok=p.returncode==0;bad+=not ok;rows.append(f"{'ok  ' if ok else 'FAIL'} {name}: {n} ({int(time.time()-t)} s)")
    open(f"{Q}/out/{args[0].split('.')[0]}.log",'w').write('\n'.join(out))
s='\n'.join(rows);open(Q+'/out/summary.txt','w').write(s+'\n');print(s);sys.exit(1 if bad else 0)
