# Quality check: how every screen and sheet looks.
# Every main screen, every plan day (Week and Day view), the main sheets and the session screens,
# in Keel and Keel light, at 360, 390 and 412 px, plus "large text" (280 px, like text size turned up),
# with sample data, with long words, and as a brand-new user with nothing logged.
# Looks for: things on top of each other, text cut off, anything off the edge of the screen, text too faint to read,
# main buttons not style B, rings not in the Keel gradient, picks not blue.
# Run: python3 tools/qa/screen_check.py [--quick]   Exit 1 if anything is found. Writes tools/qa/out/screen_check.txt
import os,sys,collections
from kqharness import *
J=open(Q+'/screen_checks.js').read()
QUICK='--quick' in sys.argv
RUNS=[(360,'sample',SAMPLE),(390,'sample',SAMPLE),(412,'sample',SAMPLE),(280,'sample, large text',SAMPLE),(360,'long words',LONG),(360,'new user, nothing logged',EMPTY)]
if QUICK:RUNS=RUNS[:1]+RUNS[3:4]
def main():
    found=collections.OrderedDict();errs=set()
    with browser() as b:
        for w,label,data in RUNS:
            app=App(b,w).open();app.ev(data)
            for look in LOOKS:
                set_look(app,look)
                for name,hs,ex in SCREENS:
                    goto(app,hs,ex)
                    for p in app.ev(J) or []:found.setdefault((name,p),[]).append(f'{w}px {look} {label}')
                for name,js in SHEETS:
                    goto(app,'#dashboard','')
                    try:app.ev(f"(()=>{{{js};return 1}})()")
                    except Exception as e:found.setdefault((name,'could not open: '+str(e)[:80]),[]).append(f'{w}px {look} {label}');continue
                    app.wait(500)
                    for p in app.ev(J) or []:found.setdefault((name,p),[]).append(f'{w}px {look} {label}')
                    app.ev("(()=>{try{P3W.on=false;P3W.fin=false}catch(e){}try{if(typeof pl!=='undefined'&&pl){pl=null}}catch(e){}const x=document.querySelector('#p1X,.plwrap .x,#vClose');x&&x.click();document.querySelectorAll('.plwrap').forEach(n=>n.remove());return 1})()")
            errs.update(app.errors);app.close()
    lines=[]
    for (name,p),where in found.items():
        lines.append(f'FAIL {name}: {p}   [{len(where)}x: {where[0]}{" …" if len(where)>1 else ""}]')
    for e in sorted(errs)[:20]:lines.append('FAIL page error: '+e[:200])
    os.makedirs(Q+'/out',exist_ok=True);open(Q+'/out/screen_check.txt','w').write('\n'.join(lines)+'\n')
    print('\n'.join(lines) or 'ok  every screen looks right');n=len(lines);print(f'\n{n} fail(s)');sys.exit(1 if n else 0)
if __name__=='__main__':main()
