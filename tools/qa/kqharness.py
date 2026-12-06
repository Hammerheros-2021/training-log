# Shared bits for the Keel checks: serve the repo, fake the database, open the app at a phone size.
import os,sys,json,mimetypes,contextlib
from playwright.sync_api import sync_playwright
Q=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(Q+'/../..')
def app_js(p):
    s=open(ROOT+p).read();i=s.rstrip().rfind('})();');return s[:i]+'\nwindow.__ev=function(s){return eval(s)};\n'+s[i:]
def make_handle(stub='sbstub.js'):
    def handle(route):
        u=route.request.url
        if 'supabase' in u and 'jsdelivr' in u: return route.fulfill(path=Q+'/'+stub,content_type='application/javascript')
        if 'localhost' not in u: return route.abort()
        p=u.split('localhost',1)[1].split('?')[0].split('#')[0]
        if p=='/api/config': return route.fulfill(content_type='application/json',body='{"url":"x","anonKey":"y"}')
        if p.startswith('/api/'): return route.fulfill(content_type='application/json',body='{}')
        if p.endswith('/'):p+='index.html'
        if p.endswith('/p3/app.js'): return route.fulfill(content_type='application/javascript',body=app_js(p))
        f=ROOT+p
        if os.path.isfile(f): return route.fulfill(path=f,content_type=mimetypes.guess_type(f)[0] or 'text/plain')
        route.fulfill(status=404,body='')
    return handle
class App:
    """One phone: App(pw, width).open(); app.ev('js'); app.errors"""
    def __init__(self,browser,width=360,height=800,stub='sbstub.js',clock=None):
        self.ctx=browser.new_context(viewport={'width':width,'height':height},device_scale_factor=1,is_mobile=True,has_touch=True)
        self.pg=self.ctx.new_page();self.errors=[];self.pg.on('pageerror',lambda e:self.errors.append(str(e)))
        self.pg.on('dialog',lambda d:d.dismiss())
        if clock:self.pg.clock.install(time=clock)
        self.pg.route('**/*',make_handle(stub));self.pg.add_init_script(open(Q+'/init.js').read());self.width=width
    def open(self,path='/p3/',wait=2500):
        self.pg.goto('http://localhost'+path);self.pg.wait_for_timeout(wait);return self
    def reload(self,wait=2500):
        self.pg.reload();self.pg.wait_for_timeout(wait);return self
    def ev(self,s):return self.pg.evaluate('(s)=>window.__ev(s)',s)
    def js(self,s):return self.pg.evaluate(s)
    def wait(self,ms):self.pg.wait_for_timeout(ms)
    def close(self):self.ctx.close()
@contextlib.contextmanager
def browser():
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');yield b;b.close()
# data set-ups
SAMPLE="(()=>{const S=buildSample();days=S.days;logs=S.logs;sampleMode=false;return 1})()"
EMPTY="(()=>{days={};logs={};sampleMode=false;return 1})()"
LONG=("(()=>{const S=buildSample();days=S.days;logs=S.logs;sampleMode=false;const add=' with a much longer description than usual';"
      "const walk=o=>{if(!o||typeof o!=='object')return;for(const k of Object.keys(o)){const v=o[k];if(typeof v==='string'&&/^(name|title|note|notes|label|desc|food|what|text)$/i.test(k)&&v.length>1&&v.length<60)o[k]=v+add;else if(typeof v==='object')walk(v)}};"
      "walk(days);walk(logs);try{if(window.PROFILE&&PROFILE.data){PROFILE.data.name='Darren Sweeney-McLoughlin'}}catch(e){}return 1})()")
LOOKS=('keellight','keel')
def set_look(app,look):app.ev(f"(()=>{{localStorage.setItem('keelLook','{look}');document.documentElement.dataset.look='{look}';try{{p3ApplyLook()}}catch(e){{}}return 1}})()")
# every main screen, every plan day (Week and Day view)
SCREENS=[('Today','#dashboard',''),('Checked in','#checkin',''),('Food today','#food',"fView='today';"),('Food log','#food',"fView='log';"),('Meal plan','#food',"fView='plan';"),('My food','#food',"fView='kitchen';"),
 ('Progress','#reports',"pView='me';"),('Patterns','#reports',"pView='patterns';"),('Body map','#reports',"pView='body';"),('Learn','#reports',"pView='learn';"),('Export','#reports',"pView='export';"),
 ('Recover','#recover',''),('Mobility','#mobility',''),('You','#profile','')]
SCREENS+=[(f'Plan week, day {i:+d}','#training',f"tView='plan';P3WK.sel=iso(addD(todayDate(),{i}));") for i in range(-7,14)]
SCREENS+=[(f'Plan day page, day {i:+d}','#training',f"tView='today';sel=addD(todayDate(),{i});") for i in range(-3,10)]
SCREENS+=[('Plan month','#training',"tView='month';")]
def goto(app,hs,ex):
    app.ev(f"(()=>{{try{{const x=document.querySelector('#p1X');x&&x.click()}}catch(e){{}}location.hash='{hs}';{ex}render();window.scrollTo(0,0);return 1}})()");app.wait(220)
# sheets and overlays, opened directly
SHEETS=[('Check-in sheet',"P2CIK=iso(todayDate());p1CiOpen()"),('Check-in sheet, yesterday',"P2CIK=iso(addD(todayDate(),-1));p1CiOpen()"),
 ('What to eat',"rotFridgeSheet()"),('Ask Koach',"p3AskOpen('')"),('Balance sheet',"location.hash='#dashboard';render();document.querySelector('[data-p3ring=\"balance\"]').click()"),
 ('Drinks sheet',"location.hash='#dashboard';render();document.querySelector('[data-p3ring=\"drinks\"]').click()"),('Weather',"p1WxOpen()"),
 ('Food patterns',"kqFoodPat()"),('Strength overview',"(()=>{let d=todayDate();for(let i=0;i<14;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre){p3PWOpen(iso(x));P3W.ov=true;p3WDraw();return}}})()"),
 ('Strength step',"(()=>{let d=todayDate();for(let i=0;i<14;i++){const x=addD(d,i);const p=planFor(x);if(p&&p.type==='S'&&!p.pre){p3PWOpen(iso(x));P3W.ov=false;const S=kqSteps();P3W.si=S.findIndex(s=>kqTag(s.i)==='A1');p3WDraw();return}}})()"),
 ('Follow-along',"(()=>{location.hash='#mobility';render();document.querySelector('button.primary[data-mstart],[data-mstart]').click()})()")]
