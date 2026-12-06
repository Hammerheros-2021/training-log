# Quality check: awkward times and dates.
# Opens the app with the phone's clock set to: just before and just after midnight on a Sunday (week change),
# the last night and first morning of a month, New Year, and the clocks going back/forward,
# then checks today is the right day everywhere, nothing errors, and the screens still look right.
# Run: python3 tools/qa/dates.py   Exit 1 if anything is found.
import os,sys,datetime
from kqharness import *
J=open(Q+'/screen_checks.js').read()
TIMES=[('Sunday 23:58','2026-12-13T23:58:00'),('Monday 00:03','2026-12-14T00:03:00'),('last night of the month 23:30','2026-12-31T23:30:00'),
 ('New Year morning 06:15','2027-01-01T06:15:00'),('first of the month 05:30','2027-02-01T05:30:00'),('clocks go forward, 03:10','2027-03-28T03:10:00'),('clocks go back, 01:30','2027-10-31T01:30:00')]
PICK=[s for s in SCREENS if s[0] in ('Today','Checked in','Food today','Progress','Plan week, day +0','Plan week, day +1','Plan day page, day +0','Plan month')]
def main():
    lines=[]
    with browser() as b:
        for label,t in TIMES:
            app=App(b,360,clock=t).open()
            app.ev(SAMPLE);set_look(app,'keellight')
            want=t[:10];got=app.ev("iso(todayDate())")
            if got!=want:lines.append(f'FAIL {label}: the app thinks today is {got}, it is {want}')
            goto(app,'#dashboard','');hdr=app.ev("(()=>[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<110&&r.height>0&&!e.closest('nav')&&[...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim())}).map(e=>e.textContent.trim()).join(' ').slice(0,120))()")
            dd=datetime.date.fromisoformat(want)
            if str(dd.day) not in (hdr or ''):lines.append(f'FAIL {label}: Today header doesn\'t show day {dd.day} ("{hdr}")')
            for name,hs,ex in PICK:
                goto(app,hs,ex)
                for p in app.ev(J) or []:lines.append(f'FAIL {label}, {name}: {p}')
            goto(app,'#training',"tView='plan';P3WK.sel=iso(todayDate());")
            tl=app.ev("(()=>{const p=document.querySelector('.p3peek');return p?p.textContent.slice(0,40):''})()")
            if tl and not tl.startswith('Today'):lines.append(f'FAIL {label}: Plan doesn\'t label today\'s card "Today" ("{tl}")')
            try:
                app.ev("(()=>{P2CIK=iso(todayDate());p1CiOpen();return 1})()");app.wait(400)
                ck=app.ev("P1.ci&&P1.ci.k");
                if ck!=want:lines.append(f'FAIL {label}: the check-in opens for {ck}, not today ({want})')
            except Exception as e:lines.append(f'FAIL {label}: check-in won\'t open ({str(e)[:80]})')
            for e in app.errors[:5]:lines.append(f'FAIL {label}: page error: {e[:160]}')
            app.close()
    lines=list(dict.fromkeys(lines))
    os.makedirs(Q+'/out',exist_ok=True);open(Q+'/out/dates.txt','w').write('\n'.join(lines)+'\n')
    print('\n'.join(lines) or 'ok  every date and time works');print(f'\n{len(lines)} fail(s)');sys.exit(1 if lines else 0)
if __name__=='__main__':main()
