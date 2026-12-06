# Quality check: the main journeys, start to finish, and that what you enter is still there after closing and reopening.
# Runs as a brand-new user against a stand-in database that keeps what's saved, then reloads the app to check.
# Journeys: morning check-in, edit yesterday's check-in, tick a habit, log water, a full strength session saved,
# a follow-along saved as mobility.   Run: python3 tools/qa/journeys.py   Exit 1 if anything breaks.
import os,sys
from kqharness import *
TODAY="iso(todayDate())";YDAY="iso(addD(todayDate(),-1))"
def ci(app,key,feel):
    app.ev(f"(()=>{{P2CIK={key};p1CiOpen();return 1}})()");app.wait(500)
    app.pg.click(f'#p1Host [data-p3feel="{feel}"]');app.wait(200)
    app.ev("(()=>{const c=P1.ci;if(!c.bed){c.bed='23:10';c.wake='06:50'}c.sleepSet=true;p1CiDraw();return 1})()")  # the sleep bar is a drag; set it as a drag would
    app.pg.click('#p1CiSave');app.wait(1500)
def main():
    res=[];fails=0
    def ok(c,msg):
        nonlocal fails
        if c:res.append('ok   '+msg)
        else:fails+=1;res.append('FAIL '+msg)
    with browser() as b:
        app=App(b,360,stub='sbstub_db.js').open();app.ev("(()=>{localStorage.removeItem('__kqdb');return 1})()");app.reload()
        set_look(app,'keellight');app.ev("(()=>{location.hash='#dashboard';render();return 1})()");app.wait(300)
        ok(app.ev("sampleMode===false||sampleMode===undefined"),'new user starts with their own (empty) data, not the sample')
        # 1 morning check-in
        try:ci(app,TODAY,4)
        except Exception as e:ok(False,f'morning check-in: could not complete ({str(e)[:100]})')
        # 2 edit yesterday
        try:ci(app,YDAY,2)
        except Exception as e:ok(False,f'edit yesterday: could not complete ({str(e)[:100]})')
        # 3 habit
        app.ev("(()=>{location.hash='#dashboard';render();return 1})()");app.wait(300)
        hb=app.ev("(()=>{const b=document.querySelector('.p3l5b[data-p3phone]')||[...document.querySelectorAll('.p3l5b')].find(x=>x.getAttribute('aria-pressed')!=='true'&&!x.hasAttribute('data-p3ring'));if(!b)return null;if(b.getAttribute('aria-pressed')==='true')return 'already';const t=b.textContent.trim();b.click();return t})()");app.wait(1200)
        # 4 water
        w0=app.ev(f"(()=>{{const d=D()[{TODAY}]||{{}};return +(d.water||0)}})()")
        wt=app.ev("(()=>{const b=document.querySelector('[data-p3ring=\"drinks\"],[data-p1tile=\"water\"]');if(!b)return false;b.click();return true})()");app.wait(800)
        wt=wt and app.ev("(()=>{const b=[...document.querySelectorAll('#p1Host [data-p1w]')].find(x=>+x.dataset.p1w>0);if(!b)return false;b.click();return true})()");app.wait(1200)
        app.ev("(()=>{const x=document.querySelector('#p1X');x&&x.click();return 1})()");app.wait(300)
        w1=app.ev(f"(()=>{{const d=D()[{TODAY}]||{{}};return +(d.water||0)}})()")
        # 5 strength session, all sets, saved
        k=app.ev("(()=>{let d=todayDate();for(let i=0;i<14;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre)return iso(x)}return null})()")
        if k:
            app.ev(f"(()=>{{p3PWOpen('{k}');return 1}})()");app.wait(400);app.pg.click('[data-kqstart]');app.wait(300);g=0
            while g<400 and not app.ev("!!P3W.fin"):
                g+=1;pg=app.pg
                if pg.locator('[data-kqskip]').count():app.ev("KQT.end=Date.now()+50");app.wait(450);continue
                if pg.locator('[data-kqhold]').count():
                    pg.click('[data-kqhold]');app.ev("KQT.end=Date.now()+50");app.wait(450)
                    if app.ev("KQT.kind==='switch'"):app.ev("KQT.end=Date.now()+50");app.wait(450);app.ev("KQT.end=Date.now()+50");app.wait(450)
                    continue
                if pg.locator('[data-kqok]').count():pg.click('[data-kqok]');app.wait(150);continue
                break
            ok(app.ev("!!P3W.fin"),'strength session: every set done and the finish screen reached')
            if app.pg.locator('#p3wSave').count():app.pg.click('#p3wSave');app.wait(1500)
            else:ok(False,'strength session: no "Save and send to my coach" button on the finish screen')
        # 6 follow-along
        app.ev("(()=>{try{P3W.on=false}catch(e){}location.hash='#mobility';render();return 1})()");app.wait(400)
        app.pg.click('[data-mstart]');app.wait(1500)
        for _ in range(3):
            if app.pg.locator('[data-kqplnow]').count():app.pg.click('[data-kqplnow]')
            app.wait(300)
        app.ev("(()=>{pl&&(pl.done=120);return 1})()")
        app.ev("(()=>{const x=document.querySelector('.plwrap .x,.plhead .x');x&&x.click();return 1})()");app.wait(1500)
        app.ev("(()=>{const d=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Done');d&&d.click();return 1})()");app.wait(800)
        writes=app.ev("window.__kqdbWrites||0")
        # reopen the app and check it all came back
        app.reload();set_look(app,'keellight')
        d0=app.ev(f"(()=>{{const d=D()[{TODAY}]||{{}};return {{feel:d.feel,bed:d.bed,water:+(d.water||0),habits:d.habits||[],mob:(d.mobility||[]).length,phone:d.phone}}}})()")
        d1=app.ev(f"(()=>{{const d=D()[{YDAY}]||{{}};return {{feel:d.feel,bed:d.bed}}}})()")
        ok(writes>0,f'saving reaches the database ({writes} saves)')
        ok(d0.get('feel')==4,f"morning check-in still there after reopening (feel {d0.get('feel')}, bed {d0.get('bed')})")
        ok(d1.get('feel')==2,f"yesterday's edited check-in still there after reopening (feel {d1.get('feel')})")
        if hb:
            app.ev("(()=>{location.hash='#dashboard';render();return 1})()");app.wait(300)
            on=app.ev(f"(()=>{{const b=document.querySelector('.p3l5b[data-p3phone]')||[...document.querySelectorAll('.p3l5b')].find(x=>x.textContent.trim()==={hb!r});return b&&b.getAttribute('aria-pressed')}})()")
            ok(on=='true',f'habit "{hb}" still ticked after reopening')
        else:ok(False,'habit: no habit to tick on Today')
        if wt:ok(w1>w0 and d0.get('water',0)>=w1,f'water: logged ({w0} to {w1} L) and still there after reopening ({d0.get("water")} L)')
        else:ok(False,'water: no way to add water from the Drinks ring on Today')
        if k:ok(app.ev(f"(()=>{{const l=(L()||{{}})['{k}'];return !!(l&&(l.sets||l.status))}})()"),'strength session still logged after reopening')
        ok(d0.get('mob',0)>0,'follow-along saved as mobility and still there after reopening')
        for e in app.errors[:10]:fails+=1;res.append('FAIL page error: '+e[:200])
        app.close()
    os.makedirs(Q+'/out',exist_ok=True);open(Q+'/out/journeys.txt','w').write('\n'.join(res)+'\n')
    print('\n'.join(res));print(f'\n{fails} fail(s)');sys.exit(1 if fails else 0)
if __name__=='__main__':main()
