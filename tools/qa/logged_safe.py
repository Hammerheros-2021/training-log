# Quality check: what's logged is never wiped or made up (fix 63).
# Paint the hours keeps said or typed hours; Just say it logs; the sleep bar starts unset; a skipped follow-along logs nothing;
# small niggles count; messages show above sheets; the Balance sheet scrolls; Excel button readable.
# Run: python3 tools/qa/logged_safe.py   Exit 1 if anything breaks.
import sys,json
from kqharness import *
T="iso(todayDate())";Y="iso(addD(todayDate(),-1))"
F="['farmHrs','deskHrs','carHrs','familyHrs','farm'].map(x=>days[%s][x])"
def main():
    f=0
    def ok(c,m):
        nonlocal f;f+=0 if c else 1;print(('ok   ' if c else 'FAIL ')+m)
    with browser() as b:
        a=App(b,360,740).open();a.ev(SAMPLE);set_look(a,'keellight');a.ev("(()=>{location.hash='#dashboard';render();return 1})()");a.wait(400)
        def day(o):a.ev(f"(()=>{{days[{Y}]={{date:{Y},...{json.dumps(o)}}};p3PaintOpen({Y},false);return 1}})()");a.wait(250)
        def save():a.pg.click('[data-p3ptsave]');a.wait(400);return a.ev(F%Y)
        H=dict(blocks=[],farm=2,farmHrs=8,deskHrs=2,carHrs=2,familyHrs=0)
        day(H);r=save();ok(r==[8,2,2,0,2],f'typed hours, open and Save: kept {r}')
        a.ev(f"(()=>{{p3PaintOpen({Y},false);return 1}})()");a.wait(200);r=save();ok(r==[8,2,2,0,2],f'open and Save again: kept {r}')
        day({**H,'farmHrs':7.5,'carHrs':.5,'farm':4});r=save();ok(r==[7.5,2,.5,0,4],f'half hours kept {r}')
        day({**H,'farmHrs':14,'familyHrs':6});r=save();ok(r==[14,2,2,6,2],f'more hours than boxes kept {r}')
        day(H);a.ev("(()=>{const h=Object.keys(P3PNT.hrs).find(x=>P3PNT.hrs[x]==='farm');delete P3PNT.hrs[h];p3PaintDraw();return 1})()");r=save();ok(r[:4]==[7,2,2,0],f'clear one farm hour: {r}')
        day(H);a.ev("(()=>{P3PNT.hrs={};p3PaintDraw();return 1})()");r=save();ok(r[:4]==[0,0,0,0],f'clear everything on purpose: {r}')
        day(dict(blocks=[{'from':'08:00','to':'11:00','type':'Farm','phys':'hard'}],farm=2,farmHrs=6));r=save();ok(r[0]==6,f'3 h painted then 6 h said: {r[0]} h')
        day(dict());r=save();ok(r[0]==0,'empty day still saves')
        # Just say it
        a.ev("(()=>{window.__p='';sample={json:async p=>{window.__p=p;return {checkin:{farmHrs:6,farm:2,workDay:'today'},water:null,summary:'Farm 6 h logged'}}};return 1})()")
        a.js("document.querySelector('[data-pmplus]').click()");a.wait(200);a.pg.click('[data-pmlog=say]');a.wait(500)
        a.pg.fill('#v-text','farm for six hours today');a.pg.click('[data-kqsaygo]');a.wait(800)
        ok(a.ev(f"days[{T}].farmHrs")==6 and 'six hours' in a.js('window.__p'),'Just say it logs what was said');ok(a.js("!document.querySelector('#p1Host .ksheet')"),'and the sheet closes')
        # sleep bar
        a.ev(f"(()=>{{const d={{...days[{T}]}};['bed','wake','feel','sleepH'].forEach(x=>delete d[x]);days[{T}]=d;P2CIK={T};p1CiOpen();return 1}})()");a.wait(400)
        ok(a.ev("P1.ci.sleepSet")is False and a.js("document.querySelector('#p1CiSave').disabled"),'sleep starts unset, Done waits')
        a.pg.click('#p1Host [data-p3feel="4"]');a.wait(300);ok(a.ev("P1.ci.sleepSet")is False,'picking a face does not set the sleep')
        a.wait(1500);ok(not a.ev(f"days[{T}].bed"),'autosave does not store the old night')
        a.ev("(()=>{document.querySelector('[data-p3tmb=\"ci-sleep\"]').scrollIntoView({block:'center'});return 1})()");a.pg.click('[data-p3tmb="ci-sleep"] [data-h="a"]');a.wait(300)
        ok(a.ev("P1.ci.sleepSet")is True and not a.js("document.querySelector('#p1CiSave').disabled"),'one tap on the moon sets it: '+str(a.ev("P1.ci.bed+' to '+P1.ci.wake")))
        a.pg.click('#p1CiSave');a.wait(700);ok(bool(a.ev(f"days[{T}].bed")),'and Done saves it')
        # follow-along
        def mob():return a.ev(f"(days[{T}].mobility||[]).length")
        def start():goto(a,'#mobility','');a.pg.click('[data-mstart]');a.wait(300)
        n=mob();start();a.pg.click('[data-kqplnow]')  # fix 129: play starts the countdown; 'I'm ready' now skips it
        for _ in range(120):
            if not a.ev("!!pl"):break
            a.js("document.querySelector('#plSkip').click()")
        a.wait(400);ok(mob()==n and 'Nothing logged' in a.js("document.querySelector('#player').textContent"),'follow-along skipped through: nothing logged');a.pg.click('#plDone')
        start();a.pg.click('[data-kqplnow]')  # fix 129: play starts the countdown; 'I'm ready' now skips it;a.wait(2200);d=a.ev("pl.done");ok(1.5<d<3,f'held time is counted as it happens ({d:.1f} s in 2.2)')
        a.ev("(()=>{pl.done=300;return 1})()");a.pg.click('#plClose');a.wait(400);ok(a.ev(f"days[{T}].mobility.slice(-1)[0].min")==5,'5 minutes held logs 5 minutes');a.pg.click('#plDone')
        # niggles
        ok(a.ev(f"(()=>{{Object.values(days).forEach(d=>d.niggles=[]);days[iso(addD(todayDate(),-5))].niggles=[{{area:'Calf',side:'Left',pain:1}}];return p1Streak({T})}})()")==5,'a 1 out of 10 niggle 5 days ago: 5 days niggle-free')
        # looks
        a.ev("(()=>{location.hash='#dashboard';render();return 1})()");a.wait(400);a.pg.click('.pmHero');a.wait(400);a.ev("(()=>{toast('Test');return 1})()")
        ok(a.js("(()=>{const t=document.querySelector('#toast').getBoundingClientRect();document.querySelector('#toast').style.pointerEvents='auto';return document.elementFromPoint(t.x+t.width/2,t.y+t.height/2).id==='toast'})()"),'message shows above an open sheet')
        ok(a.js("(()=>{const s=document.querySelector('#p1Host .ksheet');return [...s.children].every(c=>c.scrollHeight<=c.offsetHeight+2)&&s.scrollHeight>s.clientHeight})()"),'Balance sheet: nothing cut, it scrolls')
        a.ev("(()=>{p1Sheet(null);return 1})()");goto(a,'#reports',"pView='export';");ok(a.js("getComputedStyle(document.querySelector('#p1XX')).color")=='rgb(17, 17, 17)','Excel button text is dark')
        ok(not a.errors,'no page errors '+str(a.errors[:3]));a.close()
    print(f'\n{f} fail(s)');sys.exit(1 if f else 0)
if __name__=='__main__':main()
