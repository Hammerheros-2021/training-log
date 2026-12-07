# Quality check: walk the main journeys on a phone-sized screen and count taps.
# Run: python3 tools/qa/journey_walk.py   (needs playwright + google-chrome). Exit 1 if a journey breaks.
import os,sys,json,mimetypes
from playwright.sync_api import sync_playwright
Q=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(Q+'/../..')
def app_js(p):
    s=open(ROOT+p).read();i=s.rstrip().rfind('})();');return s[:i]+'\nwindow.__ev=function(s){return eval(s)};\n'+s[i:]
def handle(route):
    u=route.request.url
    if 'supabase' in u and 'jsdelivr' in u: return route.fulfill(path=Q+'/sbstub.js',content_type='application/javascript')
    if 'localhost' not in u: return route.abort()
    p=u.split('localhost',1)[1].split('?')[0].split('#')[0]
    if p=='/api/config': return route.fulfill(content_type='application/json',body='{"url":"x","anonKey":"y"}')
    if p.startswith('/api/'): return route.fulfill(content_type='application/json',body='{}')
    if p.endswith('/'):p+='index.html'
    if p.endswith('/p3/app.js'): return route.fulfill(content_type='application/javascript',body=app_js(p))
    f=ROOT+p
    if os.path.isfile(f): return route.fulfill(path=f,content_type=mimetypes.guess_type(f)[0] or 'text/plain')
    route.fulfill(status=404,body='')
BUDGET={'strength session: taps per set':2,'strength session: taps to start':2}
def main():
    res=[];fails=0
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.route('**/*',handle);pg.add_init_script(open(Q+'/init.js').read());pg.goto('http://localhost/p3/');pg.wait_for_timeout(2500)
        ev=lambda s:pg.evaluate('(s)=>window.__ev(s)',s)
        k=ev("(()=>{let d=todayDate();for(let i=0;i<14;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre)return iso(x)}return null})()")
        if not k: res.append('SKIP strength session: no strength day in the next 14 days');
        else:
            ev(f"(()=>{{try{{localStorage.clear()}}catch(e){{}}p3PWOpen('{k}');return 1}})()");pg.wait_for_timeout(400)
            taps=0;pg.click('[data-kqstart]');taps+=1;start=taps+1  # +1 for the Start workout button on Plan
            n=ev("kqSteps().length");guard=0
            while guard<400:
                guard+=1
                if ev("!!P3W.fin"):break
                if pg.locator('[data-kqskip]').count():ev("KQT.end=Date.now()+50");pg.wait_for_timeout(450);continue
                if pg.locator('[data-kqhold]').count():
                    pg.click('[data-kqhold]');taps+=1;ev("KQT.end=Date.now()+50");pg.wait_for_timeout(450)
                    if ev("KQT.kind==='switch'"):ev("KQT.end=Date.now()+50");pg.wait_for_timeout(450);ev("KQT.end=Date.now()+50");pg.wait_for_timeout(450)
                    continue
                if pg.locator('[data-kqok]').count():pg.click('[data-kqok]');taps+=1;pg.wait_for_timeout(150);continue
                fails+=1;res.append('FAIL strength session: stuck on a screen with no way on: '+pg.evaluate("(document.querySelector('#p1Host')||{}).innerText||'no sheet'")[:200].replace('\n',' | '));break
            done=ev("P3W.sets.flat().filter(s=>s.done).length")
            if not ev("!!P3W.fin"):fails+=1;res.append(f'FAIL strength session: never reached the finish ({done}/{n} sets)')
            else:res.append(f'ok   strength session: all {n} sets done, finish screen reached')
            per=round((taps-1)/max(1,n),2)
            for name,val in [('strength session: taps to start',start),('strength session: taps per set',per)]:
                lim=BUDGET[name];flag='ok  ' if val<=lim else 'FAIL';fails+=val>lim;res.append(f'{flag} {name}: {val} (budget {lim})')
        b.close()
    for e in errs[:10]:fails+=1;res.append('FAIL page error: '+e[:200])
    print('\n'.join(res));print(f'\n{fails} fail(s)');sys.exit(1 if fails else 0)
if __name__=="__main__":main()
