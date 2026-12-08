# Today comes up finished: the old layout never shows and the norm pill doesn't change after it appears. Run: python3 tools/qa/first_paint.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
REC="""(()=>{window.__fr=[];let last='';const f=()=>{const ch=new MessageChannel();ch.port1.onmessage=()=>{const n=document.querySelector('.pmNorm'),o=document.querySelector('section.p3rings'),m=document.querySelector('.pmMsg'),r=n&&n.getBoundingClientRect();const s=JSON.stringify([n?n.textContent:'',r?Math.round(r.width):0,o&&o.getBoundingClientRect().height>0?'old layout':'',o?(m?1:'no message'):'']);if(s!==last){last=s;window.__fr.push(JSON.parse(s))}};ch.port2.postMessage(0);requestAnimationFrame(f)};requestAnimationFrame(f)})()"""
fails=[]
with browser() as b:
    a=App(b,384,832,stub='sbstub_db.js').open();a.ev(SAMPLE)
    a.ev("(()=>{const E=[];for(const k in days)E.push({user_id:'u1',kind:'day',key:k,data:days[k]});for(const k in logs)E.push({user_id:'u1',kind:'log',key:k,data:logs[k]});localStorage.setItem('__kqdb',JSON.stringify({entries:E}));return 1})()")
    a.pg.add_init_script(REC);a.pg.goto('http://localhost/p3/');a.wait(4000);a.js("location.hash='#training'");a.wait(600);a.js("location.hash='#dashboard'");a.wait(1000)
    fr=a.js('window.__fr');pills={tuple(f[:2]) for f in fr if f[0]}
    if any(f[2] for f in fr):fails.append('old Today layout flashes')
    if any(f[3]=='no message' for f in fr):fails.append("Koach's message comes in late")
    if len(pills)!=1:fails.append('norm pill changes after it appears: '+str(pills))
    fails+=a.errors;a.close()
for f in fails:print('FAIL',f)
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
