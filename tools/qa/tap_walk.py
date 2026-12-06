# Quality check: tap every button.
# On every main screen and every sheet, taps each button in turn (from a fresh screen each time) and checks:
# no page error, the tap does something, and anything it opens can be closed again.
# Then runs the screen checks on whatever the tap opened, so sheets two taps deep get checked too.
# Skips buttons that delete, sign out, share, or need the microphone or camera.
# Run: python3 tools/qa/tap_walk.py   Exit 1 if anything is found. Writes tools/qa/out/tap_walk.txt
import os,sys
from kqharness import *
J=open(Q+'/screen_checks.js').read()
SKIP=r"delete|remove|sign out|log out|reset|clear all|leave team|share|speak|say it|dictate|camera|snap|photo|upload|import|download|export|install|copy|send feedback|email"
LIST=("(()=>{const sh=document.querySelector('#p1Host .ksheet,.vsheet,.plwrap,.p3wsheet');const root=sh||document.body;"
 "const bs=[...root.querySelectorAll('button,[role=button],a[href^=\"#\"],summary')].filter(b=>{const r=b.getBoundingClientRect();if(r.width<4||r.height<4)return false;"
 "for(let p=b;p&&p!==document.documentElement;p=p.parentElement){const q=getComputedStyle(p);if(q.display==='none'||q.visibility==='hidden'||+q.opacity===0)return false}"
 "if(!sh&&b.closest('nav'))return false;return true});"
 "window.__kqB=bs;return bs.map(b=>((b.getAttribute('aria-label')||b.textContent||b.id||b.className)+'').trim().replace(/\\s+/g,' ').slice(0,40))})()")
TAP=("(i=>{const b=window.__kqB[i];if(!b)return 'gone';window.__kqM=0;const mo=new MutationObserver(m=>{window.__kqM+=m.length});mo.observe(document.body,{subtree:true,childList:true,attributes:true,characterData:true});window.__kqMO=mo;"
 "window.__kqH=location.hash;b.scrollIntoView({block:'center'});b.click();return 'ok'})")
AFTER=("(()=>{window.__kqMO&&window.__kqMO.disconnect();const sh=document.querySelector('#p1Host .ksheet,.vsheet,.plwrap,.p3wsheet');return {m:window.__kqM,hash:location.hash!==window.__kqH,sheet:!!sh}})()")
CLOSE=("(()=>{const x=document.querySelector('#p1X,#vClose,.plwrap .x,.p3wsheet .x,[data-close],.ksheet [aria-label=Close]');if(x){x.click();return 'x'}return 'none'})()")
GONE="(()=>!document.querySelector('#p1Host .ksheet,.vsheet,.plwrap'))()"
def main():
    lines=[];seen=set()
    with browser() as b:
        app=App(b,360).open();app.ev(SAMPLE);set_look(app,'keellight')
        app.ev("window.open=()=>null;navigator.share=undefined;1")
        starts=[(n,h,e,None) for n,h,e in SCREENS if not n.startswith('Plan week, day') or n in ('Plan week, day +0','Plan week, day +1','Plan week, day +3')]
        starts=[s for s in starts if not s[0].startswith('Plan day page') or s[0] in ('Plan day page, day +0','Plan day page, day +1','Plan day page, day -1')]
        starts+=[(n,'#dashboard','',js) for n,js in SHEETS]
        for name,hs,ex,js in starts:
            def fresh():
                app.ev("(()=>{try{P3W.on=false;P3W.fin=false}catch(e){}document.querySelectorAll('.plwrap').forEach(n=>n.remove());const x=document.querySelector('#p1X');x&&x.click();return 1})()")
                goto(app,hs,ex)
                if js:app.ev(f"(()=>{{{js};return 1}})()");app.wait(400)
            fresh();labels=app.ev(LIST) or []
            for i,lab in enumerate(labels):
                import re
                if re.search(SKIP,lab,re.I) or not lab:continue
                key=(name.split(',')[0],lab)
                if key in seen:continue
                seen.add(key);fresh();cur=app.ev(LIST) or []
                if i>=len(cur) or cur[i]!=lab:continue
                n0=len(app.errors)
                try:app.ev(f"{TAP}({i})");app.wait(450);r=app.ev(AFTER)
                except Exception as e:lines.append(f'FAIL {name} > "{lab}": tap broke the test ({str(e)[:80]})');continue
                if len(app.errors)>n0:lines.append(f'FAIL {name} > "{lab}": page error: {app.errors[-1][:160]}')
                if not(r['m'] or r['hash'] or r['sheet']):lines.append(f'FAIL {name} > "{lab}": tapping it does nothing')
                if r['sheet'] and not js:
                    for p in app.ev(J) or []:lines.append(f'FAIL {name} > "{lab}" (opens a sheet): {p}')
                    c=app.ev(CLOSE);app.wait(350)
                    if c=='none':lines.append(f'FAIL {name} > "{lab}": the sheet it opens has no close button')
                    elif not app.ev(GONE) and not (app.ev("(()=>{const d=[...document.querySelectorAll('.plwrap button,#p1Host button')].find(b=>b.textContent.trim()==='Done');if(!d)return false;d.click();return true})()") and (app.wait(400) or app.ev(GONE))):lines.append(f'FAIL {name} > "{lab}": the close button doesn\'t close the sheet')
        app.close()
    lines=list(dict.fromkeys(lines))
    os.makedirs(Q+'/out',exist_ok=True);open(Q+'/out/tap_walk.txt','w').write('\n'.join(lines)+'\n')
    print('\n'.join(lines) or 'ok  every button works');print(f'\n{len(lines)} fail(s) from {len(seen)} buttons');sys.exit(1 if lines else 0)
if __name__=='__main__':main()
